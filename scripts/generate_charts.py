"""Generate the site's original, data-backed SVG charts and download tables."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
from typing import Any

import altair as alt

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_PATH = ROOT / "data" / "processed" / "evidence.json"
CHART_DIR = ROOT / "site" / "assets" / "charts"
DATA_DIR = ROOT / "site" / "assets" / "data"
MANIFEST_PATH = CHART_DIR / "chart-manifest.json"

COMPANY_ORDER = ["Alphabet", "Microsoft", "Amazon", "Meta", "Oracle"]
CATEGORY_LABELS = {
    "reported_debt": "Borrowing (reported basis)",
    "financing_obligation": "Financing obligation (carrying value)",
    "existing_finance_lease_liability": "Finance lease liability (PV)",
    "existing_operating_lease_liability": "Operating lease liability (PV)",
    "lease_not_yet_commenced": "Lease not yet commenced (nominal)",
    "purchase_commitment": "Purchase commitments (nominal)",
    "gpu_commitment": "GPU commitments",
    "server_commitment": "Server commitments",
    "power_commitment": "Power commitments",
    "cloud_capacity_commitment": "Cloud-capacity commitments",
    "guarantee": "Guarantees / backstops",
    "project_finance_backstop": "Project-finance backstops",
    "joint_venture_commitment": "Joint-venture commitments",
    "other_contractual_commitment": "Other commitments",
}
STATUS_LABELS = {
    "regulator_confirmed": "Regulator-confirmed",
    "company_confirmed": "Company-confirmed",
    "derived_from_filing": "Derived from filing",
    "reported": "Reported",
    "estimated": "Estimated",
    "unknown": "Unknown",
}
STATUS_GLYPHS = {
    "regulator_confirmed": "●",
    "company_confirmed": "◆",
    "derived_from_filing": "■",
    "reported": "△",
    "estimated": "≈",
    "unknown": "?",
}
CATEGORY_COLORS = [
    "#1b4f72",
    "#7d3c98",
    "#196f3d",
    "#7e5109",
    "#922b21",
    "#154360",
    "#512e5f",
    "#0e6251",
    "#784212",
    "#641e16",
]


def read_rows() -> list[dict[str, Any]]:
    """Load normalized evidence rows."""

    return json.loads(EVIDENCE_PATH.read_text(encoding="utf-8"))  # type: ignore[no-any-return]


def money_bn(value: object) -> str:
    """Format whole-dollar input as a compact USD-billion label."""

    amount = Decimal(str(value)) / Decimal("1000000000")
    return f"${amount:,.1f}bn"


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    """Write a stable chart download table."""

    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def comparison_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Select comparable, additive rows while preserving accounting groups."""

    selected: list[dict[str, Any]] = []
    for row in rows:
        if not row["included_in_primary_comparison"]:
            continue
        if row["aggregate_group"] not in {
            "balance_sheet_financing",
            "future_nominal_commitments",
        }:
            continue
        value = row["amount_usd"]
        if value is None:
            continue
        status = row["confirmation_status"]
        selected.append(
            {
                "record_id": row["record_id"],
                "company": row["company"],
                "reporting_period": row["reporting_period"],
                "aggregate_group": row["aggregate_group"],
                "category": row["category"],
                "subcategory": row["subcategory"],
                "category_label": CATEGORY_LABELS.get(
                    row["category"], row["category"].replace("_", " ").title()
                ),
                "amount_usd": value,
                "amount_bn": float(Decimal(str(value)) / Decimal("1000000000")),
                "amount_label": money_bn(value),
                "measurement_basis": row["nominal_or_present_value"],
                "confirmation_status": status,
                "status_label": STATUS_LABELS[status],
                "status_glyph": STATUS_GLYPHS[status],
                "confidence": row["confidence"],
                "source_id": row["source_id"],
                "source_url": row["source_url"],
                "possible_overlap": row["possible_overlap"] or "",
                "included_in_obligation_total": row["included_in_obligation_total"],
                "inclusion_reason": row["inclusion_reason"] or "",
                "exclusion_reason": row["exclusion_reason"] or "",
                "period_alignment_note": row["period_alignment_note"] or "",
            }
        )
    return sorted(
        selected,
        key=lambda item: (
            COMPANY_ORDER.index(item["company"]),
            item["aggregate_group"],
            item["category_label"],
        ),
    )


