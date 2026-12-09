"""Find the retired Example SDK retry key in fenced YAML examples."""

import argparse
import re
import sys
from pathlib import Path

import yaml


YAML_BLOCK = re.compile(r"^\x60\x60\x60ya?ml[ \t]*\n(.*?)^\x60\x60\x60[ \t]*$", re.MULTILINE | re.DOTALL)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("guide", type=Path)
    guide = parser.parse_args().guide

    try:
        source = guide.read_text(encoding="utf-8")
    except OSError as exc:
        print(exc, file=sys.stderr)
        return 2

    blocks = list(YAML_BLOCK.finditer(source))
    if not blocks:
        print(f"{guide.name}: no fenced YAML examples found", file=sys.stderr)
        return 2

    found = False
    for block in blocks:
        first_line = source.count("\n", 0, block.start(1)) + 1
        try:
            options = yaml.compose(block.group(1), Loader=yaml.SafeLoader)
        except yaml.YAMLError as exc:
            print(f"{guide.name}:{first_line}: invalid YAML: {exc}", file=sys.stderr)
            return 2

        if isinstance(options, yaml.MappingNode):
            for key, _ in options.value:
                if isinstance(key, yaml.ScalarNode) and key.value == "retry_count":
                    line = first_line + key.start_mark.line
                    print(f"{guide.name}:{line}: replace retry_count with max_retries")
                    print("Evidence: api-reference.md — Retry configuration (SDK 2.0)")
                    found = True
    return int(found)


if __name__ == "__main__":
    raise SystemExit(main())
