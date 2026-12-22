import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def call(session, name, args):
    print("Calling", name, args, flush=True)
    result = await session.call_tool(name, args)
    if result.isError:
        raise ValueError(result.content[0].text)
    if result.structuredContent is None:
        raise ValueError("Missing structured result")
    print("Result", result.structuredContent)
    return result.structuredContent


async def lookup(session, tools):
    if len(sys.argv) > 1:
        number = int(sys.argv[1])
    else:
        history = await call(session, "list_my_orders", {})
        if not history["orders"]:
            print("No orders")
            return
        number = history["orders"][0]["id"]
    await call(session, "get_order", {"number": number})
    await call(session, "track_order", {"number": number})


async def run(task):
    server = Path(__file__).with_name("server.py").resolve()
    params = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with stdio_client(params) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            print("Tools", [t.name for t in tools])
            try:
                await task(session, tools)
            except ValueError as exc:
                print("Stopped:", exc)
                return 1
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(run(lookup)))
