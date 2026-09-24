"""Download the public AML documents listed in scripts/sources.yaml into data/raw/.

    python -m scripts.download_docs [--force]

* EUR-Lex texts are fetched through the EU Publications Office CELLAR API
  (content negotiation on http://publications.europa.eu/resource/celex/<CELEX>).
* fatf-gafi.org answers scripted requests with HTTP 403 (bot protection). We do
  not try to bypass it: the script prints the URL, and you save the PDF manually
  as data/raw/<doc_id>.pdf. Re-running the script then validates the file and
  records it in the manifest.

The manifest (data/raw/manifest.json) stores the sha256, size, source URL and
retrieval date of every file so the corpus version is traceable.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import sys
from datetime import UTC, datetime
from pathlib import Path

import requests

from src.config import get_config
from src.logging_setup import setup_logging
from src.rag.schemas import SourceDocument
from src.rag.sources import load_sources, raw_path

logger = logging.getLogger("download_docs")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def looks_valid(path: Path, fmt: str) -> bool:
    head = path.read_bytes()[:2048]
    if fmt == "pdf":
        return head.startswith(b"%PDF")
    return b"<html" in head.lower() or b"<?xml" in head.lower()


def fetch(doc: SourceDocument, target: Path, timeout: int, user_agent: str) -> bool:
    headers = {"User-Agent": user_agent}
    if doc.format == "html":
        headers |= {"Accept": "application/xhtml+xml, text/html", "Accept-Language": "eng"}
    try:
        resp = requests.get(doc.url, headers=headers, timeout=timeout, allow_redirects=True)
    except requests.RequestException as exc:
        logger.warning("%s: request failed (%s)", doc.doc_id, exc)
        return False
    if resp.status_code != 200 or not resp.content:
        logger.warning("%s: HTTP %s from %s", doc.doc_id, resp.status_code, doc.url)
        return False
    tmp = target.with_suffix(target.suffix + ".part")
    tmp.write_bytes(resp.content)
    if not looks_valid(tmp, doc.format):
        logger.warning("%s: downloaded content is not a valid %s (bot challenge page?)", doc.doc_id, doc.format)
        tmp.unlink()
        return False
    tmp.replace(target)
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--force", action="store_true", help="re-download files that already exist")
    args = parser.parse_args(argv)

    cfg = get_config()
    setup_logging(cfg.logging.level)
    raw_dir = cfg.paths.raw_dir
    raw_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = cfg.paths.manifest_file
    manifest: dict = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}

    missing: list[SourceDocument] = []
    for doc in load_sources(cfg.paths.sources_file):
        target = raw_path(raw_dir, doc)
        method = manifest.get(doc.doc_id, {}).get("method", "manual")
        if target.exists() and not args.force:
            if not looks_valid(target, doc.format):
                logger.error("%s: %s exists but is not a valid %s", doc.doc_id, target.name, doc.format)
                missing.append(doc)
                continue
            logger.info("%s: already present", doc.doc_id)
        elif fetch(doc, target, cfg.download.timeout_s, cfg.download.user_agent):
            method = "auto"
            logger.info("%s: downloaded (%d bytes)", doc.doc_id, target.stat().st_size)
        else:
            missing.append(doc)
            continue

        digest = sha256(target)
        previous = manifest.get(doc.doc_id)
        if previous and previous["sha256"] != digest:
            logger.warning("%s: content changed since last manifest (new version of the source?)", doc.doc_id)
        if not previous or previous["sha256"] != digest:
            manifest[doc.doc_id] = {
                "file": target.name,
                "sha256": digest,
                "bytes": target.stat().st_size,
                "url": doc.url,
                "method": method,
                "retrieved_at": datetime.now(UTC).isoformat(timespec="seconds"),
            }

    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    if missing:
        print("\nThe following documents must be downloaded manually (the site blocks scripted access).")
        print("Open each URL in a browser and save the file under the given name, then re-run this script.\n")
        for doc in missing:
            print(f"  - {doc.title}\n    URL : {doc.url}\n    Page: {doc.landing_page}")
            print(f"    Save as: {raw_path(raw_dir, doc)}\n")
        return 1
    print(f"All {len(manifest)} documents present. Manifest: {manifest_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
