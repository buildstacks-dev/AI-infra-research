"""Cross-row validation rules that prevent misleading aggregation."""

from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

import yaml
from pydantic import ValidationError

from scripts.schema import (
    AggregateGroup,
    AISpecificity,
    AmountBasis,
    Category,
    EvidenceFile,
    EvidenceRow,
    SourceInventory,
)

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_DIR = ROOT / "data" / "manual_overrides"
SOURCES_DIR = ROOT / "sources"


def load_yaml_lists(directory: Path, key: str) -> list[object]:
    """Merge a named top-level list from every YAML file in a directory."""

    values: list[object] = []
    for path in sorted(directory.glob("*.yml")):
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(document, dict) or key not in document:
            raise ValueError(f"{path.relative_to(ROOT)} must contain a top-level {key!r} list")
        items = document[key]
        if not isinstance(items, list):
            raise ValueError(f"{path.relative_to(ROOT)}: {key!r} must be a list")
        values.extend(items)
    return values


def load_models() -> tuple[EvidenceFile, SourceInventory]:
    evidence_raw = {"evidence": load_yaml_lists(EVIDENCE_DIR, "evidence")}
    sources_raw = {"sources": load_yaml_lists(SOURCES_DIR, "sources")}
    return EvidenceFile.model_validate(evidence_raw), SourceInventory.model_validate(sources_raw)


def cross_row_errors(
    evidence_file: EvidenceFile,
    source_inventory: SourceInventory,
) -> list[str]:
    errors: list[str] = []
    rows = evidence_file.evidence
    row_by_id = {row.record_id: row for row in rows}
    source_by_id = {source.source_id: source for source in source_inventory.sources}

    for row in rows:
        source = source_by_id.get(row.source_id)
        if source is None:
            errors.append(f"{row.record_id}: source_id {row.source_id!r} is absent")
        else:
            if row.source_type != source.source_type:
                errors.append(
                    f"{row.record_id}: source_type {row.source_type!r} does not match "
                    f"inventory value {source.source_type!r}"
                )
            if row.source_tier != source.source_tier:
                errors.append(
                    f"{row.record_id}: source_tier {row.source_tier} does not match "
                    f"inventory value {source.source_tier}"
                )
            if row.source_url != source.url:
                errors.append(f"{row.record_id}: source_url does not match source inventory")
        if row.parent_record_id:
            parent = row_by_id.get(row.parent_record_id)
            if parent is None:
                errors.append(f"{row.record_id}: parent_record_id does not exist")
            else:
                if parent.company != row.company:
                    errors.append(f"{row.record_id}: parent belongs to another company")
                if row.parent_category and parent.category != row.parent_category:
                    errors.append(f"{row.record_id}: parent_category does not match parent row")
                if (
                    row.included_in_obligation_total
                    and parent.included_in_obligation_total
                    and row.aggregate_group == parent.aggregate_group
                    and row.reporting_period == parent.reporting_period
                ):
                    errors.append(
                        f"{row.record_id}: parent and child are both additive in the same view"
                    )

        if row.category in {
            Category.EXISTING_FINANCE_LEASE_LIABILITY,
            Category.EXISTING_OPERATING_LEASE_LIABILITY,
        } and row.nominal_or_present_value not in {
            AmountBasis.CARRYING_VALUE,
            AmountBasis.PRESENT_VALUE,
        }:
            errors.append(f"{row.record_id}: recognized lease liability must be PV/carrying value")

        if (
            row.category is Category.LEASE_NOT_YET_COMMENCED
            and row.nominal_or_present_value is AmountBasis.PRESENT_VALUE
        ):
            errors.append(
                f"{row.record_id}: uncommenced lease cannot be presented as recognized PV"
            )

        if (
            row.category is Category.PURCHASE_COMMITMENT
            and row.ai_specificity is AISpecificity.AI_SPECIFIC
            and "AI" not in f"{row.quoted_evidence or ''} {row.analyst_notes}"
        ):
            errors.append(
                f"{row.record_id}: AI-specific purchase commitment lacks explicit evidence"
            )

        if row.included_in_obligation_total:
            if row.aggregate_group is AggregateGroup.BALANCE_SHEET_FINANCING and (
                row.nominal_or_present_value
                not in {AmountBasis.CARRYING_VALUE, AmountBasis.PRESENT_VALUE}
            ):
                errors.append(
                    f"{row.record_id}: balance-sheet subtotal requires carrying value or PV"
                )
            elif row.aggregate_group is AggregateGroup.FUTURE_NOMINAL_COMMITMENTS and (
                row.nominal_or_present_value is not AmountBasis.NOMINAL_UNDISCOUNTED
            ):
                errors.append(
                    f"{row.record_id}: future-commitment subtotal requires a nominal basis"
                )
            elif row.aggregate_group not in {
                AggregateGroup.BALANCE_SHEET_FINANCING,
                AggregateGroup.FUTURE_NOMINAL_COMMITMENTS,
            }:
                errors.append(
                    f"{row.record_id}: only recognized financing or future commitments "
                    "may enter subtotals"
                )

        if row.included_in_primary_comparison and row.aggregate_group not in {
            AggregateGroup.BALANCE_SHEET_FINANCING,
            AggregateGroup.FUTURE_NOMINAL_COMMITMENTS,
        }:
            errors.append(
                f"{row.record_id}: primary-comparison flag is reserved for the "
                "two company-chart measurement groups"
            )

    periods: dict[str, set[object]] = defaultdict(set)
    comparison_rows: dict[str, list[EvidenceRow]] = defaultdict(list)
    for row in rows:
        if row.included_in_primary_comparison:
            periods[row.company.value].add(row.reporting_period)
            comparison_rows[row.company.value].append(row)
    for company, company_periods in periods.items():
        if len(company_periods) > 1:
            for row in comparison_rows[company]:
                if not row.period_alignment_note:
                    errors.append(
                        f"{row.record_id}: mixed comparison periods require period_alignment_note"
                    )

    return errors


def main() -> int:
    try:
        evidence, sources = load_models()
    except (ValidationError, yaml.YAMLError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    errors = cross_row_errors(evidence, sources)
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1
    print(
        f"Validated {len(evidence.evidence)} evidence rows and "
        f"{len(sources.sources)} unique sources"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
