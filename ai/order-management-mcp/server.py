from typing import Annotated

import httpx
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from pydantic import BaseModel, Field

mcp = FastMCP("order-desk")
Number = Annotated[int, Field(gt=0)]


def read(path):
    try:
        response = httpx.get("http://127.0.0.1:8765" + path, timeout=3, trust_env=False)
        if response.status_code == 404:
            raise ToolError("Order unavailable.")
        response.raise_for_status()
        return response.json()
    except (httpx.HTTPError, ValueError) as exc:
        raise ToolError("Cannot read the orders API.") from exc


class History(BaseModel):
    orders: list[dict]


class Order(BaseModel):
    id: int
    item: str
    status: str


class Tracking(BaseModel):
    id: int
    eta: str | None


@mcp.tool()
def list_my_orders() -> History:
    """List this customer's orders, newest first. Use for 'latest'."""
    return History(orders=read("/me/orders"))


@mcp.tool()
def get_order(number: Number) -> Order:
    """Look up the item and shipment status for a known order number."""
    return Order(**read(f"/orders/{number}"))


@mcp.tool()
def track_order(number: Number) -> Tracking:
    """Read estimated arrival for a known order. Null means no estimate."""
    return Tracking(**read(f"/orders/{number}/tracking"))


if __name__ == "__main__":
    mcp.run(transport="stdio")
