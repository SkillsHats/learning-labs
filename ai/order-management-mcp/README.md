# Has my latest order shipped?

Build a fictional shop, then give two hosts access to three read-only operations. The core Python exercise runs locally after installation. No model key required. Leave the API on loopback. Everyone is customer 7 in this lab. Anyone able to reach it can read those records. Use fictional data only.

## Start from an empty folder

Use Python 3.13 and a fresh practice directory. Keep this solution open separately. Copy only [requirements.txt](requirements.txt) into practice. Run these commands there in terminal A.

```sh
python3.13 --version
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -c "import sys; print(sys.executable)"
```

Open terminal B in the same folder, activate the environment there too and compare interpreter paths. On Windows PowerShell create it with `py -3.13 -m venv .venv`. Activate with `.\.venv\Scripts\Activate.ps1` or substitute `.\.venv\Scripts\python.exe` for each Python command. Use `curl.exe` in PowerShell. Use these pinned direct dependencies, including the official MCP Python SDK v1. If you want to run the finished example first, copy all five Python files too.

## 1. Make the backend

In A create [seed.py](seed.py). Write the schema and rows from the file. The main guard lets the API import DB without reseeding. Then run `python seed.py` twice. Expect three rows both times in a fresh folder. The seed replaces the three examples and preserves any extra rows.

Create [api.py](api.py) through the end of orders(). Start the service in A.

```sh
python -m uvicorn api:app --host 127.0.0.1 --port 8765
```

In B run `curl -sS http://127.0.0.1:8765/me/orders`. Expect 1024 before 1050. The later purchase date wins. Customer 8’s order stays outside this list. Inspect [interactive docs](http://127.0.0.1:8765/docs). Add find_order and both remaining routes. Stop A with Ctrl+C and repeat the startup command. Refresh the docs. Keep A running.

```sh
curl -sS http://127.0.0.1:8765/orders/1024
curl -sS http://127.0.0.1:8765/orders/1024/tracking
curl -sS http://127.0.0.1:8765/orders/1050/tracking
curl -i http://127.0.0.1:8765/orders/1025
curl -i http://127.0.0.1:8765/orders/9999
curl -i http://127.0.0.1:8765/orders/1025/tracking
curl -i http://127.0.0.1:8765/orders/abc
```

Expect Keyboard and Shipped, Friday, null, three 404 responses, then 422. A missing database usually means the seed step was skipped. If the port is in use, choose a free local port and update the port in the startup command, server, tests and examples together.

## 2. Add MCP without editing the API

Create [server.py](server.py) in practice. Keep the fixed origin and timeouts. Add the response types, three decorated functions and stdio entry point. In B try `python server.py`. It waits for input. Stop that copy with Ctrl+C. The client will start its own server. Keep debug prints off protocol stdout.

| API | Tool | What the caller learns |
| --- | --- | --- |
| GET /me/orders | list_my_orders | IDs and dates, newest first |
| GET /orders/{number} | get_order | Item and status |
| GET /orders/{number}/tracking | track_order | Estimated arrival, possibly null |

## 3. Write the Python client

Start [client.py](client.py) with its imports and the run function through the line that prints tool names. For a discovery-only checkpoint put the following loop inside the session, directly below that print. Use this temporary entry point.

```python
            for tool in tools:
                if tool.name == "get_order":
                    print(tool.description)
                    print("Required:", tool.inputSchema["required"])
                    print("Number:", tool.inputSchema["properties"]["number"])


if __name__ == "__main__":
    asyncio.run(run(None))
```

Run `python client.py`. Look for three tools and the required positive integer. Remove this temporary code. Finish run, add call and lookup, then use the final main guard from the solution. Run these individually in B. The last two deliberately exit with status 1.

```sh
python client.py
python client.py 1050
python client.py 0
python client.py 1025
```

Expect 1024 → Keyboard → Shipped → Friday. For 1050 expect Cable → Delivered → None. Zero fails before HTTP. For 1025 look for a 404 in A. Stop A, run `python client.py 1024` and observe discovery succeed followed by a service error. Restart A and repeat that command unchanged. Compare log paths with tool arguments. Diagnostic messages may interleave with output.

## 4. Verify the complete path

Copy [test_lab.py](test_lab.py) into your practice folder. With terminal A running and the original dates in place, run `python -m unittest -v` in B. Expect three passes. Check the history order, unavailable records, invalid inputs and the tracking estimate.

For the browser check, visit [Swagger UI](http://127.0.0.1:8765/docs), expand GET /orders/{number}, click Try it out, enter 1024 and click Execute. Scroll to **Server response** and check 200, Keyboard and Shipped. Repeat with 1025 for 404. If the documentation assets are unavailable, use the curl commands above.

## 5. Ask Codex the same question

No separate developer API key is required with an eligible ChatGPT sign-in. Use only the fictional shop. Codex receives the question and tool results. The CLI launches its own copy of server.py. Leave the API running, and exit the Python client before starting Codex.

Use a signed-in Codex CLI profile. Usage may count against your plan. Review the local server before allowing execution. Check `codex mcp list` first. Choose a different alias throughout if order-practice is taken.

```sh
codex mcp add order-practice -- "$PWD/.venv/bin/python" "$PWD/server.py"
codex mcp list
codex
```

PowerShell registration uses `codex mcp add order-practice -- "$PWD\.venv\Scripts\python.exe" "$PWD\server.py"`.

> Use only order-practice tools. Has my latest order shipped, and when will it arrive? Include the order number. If unavailable, stop. Do not use shell commands, files or web search.

Check any proposed call before approving. Inspect activity and compare the actual tool calls with A. Exit, remove only the alias you added with `codex mcp remove order-practice` and check `codex mcp list`.

## 6. Prove the client follows the data

Change the cable date in seed.py from 2026-05-10 to 2026-05-14. Run `python seed.py` then `python client.py`. Expect 1050. Restore May 10, reseed, run the client and tests again. Stop A with Ctrl+C. Deactivate both environments. To reset completely, use a fresh practice directory.

The demo uses a fixed identity, tiny history and fictional weekday. A deployed service needs authenticated identities, per-order authorization, real timestamps and time zones, bounded queries, privacy controls and monitoring. Each additional tool call can add cost and delay. For a fixed report, direct HTTP is often simpler.
