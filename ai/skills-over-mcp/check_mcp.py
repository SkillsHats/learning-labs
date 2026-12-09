"""Verify the SDK tool and skill through a local MCP client."""

import asyncio
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport
from fastmcp.skills import SkillsClientExtension


async def main():
    server = Path(__file__).with_name("server.py").resolve()
    transport = StdioTransport(command=sys.executable, args=[str(server)])
    async with Client(transport, extensions=[SkillsClientExtension()]) as client:
        tools = await client.list_tools()
        assert [tool.name for tool in tools] == ["get_review_documents"]
        result = await client.call_tool("get_review_documents", {})
        assert "retry_count: 3" in result.data["migration-guide.md"]
        assert "max_retries: 3" in result.data["api-reference.md"]
        print("Tool call returned the guide and API reference with the expected mismatch.")

        entries = await client.list_skills()
        assert len(entries) == 1 and entries[0].uri == "skill://sdk-migration-review/SKILL.md"
        entry = await client.get_skill(entries[0].uri)
        assert entry.uri == entries[0].uri
        print(f"Discovered {entry.uri}")

        skill = await client.read_skill(entry.uri)
        assert b"Compare every configuration field" in skill.files["SKILL.md"]
        assert "references/review-checklist.md" in skill.files
        assert "scripts/validate_config.py" in skill.files
        print("Read and verified SKILL.md and its supporting files over MCP.")


if __name__ == "__main__":
    asyncio.run(main())
