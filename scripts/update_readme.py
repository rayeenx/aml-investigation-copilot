"""Copy the evaluation tables into README.md, so that the README only shows numbers written by the scripts.

    python -m scripts.update_readme          # rewrite the blocks
    python -m scripts.update_readme --check  # exit 1 if README.md is out of date (used by the tests)

Blocks are delimited by ``<!-- results:NAME -->`` and ``<!-- /results:NAME -->`` and receive the content of
eval/results/NAME.md verbatim.
"""

from __future__ import annotations

import argparse
import re
import sys

from src.config import PROJECT_ROOT

README = PROJECT_ROOT / "README.md"
RESULTS = PROJECT_ROOT / "eval" / "results"
BLOCK = re.compile(r"(<!-- results:(?P<name>[a-z_]+) -->\n)(?P<body>.*?)(<!-- /results:(?P=name) -->)", re.S)


def render(text: str) -> str:
    def fill(m: re.Match) -> str:
        path = RESULTS / f"{m.group('name')}.md"
        body = path.read_text(encoding="utf-8").strip() + "\n" if path.exists() else "_Not produced yet._\n"
        return f"{m.group(1)}{body}{m.group(4)}"

    return BLOCK.sub(fill, text)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    current = README.read_text(encoding="utf-8")
    updated = render(current)
    if args.check:
        if updated != current:
            print("README.md is out of date: run python -m scripts.update_readme")
            return 1
        print("README.md is up to date")
        return 0
    README.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Updated {len(BLOCK.findall(current))} result block(s) in README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
