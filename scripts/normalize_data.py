"""Validate evidence, emit processed data, and generate the row-level audit."""

from __future__ import annotations

import csv
import json
from decimal import Decimal
from pathlib import Path
from typing import Any

from scripts.validate_data import cross_row_errors, load_models

ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = ROOT / "data" / "processed"
SITE_DATA_DIR = ROOT / "site" / "assets" / "data"
SITE_AUDIT_PATH = ROOT / "site" / "audit-report.qmd"
AUDIT_PATH = ROOT / "AUDIT_REPORT.md"
RESEARCH_CUTOFF = "2026-07-20"


def json_default(value: object) -> str:
    if isinstance(value, Decimal):
        return str(value)
    raise TypeError(f"Cannot serialize {type(value).__name__}")


def flattened_rows() -> list[dict[str, Any]]:
    evidence, sources = load_models()
    errors = cross_row_errors(evidence, sources)
    if errors:
        raise ValueError("\n".join(errors))
    rows = [row.model_dump(mode="json") for row in evidence.evidence]
    return sorted(rows, key=lambda row: (row["company"], row["category"], row["record_id"]))


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def additive_group_totals(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sum only validated additive rows within group and reporting date."""

    grouped: dict[tuple[str, str, str], Decimal] = {}
    row_ids: dict[tuple[str, str, str], list[str]] = {}
    for row in rows:
        if not row["included_in_obligation_total"]:
            continue
        key = (row["company"], row["reporting_period"], row["aggregate_group"])
        grouped[key] = grouped.get(key, Decimal(0)) + Decimal(str(row["amount_usd"]))
        row_ids.setdefault(key, []).append(row["record_id"])
    return [
        {
            "company": company,
            "reporting_period": reporting_period,
            "aggregate_group": aggregate_group,
            "amount_usd": str(amount),
            "component_record_ids": ";".join(sorted(row_ids[key])),
        }
        for key, amount in sorted(grouped.items())
        for company, reporting_period, aggregate_group in [key]
    ]


def money(value: object, direction: str = "magnitude") -> str:
    if value is None or value == "":
        return "Unknown"
    prefix = "−$" if direction == "negative" else "$"
    return f"{prefix}{Decimal(str(value)) / Decimal('1000000000'):,.1f}bn"


def audit_report(rows: list[dict[str, Any]], totals: list[dict[str, Any]]) -> str:
    lines = [
        "# Audit report",
        "",
        f"Research cutoff: **{RESEARCH_CUTOFF}**",
        "",
        (
            "This report is generated from the validated evidence file. "
            "“Included” means included in the labeled company comparison; it does "
            "not imply that unlike categories are added into one debt total. “Additive "
            "in group” permits summing only inside one measurement group and date. "
            "A minus sign is shown only where the evidence row explicitly records a "
            "negative direction; other stored amounts are non-negative magnitudes."
        ),
        "",
        "## Every evidence row",
        "",
        (
            "| ID | Company / period | Category | Amount | Comparison | "
            "Additive in group | Reason | Overlap / uncertainty | Source |"
        ),
        "|---|---|---|---:|---|---|---|---|---|",
    ]
    for row in rows:
        reason_parts: list[str] = []
        if row["inclusion_reason"]:
            reason_parts.append(f"Display/inclusion: {row['inclusion_reason']}")
        if row["exclusion_reason"]:
            reason_parts.append(f"Subtotal/exclusion: {row['exclusion_reason']}")
        reason = " ".join(reason_parts)
        overlap = row["possible_overlap"] or row["analyst_notes"]
        lines.append(
            "| {record_id} | {company} / {reporting_period} | {category} | {amount} | "
            "{comparison} | {total} | {reason} | {overlap} | {source} |".format(
                record_id=row["record_id"],
                company=row["company"],
                reporting_period=row["reporting_period"],
                category=row["category"],
                amount=money(row["amount_usd"], row["amount_direction"]),
                comparison="Included" if row["included_in_primary_comparison"] else "Excluded",
                total="Included" if row["included_in_obligation_total"] else "Excluded",
                reason=str(reason).replace("|", "/"),
                overlap=str(overlap).replace("|", "/"),
                source=(
                    f"[{row['source_id']}]({row['source_url']})<br>"
                    f"{str(row['source_locator']).replace('|', '/')}"
                ),
            )
        )

    lines.extend(
        [
            "",
            "## Permitted subtotals",
            "",
            (
                "These subtotals add rows only within the same validated group and "
                "reporting date. They must not be combined into one grand total."
            ),
            "",
            "| Company / period | Measurement group | Amount | Components |",
            "|---|---|---:|---|",
        ]
    )
    for total in totals:
        lines.append(
            "| {company} / {reporting_period} | {aggregate_group} | {amount} | "
            "{component_record_ids} |".format(
                amount=money(total["amount_usd"]),
                **total,
            )
        )

    uncertain = [
        row
        for row in rows
        if row["confidence"] in {"low", "unknown"}
        or row["confirmation_status"] in {"reported", "estimated", "unknown"}
        or row["possible_overlap"]
    ]
    lines.extend(["", "## Estimates and unresolved ambiguity", ""])
    if not uncertain:
        lines.append("No low-confidence, estimated, reported-only, unknown, or overlap rows.")
    else:
        for row in uncertain:
            lines.append(
                f"- **{row['record_id']}** ({row['confirmation_status']}, "
                f"{row['confidence']} confidence): {row['analyst_notes']}"
            )

    lines.extend(
        [
            "",
            "## Nikkei comparison rule",
            "",
            (
                "The independent reconstruction is not forced to equal $1.65 trillion. "
                "Any row-level disagreement with Nikkei is stated in analyst notes only "
                "when Nikkei's definition and value can be verified without reproducing "
                "paywalled material."
            ),
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    rows = flattened_rows()
    totals = additive_group_totals(rows)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    SITE_DATA_DIR.mkdir(parents=True, exist_ok=True)

    json_text = json.dumps(rows, indent=2, default=json_default) + "\n"
    (PROCESSED_DIR / "evidence.json").write_text(json_text, encoding="utf-8")
    (SITE_DATA_DIR / "evidence.json").write_text(json_text, encoding="utf-8")
    write_csv(PROCESSED_DIR / "evidence.csv", rows)
    write_csv(SITE_DATA_DIR / "evidence.csv", rows)
    totals_json = json.dumps(totals, indent=2, default=json_default) + "\n"
    (PROCESSED_DIR / "group_totals.json").write_text(totals_json, encoding="utf-8")
    (SITE_DATA_DIR / "group_totals.json").write_text(totals_json, encoding="utf-8")
    write_csv(PROCESSED_DIR / "group_totals.csv", totals)
    write_csv(SITE_DATA_DIR / "group_totals.csv", totals)
    report = audit_report(rows, totals)
    AUDIT_PATH.write_text(report, encoding="utf-8")
    site_report = (
        "---\n"
        'title: "Evidence audit report"\n'
        'description: "Generated inclusion, exclusion, overlap, and uncertainty ledger."\n'
        "---\n\n"
        + report.removeprefix("# Audit report\n\n")
    )
    SITE_AUDIT_PATH.write_text(site_report, encoding="utf-8")
    print(f"Normalized {len(rows)} rows and wrote {AUDIT_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
