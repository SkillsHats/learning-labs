"""Run against your local, seeded practice API. No provider call or key."""
import asyncio
import unittest

import httpx

from client import run


class Practice(unittest.TestCase):
    def test_scope_and_sort(self):
        with httpx.Client(base_url="http://127.0.0.1:8765", trust_env=False) as api:
            self.assertEqual([r["id"] for r in api.get("/me/orders").json()], [1024, 1050])
            self.assertEqual(api.get("/orders/1050/tracking").json()["eta"], None)
            for path in ("/orders/1025", "/orders/1025/tracking", "/orders/9999"):
                self.assertEqual(api.get(path).status_code, 404)
            self.assertEqual(api.get("/orders/abc").status_code, 422)

    def test_stdio(self):
        async def check(session, tools):
            self.assertEqual({t.name for t in tools}, {"list_my_orders", "get_order", "track_order"})
            for number in (0, 1025):
                result = await session.call_tool("get_order", {"number": number})
                self.assertTrue(result.isError)
            result = await session.call_tool("get_order", {"number": 1024})
            self.assertEqual(result.structuredContent, {"id": 1024, "item": "Keyboard", "status": "Shipped"})
        self.assertEqual(asyncio.run(run(check)), 0)

    def test_latest_order(self):
        async def check(session, tools):
            history = await session.call_tool("list_my_orders", {})
            number = history.structuredContent["orders"][0]["id"]
            self.assertEqual(number, 1024)
            tracking = await session.call_tool("track_order", {"number": number})
            self.assertEqual(tracking.structuredContent, {"id": number, "eta": "Friday"})
        self.assertEqual(asyncio.run(run(check)), 0)
