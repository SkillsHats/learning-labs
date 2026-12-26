import json
import subprocess
import tempfile
from pathlib import Path


SCHEMA = {
    "type": "object",
    "properties": {"answer": {"type": "string"}, "quote": {"type": "string"}},
    "required": ["answer", "quote"],
    "additionalProperties": False,
}

def codex(prompt):
    # Use an empty working directory. Read-only is not isolation from local files.
    with tempfile.TemporaryDirectory() as work:
        schema = Path(work) / "schema.json"
        schema.write_text(json.dumps(SCHEMA), encoding="utf-8")
        result = subprocess.run(
            ["codex", "exec", "--ephemeral", "--skip-git-repo-check",
             "--ignore-user-config", "--sandbox", "read-only",
             "--output-schema", str(schema), "-"],
            cwd=work, input=prompt, text=True, capture_output=True, check=True, timeout=120,
        )
        return json.loads(result.stdout)

GENERATORS = {"codex": codex}