def comparison_panel(chart_rows: list[dict[str, Any]], group: str, title: str) -> Any:
    """Build one accounting-basis panel of the company comparison."""

    data = [row for row in chart_rows if row["aggregate_group"] == group]
    category_order = sorted({row["category_label"] for row in data})
    axis_max = max(row["amount_bn"] for row in data) * 1.75
    peer_counts: dict[tuple[str, str], int] = defaultdict(int)
    latest_period_by_company: dict[str, str] = {}
    next_slot_by_company: dict[str, int] = defaultdict(int)
    for row in data:
        peer_counts[(row["company"], row["category_label"])] += 1
        latest_period_by_company[row["company"]] = max(
            row["reporting_period"],
            latest_period_by_company.get(row["company"], row["reporting_period"]),
        )
        row["company_slot"] = f"slot-{next_slot_by_company[row['company']]}"
        next_slot_by_company[row["company"]] += 1
    slot_order = [
        f"slot-{slot}"
        for slot in range(max(next_slot_by_company.values()))
    ]
    for row in data:
        label = (
            row["subcategory"]
            if row["category"] == "other_contractual_commitment"
            or peer_counts[(row["company"], row["category_label"])] > 1
            else row["category_label"]
        )
        date_suffix = (
            f" · as of {row['reporting_period']}"
            if row["reporting_period"] != latest_period_by_company[row["company"]]
            else ""
        )
        additive_suffix = (
            "" if row["included_in_obligation_total"] else " · non-additive"
        )
        row["direct_label"] = (
            f"{label} · {row['amount_label']}{date_suffix}{additive_suffix}"
        )
    base = alt.Chart(alt.Data(values=data)).encode(  # type: ignore[no-untyped-call]
        x=alt.X(
            "amount_bn:Q",
            title="USD billions",
            axis=alt.Axis(grid=True, tickCount=6),
            scale=alt.Scale(domain=[0, axis_max]),
        ),
        y=alt.Y(
            "company:N",
            title=None,
            sort=COMPANY_ORDER,
            axis=alt.Axis(labelLimit=110),
        ),
        yOffset=alt.YOffset("company_slot:N", sort=slot_order),
        color=alt.Color(
            "category_label:N",
            legend=None,
            sort=category_order,
            scale=alt.Scale(domain=category_order, range=CATEGORY_COLORS[: len(category_order)]),
        ),
        tooltip=[
            alt.Tooltip("record_id:N", title="Record ID"),
            alt.Tooltip("company:N", title="Company"),
            alt.Tooltip("category_label:N", title="Category"),
            alt.Tooltip("amount_label:N", title="Amount"),
            alt.Tooltip("reporting_period:N", title="As of"),
            alt.Tooltip("measurement_basis:N", title="Basis"),
            alt.Tooltip("status_label:N", title="Status"),
            alt.Tooltip("confidence:N", title="Confidence"),
            alt.Tooltip(
                "included_in_obligation_total:N", title="Included in group subtotal"
            ),
            alt.Tooltip("exclusion_reason:N", title="Exclusion reason"),
        ],
    )
    bars = base.mark_bar(size=9, cornerRadiusEnd=2)
    markers = base.mark_point(filled=True, size=54, stroke="white", strokeWidth=0.8).encode(
        shape=alt.Shape(
            "status_label:N",
            title="Evidence status",
            scale=alt.Scale(
                domain=[
                    "Regulator-confirmed",
                    "Company-confirmed",
                    "Derived from filing",
                    "Reported",
                    "Estimated",
                ],
                range=["circle", "diamond", "square", "triangle-up", "cross"],
            ),
        )
    )
    labels = base.mark_text(
        align="left",
        baseline="middle",
        dx=8,
        fontSize=11,
    ).encode(
        text=alt.Text("direct_label:N"),
        color=alt.value("#172033"),
    )
    return (bars + markers + labels).properties(
        width=720,
        # A fixed panel height keeps Vega-Lite's yOffset categories inside each
        # company band. alt.Step here would multiply the step by the full
        # company/category cross-product and produce a several-thousand-pixel
        # chart as categories are added.
        height=440,
        title=alt.Title(
            title,
            subtitle="Bars are separate categories; they are not one debt total.",
        ),
    )


