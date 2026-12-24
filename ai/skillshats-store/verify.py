"""Run against a disposable copy of the shop in the current directory."""
import json
import subprocess
import sys
import tempfile
from urllib.request import Request, urlopen
from urllib.error import HTTPError

def check(method, path, expected):
    request = Request(root + path, method=method, headers={"Content-Type": "application/json"})
    try:
        response = urlopen(request, timeout=4)
    except HTTPError as error:
        response = error
    with response:
        value = json.load(response)
        print(method, path, response.status, value)
        if (response.status, value) != expected:
            raise SystemExit(f"Expected {expected}")
        return value

# Keep the server's access log out of the result table. Show diagnostics on failure.
log = tempfile.TemporaryFile(mode="w+")
server = subprocess.Popen([sys.executable, "shop.py", "0"], stdout=subprocess.PIPE, stderr=log, text=True)
try:
    root = server.stdout.readline().strip()
    if not root.startswith("http://127.0.0.1:") or not root.split(":")[-1].isdigit():
        raise SystemExit("Expected a local shop")
    rows = {"1042": "Processing", "1043": "Shipped", "1044": "Processing"}
    check("GET", "/orders", (200, rows))
    check("POST", "/orders/1044/ship", (200, {"status": "Shipped"}))
    rows["1044"] = "Shipped"
    if sys.argv[1:] != ["--starter"]:
        for number, code, state in [("1042", 200, "Cancelled"), ("1043", 409, "Shipped"),
                                    ("1044", 409, "Shipped"), ("1042", 409, "Cancelled")]:
            check("POST", f"/orders/{number}/cancel", (code, {"status": state}))
        rows["1042"] = "Cancelled"
    check("GET", "/orders", (200, rows))
    print("Checks passed")
finally:
    server.terminate()
    server.wait(timeout=5)
    if server.returncode > 0:
        log.seek(0)
        print(log.read(), file=sys.stderr)
    log.close()
