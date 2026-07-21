"""Fetch the latest annual and interim SEC filings available by the cutoff.

The script caches the SEC submissions index and each filing's primary Inline
XBRL document. It records checksums and canonical URLs for reproducibility.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Any

import requests

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw" / "sec"
DEFAULT_CUTOFF = date(2026, 7, 20)
DEFAULT_USER_AGENT = (
    "buildstacks-dev AI infrastructure research "
    "contact https://github.com/buildstacks-dev"
)

COMPANIES: dict[str, str] = {
    "alphabet": "0001652044",
    "microsoft": "0000789019",
    "amazon": "0001018724",
    "meta": "0001326801",
    "oracle": "0001341439",
}


@dataclass(frozen=True)
class Filing:
    company: str
    cik: str
    form: str
    accession_number: str
    filing_date: str
    reporting_date: str
    primary_document: str
    source_url: str
    local_file: str
    checksum_sha256: str
    retrieved_at: str


class SecClient:
    def __init__(self, user_agent: str, pause_seconds: float = 0.2) -> None:
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": user_agent,
                "Accept-Encoding": "gzip, deflate",
                "Accept": "application/json,text/html,application/xhtml+xml",
            }
        )
        self.pause_seconds = pause_seconds
        self._last_request = 0.0

    def get(self, url: str) -> requests.Response:
        wait = self.pause_seconds - (time.monotonic() - self._last_request)
        if wait > 0:
            time.sleep(wait)
        response = self.session.get(url, timeout=60)
        self._last_request = time.monotonic()
        response.raise_for_status()
        return response


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--companies",
        nargs="+",
        choices=sorted(COMPANIES),
        default=sorted(COMPANIES),
    )
    parser.add_argument("--cutoff", type=date.fromisoformat, default=DEFAULT_CUTOFF)
    parser.add_argument("--refresh", action="store_true")
    return parser.parse_args()


def recent_rows(submissions: dict[str, Any]) -> list[dict[str, str]]:
    recent = submissions["filings"]["recent"]
    keys = (
        "accessionNumber",
        "filingDate",
        "reportDate",
        "form",
        "primaryDocument",
    )
    row_count = len(recent["accessionNumber"])
    return [{key: str(recent[key][index]) for key in keys} for index in range(row_count)]


def choose_latest(rows: list[dict[str, str]], cutoff: date) -> list[dict[str, str]]:
    selected: list[dict[str, str]] = []
    for form in ("10-K", "10-Q"):
        candidates = [
            row
            for row in rows
            if row["form"] == form and date.fromisoformat(row["filingDate"]) <= cutoff
        ]
        if candidates:
            selected.append(max(candidates, key=lambda row: row["filingDate"]))
    return selected


def fetch_company(
    client: SecClient,
    company: str,
    cik: str,
    cutoff: date,
    refresh: bool,
) -> list[Filing]:
    company_dir = RAW_DIR / company
    company_dir.mkdir(parents=True, exist_ok=True)
    submissions_url = f"https://data.sec.gov/submissions/CIK{cik}.json"
    submissions_path = company_dir / "submissions.json"

    if refresh or not submissions_path.exists():
        submissions_bytes = client.get(submissions_url).content
        submissions_path.write_bytes(submissions_bytes)
    submissions = json.loads(submissions_path.read_text(encoding="utf-8"))

    results: list[Filing] = []
    for row in choose_latest(recent_rows(submissions), cutoff):
        accession = row["accessionNumber"]
        accession_compact = accession.replace("-", "")
        primary_document = row["primaryDocument"]
        archive_cik = str(int(cik))
        source_url = (
            f"https://www.sec.gov/Archives/edgar/data/{archive_cik}/"
            f"{accession_compact}/{primary_document}"
        )
        stem = f"{row['reportDate']}_{row['form'].lower().replace('-', '')}_{accession}"
        filing_path = company_dir / f"{stem}.html"

        if refresh or not filing_path.exists():
            filing_bytes = client.get(source_url).content
            filing_path.write_bytes(filing_bytes)
        else:
            filing_bytes = filing_path.read_bytes()

        results.append(
            Filing(
                company=company,
                cik=cik,
                form=row["form"],
                accession_number=accession,
                filing_date=row["filingDate"],
                reporting_date=row["reportDate"],
                primary_document=primary_document,
                source_url=source_url,
                local_file=str(filing_path.relative_to(ROOT)),
                checksum_sha256=hashlib.sha256(filing_bytes).hexdigest(),
                retrieved_at=date.today().isoformat(),
            )
        )
    return results


def main() -> None:
    args = parse_args()
    user_agent = os.environ.get("SEC_USER_AGENT", DEFAULT_USER_AGENT)
    client = SecClient(user_agent=user_agent)
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    filings: list[Filing] = []
    for company in args.companies:
        filings.extend(
            fetch_company(
                client,
                company,
                COMPANIES[company],
                args.cutoff,
                args.refresh,
            )
        )

    metadata = {
        "cutoff": args.cutoff.isoformat(),
        "sec_user_agent": user_agent,
        "filings": [asdict(filing) for filing in filings],
    }
    metadata_path = RAW_DIR / "filings_metadata.json"
    metadata_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(f"Cached {len(filings)} filings; metadata: {metadata_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