def save_company_comparison(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Save the two-panel company comparison and its data."""

    chart_rows = comparison_rows(rows)
    csv_path = DATA_DIR / "company-comparison.csv"
    write_csv(
        csv_path,
        chart_rows,
        [
            "record_id",
            "company",
            "reporting_period",
            "aggregate_group",
            "category",
            "subcategory",
            "category_label",
            "amount_usd",
            "amount_bn",
            "amount_label",
            "measurement_basis",
            "confirmation_status",
            "status_label",
            "confidence",
            "source_id",
            "source_url",
            "possible_overlap",
            "included_in_obligation_total",
            "inclusion_reason",
            "exclusion_reason",
            "period_alignment_note",
        ],
    )
    recognized = comparison_panel(
        chart_rows,
        "balance_sheet_financing",
        "Recognized borrowings and existing lease liabilities",
    )
    commitments = comparison_panel(
        chart_rows,
        "future_nominal_commitments",
        "Future disclosed commitments (nominal or explicitly labeled mixed basis)",
    )
    chart = (
        alt.vconcat(recognized, commitments, spacing=32)
        .resolve_scale(x="independent", color="shared", shape="shared")
        .configure_view(stroke=None)
        .configure_axis(labelFontSize=12, titleFontSize=12)
        .configure_title(fontSize=18, subtitleFontSize=12, anchor="start")
        .configure_legend(
            labelFontSize=11,
            titleFontSize=12,
            orient="bottom",
            columns=3,
            labelLimit=260,
        )
    )
    svg_path = CHART_DIR / "company-comparison.svg"
    chart.save(svg_path)
    return {
        "chart": str(svg_path.relative_to(ROOT)),
        "data": str(csv_path.relative_to(ROOT)),
        "record_ids": [row["record_id"] for row in chart_rows],
    }


def flow_period_label(row: dict[str, Any]) -> str:
    """Derive a visible cash-flow window from the row's filing metadata."""

    period_text = " ".join(
        [
            row.get("subcategory") or "",
            row.get("amount_basis") or "",
            row.get("source_locator") or "",
            row.get("period_alignment_note") or "",
        ]
    ).lower()
    if "nine month" in period_text:
        return "9 months"
    if "three month" in period_text or "quarter" in period_text:
        return "3 months"
    if "fiscal-year" in period_text or "fiscal year" in period_text:
        return "12 months"
    return "duration not standardized"


def cash_flow_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Take a latest, explicitly labeled OCF/cash-capex pair for each company."""

    by_company_period: dict[
        tuple[str, str, str], dict[str, dict[str, Any]]
    ] = defaultdict(dict)
    for row in rows:
        if row["aggregate_group"] != "period_cash_flow":
            continue
        if row["category"] not in {"operating_cash_flow", "capital_expenditures"}:
            continue
        if row["amount_usd"] is None:
            continue
        period_label = flow_period_label(row)
        key = (row["company"], row["reporting_period"], period_label)
        if row["category"] in by_company_period[key]:
            msg = (
                f"duplicate {row['category']} for {row['company']} "
                f"{row['reporting_period']} ({period_label})"
            )
            raise ValueError(msg)
        by_company_period[key][row["category"]] = row

    selected: list[dict[str, Any]] = []
    for company in COMPANY_ORDER:
        candidates = [
            (period, period_label, pair)
            for (candidate_company, period, period_label), pair in by_company_period.items()
            if candidate_company == company
            and {"operating_cash_flow", "capital_expenditures"}.issubset(pair)
        ]
        if not candidates:
            continue
        window_priority = {
            "3 months": 3,
            "12 months": 2,
            "9 months": 1,
            "duration not standardized": 0,
        }
        period, period_label, pair = max(
            candidates,
            key=lambda item: (item[0], window_priority[item[1]]),
        )
        for category in ("operating_cash_flow", "capital_expenditures"):
            row = pair[category]
            value = row["amount_usd"]
            measure = (
                "Operating cash flow"
                if category == "operating_cash_flow"
                else "Cash capital expenditures"
            )
            selected.append(
                {
                    "record_id": row["record_id"],
                    "company": company,
                    "company_period": f"{company} · {period_label}",
                    "reporting_period": period,
                    "period_label": period_label,
                    "measure": measure,
                    "amount_usd": value,
                    "amount_bn": float(Decimal(str(value)) / Decimal("1000000000")),
                    "amount_label": money_bn(value),
                    "direct_label": (
                        f"{'OCF' if category == 'operating_cash_flow' else 'Cash capex'} · "
                        f"{money_bn(value)}"
                    ),
                    "confirmation_status": row["confirmation_status"],
                    "confidence": row["confidence"],
                    "source_id": row["source_id"],
                    "source_url": row["source_url"],
                    "source_locator": row["source_locator"],
                }
            )
    return selected


def save_cash_flow_context(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Save a grouped cash-generation/capex context chart."""

    chart_rows = cash_flow_rows(rows)
    csv_path = DATA_DIR / "cash-flow-context.csv"
    write_csv(
        csv_path,
        chart_rows,
        [
            "record_id",
            "company",
            "company_period",
            "reporting_period",
            "period_label",
            "measure",
            "amount_usd",
            "amount_bn",
            "amount_label",
            "direct_label",
            "confirmation_status",
            "confidence",
            "source_id",
            "source_url",
            "source_locator",
        ],
    )
    axis_max = max(row["amount_bn"] for row in chart_rows) * 1.35
    company_period_order = [
        next(row["company_period"] for row in chart_rows if row["company"] == company)
        for company in COMPANY_ORDER
        if any(row["company"] == company for row in chart_rows)
    ]
    base = alt.Chart(alt.Data(values=chart_rows)).encode(  # type: ignore[no-untyped-call]
            x=alt.X(
                "amount_bn:Q",
                title="USD billions",
                axis=alt.Axis(grid=True),
                scale=alt.Scale(domain=[0, axis_max]),
            ),
            y=alt.Y("company_period:N", title=None, sort=company_period_order),
            yOffset=alt.YOffset(
                "measure:N", sort=["Operating cash flow", "Cash capital expenditures"]
            ),
            color=alt.Color(
                "measure:N",
                legend=None,
                sort=["Operating cash flow", "Cash capital expenditures"],
                scale=alt.Scale(range=["#276749", "#2b6cb0"]),
            ),
            tooltip=[
                alt.Tooltip("record_id:N", title="Record ID"),
                alt.Tooltip("company:N", title="Company"),
                alt.Tooltip("measure:N", title="Measure"),
                alt.Tooltip("amount_label:N", title="Amount"),
                alt.Tooltip("reporting_period:N", title="Period ended"),
                alt.Tooltip("period_label:N", title="Window"),
                alt.Tooltip("confidence:N", title="Confidence"),
            ],
        )
    bars = base.mark_bar(size=18, cornerRadiusEnd=2)
    labels = base.mark_text(
        align="left",
        baseline="middle",
        dx=6,
        fontSize=11,
    ).encode(
        text=alt.Text("direct_label:N"),
        color=alt.value("#172033"),
    )
    chart = (
        (bars + labels)
        .properties(
            width=720,
            height=420,
            title=alt.Title(
                "Cash-flow context across different reporting windows",
                subtitle=(
                    "Issuer labels show each window; absolute bars across 3 and 12 months "
                    "are not rankings."
                ),
            ),
        )
        .configure_view(stroke=None)
        .configure_axis(labelFontSize=12, titleFontSize=12)
        .configure_title(fontSize=18, subtitleFontSize=12, anchor="start")
    )
    svg_path = CHART_DIR / "cash-flow-context.svg"
    chart.save(svg_path)
    return {
        "chart": str(svg_path.relative_to(ROOT)),
        "data": str(csv_path.relative_to(ROOT)),
        "record_ids": [row["record_id"] for row in chart_rows],
    }


def main() -> None:
    """Create all charts and a manifest used by integrity tests."""

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    rows = read_rows()
    manifest = {
        "company_comparison": save_company_comparison(rows),
        "cash_flow_context": save_cash_flow_context(rows),
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(manifest)} charts and {MANIFEST_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
