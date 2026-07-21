"""Rebuild the local-only FASB and BIS PDF cache with checksum verification."""

from __future__ import annotations

import hashlib
import os

import requests

from scripts.schema import SourceInventory
from scripts.validate_data import ROOT, SOURCES_DIR, load_yaml_lists

DOWNLOAD_URLS = {
    "fasb-asu-2016-02": "https://storage.fasb.org/ASU%202016-02_Section%20A.pdf",
    "fasb-asu-2014-09": "https://storage.fasb.org/ASU%202014-09_Section%20A.pdf",
    # The article is Box A in the Quarterly Review overview chapter. BIS
    # publishes the box as HTML but the containing chapter as this PDF.
    "bis-qtr-2026-03-ai-financing": "https://www.bis.org/publ/qtrpdf/r_qt2603a.pdf",
}


def sha256_bytes(payload: bytes) -> str:
    """Return the lowercase SHA-256 digest for downloaded bytes."""

    return hashlib.sha256(payload).hexdigest()


def main() -> None:
    """Download registered PDFs only when the local checksum is absent or stale."""

    inventory = SourceInventory.model_validate(
        {"sources": load_yaml_lists(SOURCES_DIR, "sources")}
    )
    source_by_id = {source.source_id: source for source in inventory.sources}
    user_agent = os.environ.get(
        "REFERENCE_USER_AGENT",
        "AI-infrastructure-commitments-research/0.1",
    )
    session = requests.Session()
    session.headers.update({"User-Agent": user_agent})

    for source_id, download_url in DOWNLOAD_URLS.items():
        source = source_by_id[source_id]
        if not source.local_cache or not source.checksum_sha256:
            raise ValueError(f"{source_id}: local_cache and checksum_sha256 are required")
        destination = ROOT / source.local_cache
        if destination.is_file():
            current_digest = sha256_bytes(destination.read_bytes())
            if current_digest == source.checksum_sha256:
                print(f"Verified {source.local_cache}")
                continue

        response = session.get(download_url, timeout=60)
        response.raise_for_status()
        payload = response.content
        if not payload.startswith(b"%PDF"):
            raise ValueError(f"{source_id}: download is not a PDF")
        digest = sha256_bytes(payload)
        if digest != source.checksum_sha256:
            raise ValueError(
                f"{source_id}: checksum changed; expected {source.checksum_sha256}, "
                f"received {digest}"
            )
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_suffix(destination.suffix + ".part")
        temporary.write_bytes(payload)
        temporary.replace(destination)
        print(f"Downloaded and verified {source.local_cache}")


if __name__ == "__main__":
    main()
