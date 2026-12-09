"""Serve the fictional SDK documents and review skill over local MCP stdio."""

from pathlib import Path

from fastmcp import FastMCP
from fastmcp.skills.provider import SkillsDirectoryProvider


ROOT = Path(__file__).resolve().parent
DOCUMENTS = ("migration-guide.md", "api-reference.md")
server = FastMCP("Example SDK Docs", providers=[SkillsDirectoryProvider(ROOT / "skills")])


@server.tool
def get_review_documents() -> dict[str, str]:
    """Fetch the migration guide and current API reference for the Example SDK."""
    return {filename: (ROOT / "docs" / filename).read_text(encoding="utf-8") for filename in DOCUMENTS}


if __name__ == "__main__":
    server.run(transport="stdio", show_banner=False)
