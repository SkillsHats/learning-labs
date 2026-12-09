# Example SDK migration review

This tutorial includes an executable local SDK, a 1.x-to-2.0 migration guide
with a stale configuration key, a versioned API reference, and an Agent Skill
you can adapt to your own migration review. The SDK is maintained as part of
the tutorial. The smoke test simulates transient timeouts locally.

## Follow the demo

From this directory, with Python 3.11+ and uv, run:

```sh
uv run --no-project --with 'PyYAML==6.0.4' python skills/sdk-migration-review/scripts/validate_config.py docs/migration-guide.md
```

The checker reports `retry_count` at line 24 and exits with status 1. In a
copy of the guide, change the key to `max_retries`, keep the value at 3, and
run the check against that copy. The corrected example exits with status 0.
The checker covers this rename in fenced YAML mappings. The skill describes
how to conduct the rest of a migration review.

Copy the corrected YAML block into `retry.yml`, then run:

```sh
uv run --no-project --with 'PyYAML==6.0.4' python example_sdk.py retry.yml
```

The included SDK should print `status read succeeded on attempt 3`. Try the
original key to see the SDK reject it before attempting the operation.

## Try the MCP transport

Leave the original guide in place for this check:

```sh
uv run --no-project --with 'fastmcp==4.2.6' python check_mcp.py
```

The client starts the local stdio server, reads both documents, discovers the
skill, and verifies the skill files fetched over MCP. The `protocol/` files
illustrate the message shapes used in the walkthrough.
