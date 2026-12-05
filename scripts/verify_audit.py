"""Check the integrity of the hash-chained investigation audit log.

    python -m scripts.verify_audit [--path data/audit/investigations.jsonl]

Exit code 0 if the chain is intact, 2 if a record was modified, removed or reordered.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.agent.audit import verify_chain
from src.config import get_config


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--path", type=Path, default=None)
    args = parser.parse_args(argv)
    path = args.path or get_config().paths.audit_log
    ok, n, message = verify_chain(path)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(f"{path}: {message}")
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
