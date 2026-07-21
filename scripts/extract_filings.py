"""Create focused, line-addressable excerpts from cached SEC filing HTML."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
METADATA_PATH = ROOT / "data" / "raw" / "sec" / "filings_metadata.json"
OUTPUT_DIR = ROOT / "data" / "interim" / "sec_excerpts"

KEYWORDS: dict[str, re.Pattern[str]] = {
    "leases_not_commenced": re.compile(
        r"not yet commenced|have not commenced|lease commencement|committed leases",
        re.I,
    ),
    "leases": re.compile(
        r"operating lease|finance lease|financing lease|lease liabilit|right.of.use",
        re.I,
    ),
    "commitments": re.compile(
        r"purchase commitment|purchase obligation|contractual commitment|"
        r"non.?cancelable|commitments and contingencies",
        re.I,
    ),
    "infrastructure": re.compile(
        r"data cent(?:er|re)|gpu|graphics processing|server|cloud capacity|"
        r"power purchase|electricity|energy agreement",
        re.I,
    ),
    "project_finance": re.compile(
        r"joint venture|variable interest entit|special purpose|guarantee|"
        r"off.balance.sheet|project financ",
        re.I,
    ),
    "rpo": re.compile(
        r"remaining performance obligation|contracted future revenue|"
        r"unsatisfied performance obligation",
        re.I,
    ),
    "customer_funding": re.compile(
        r"customer prepay|customer.prepaid|customer.supplied|customer.owned|"
        r"funded by customer|customer funding",
        re.I,
    ),
    "debt": re.compile(
        r"long.term debt|short.term debt|senior notes|commercial paper|borrowings",
        re.I,
    ),
    "capex_and_depreciation": re.compile(
        r"capital expenditure|purchases of property|property and equipment|"
        r"depreciation|useful li(?:fe|ves)|impairment",
        re.I,
    ),
}


def normalized_lines(html: bytes) -> list[str]:
    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    raw_lines = soup.get_text("\n").splitlines()
    return [re.sub(r"\s+", " ", line).strip() for line in raw_lines if line.strip()]


def excerpt_windows(lines: list[str], radius: int = 2) -> list[dict[str, Any]]:
    windows: list[dict[str, Any]] = []
    seen: set[str] = set()
    for index, line in enumerate(lines):
        matches = [name for name, pattern in KEYWORDS.items() if pattern.search(line)]
        if not matches:
            continue
        start = max(0, index - radius)
        end = min(len(lines), index + radius + 1)
        text = "\n".join(lines[start:end])
        fingerprint = hashlib.sha256(text.encode("utf-8")).hexdigest()
        if fingerprint in seen:
            continue
        seen.add(fingerprint)
        windows.append(
            {
                "start_line": start + 1,
                "end_line": end,
                "matched_topics": matches,
                "text": text,
            }
        )
    return windows


def render_markdown(filing: dict[str, Any], windows: list[dict[str, Any]]) -> str:
    lines = [
        f"# {filing['company'].title()} {filing['form']} focused excerpts",
        "",
        f"- Reporting date: {filing['reporting_date']}",
        f"- Filing date: {filing['filing_date']}",
        f"- Accession: {filing['accession_number']}",
        f"- Source: {filing['source_url']}",
        f"- Cached SHA-256: {filing['checksum_sha256']}",
        "",
        (
            "These are heuristic discovery excerpts. Every published fact must be "
            "checked against the original filing and receive a filing note/table locator."
        ),
        "",
    ]
    for number, window in enumerate(windows, start=1):
        topics = ", ".join(window["matched_topics"])
        lines.extend(
            [
                f"## Excerpt {number}: normalized lines "
                f"{window['start_line']}-{window['end_line']}",
                "",
                f"Topics: {topics}",
                "",
                window["text"],
                "",
            ]
        )
    return "\n".join(lines)


def main() -> None:
    metadata = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    total = 0
    for filing in metadata["filings"]:
        filing_path = ROOT / filing["local_file"]
        lines = normalized_lines(filing_path.read_bytes())
        windows = excerpt_windows(lines)
        output_name = (
            f"{filing['company']}_{filing['reporting_date']}_"
            f"{filing['form'].lower().replace('-', '')}.md"
        )
        (OUTPUT_DIR / output_name).write_text(
            render_markdown(filing, windows),
            encoding="utf-8",
        )
        total += len(windows)
    print(f"Wrote {total} focused excerpt windows across {len(metadata['filings'])} filings")


if __name__ == "__main__":
    main()
