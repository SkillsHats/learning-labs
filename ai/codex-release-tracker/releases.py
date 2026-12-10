"""List version headings and summaries from CHANGELOG.md."""

from pathlib import Path


def read_releases(text):
    releases = []
    version = None
    summary = []
    for line in text.splitlines():
        if line.startswith("## "):
            version = line[3:].strip()
            summary = []
        elif version and line.strip():
            summary.append(line.strip())
        elif version and summary:
            releases.append((version, " ".join(summary)))
            version = None
    return releases


if __name__ == "__main__":
    for version, summary in read_releases(Path("CHANGELOG.md").read_text(encoding="utf-8")):
        print(f"{version}  {summary}")
