"""Local classroom fixture. One fictional customer, no accounts or payments."""
import json
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from socketserver import TCPServer

orders = {"1042": "Processing", "1043": "Shipped", "1044": "Processing"}


class Shop(BaseHTTPRequestHandler):
    def send(self, code, data, mime="application/json"):
        body = data if isinstance(data, bytes) else json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/orders":
            return self.send(200, orders)
        if self.path in ("/", "/warehouse"):
            page = "index.html" if self.path == "/" else "warehouse.html"
            return self.send(200, Path(__file__).with_name(page).read_bytes(), "text/html")
        self.send(404, {"error": "Unknown path"})

    def do_POST(self):
        if self.headers.get("Content-Type") != "application/json":
            return self.send(415, {"error": "Use application/json"})
        parts = self.path.split("/")
        if len(parts) != 4 or parts[1] != "orders" or parts[2] not in orders:
            return self.send(404, {"error": "Unknown order"})
        number, action = parts[2:]
        if action == "ship":
            if orders[number] != "Processing":
                return self.send(409, {"status": orders[number]})
            orders[number] = "Shipped"
            return self.send(200, {"status": orders[number]})
        self.send(404, {"error": "Unknown action"})


if __name__ == "__main__":
    with TCPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8091), Shop) as server:
        print(f"http://127.0.0.1:{server.server_address[1]}", flush=True)
        server.serve_forever()
