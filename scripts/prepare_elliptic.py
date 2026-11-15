"""Build the Elliptic cache (data/elliptic) from the raw CSVs and the pickled LightGBM model.

    python -m scripts.prepare_elliptic [--elliptic-dir DIR] [--model PATH]

Defaults come from ELLIPTIC_DIR and LGBM_MODEL_PATH in .env. Takes about a minute.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from src.config import get_config, get_settings
from src.logging_setup import setup_logging
from src.risk.prepare import build_cache


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--elliptic-dir", type=Path, default=None)
    parser.add_argument("--model", type=Path, default=None)
    args = parser.parse_args(argv)

    cfg, settings = get_config(), get_settings()
    setup_logging(cfg.logging.level)
    elliptic_dir = args.elliptic_dir or settings.elliptic_dir
    model_path = args.model or settings.lgbm_model_path
    if not elliptic_dir or not model_path:
        print("Set ELLIPTIC_DIR and LGBM_MODEL_PATH in .env (see .env.example) or pass --elliptic-dir/--model.")
        return 1
    for p in (elliptic_dir, model_path):
        if not Path(p).exists():
            print(f"Not found: {p}")
            return 1

    meta = build_cache(Path(elliptic_dir), Path(model_path), cfg.paths.elliptic_cache_dir, cfg.risk)
    print(json.dumps(meta, indent=2))
    print(f"\nCache written to {cfg.paths.elliptic_cache_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
