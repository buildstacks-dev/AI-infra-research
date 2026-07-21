import csv
import json
import re
from pathlib import Path

from scripts.generate_charts import cash_flow_rows, comparison_rows
from scripts.normalize_data import additive_group_totals, flattened_rows
from scripts.validate_data import load_models

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
MARKDOWN_LINK = re.compile(r"!?(?P<image>!)?\[(?P<label>[^\]]*)\]\((?P<target>[^) ]+)")
HTML_LINK = re.compile(r"(?:href|src)=[\"'](?P<target>[^\"']+)[\"']")


def target_exists(source: Path, raw_target: str) -> bool:
    target = raw_target.split("#", 1)[0]
    if not target or target.startswith(("https://", "http://", "mailto:", "data:")):
        return True
    candidate = (source.parent / target).resolve()
    if candidate.exists():
        return True
    if candidate.suffix == ".html":
        return candidate.with_suffix(".qmd").exists()
    return False


def test_internal_site_links_resolve() -> None:
    missing: list[str] = []
    for path in sorted(SITE.rglob("*")):
        if path.suffix not in {".qmd", ".html"}:
            continue
        text = path.read_text(encoding="utf-8")
        targets = [match.group("target") for match in MARKDOWN_LINK.finditer(text)]
        targets.extend(match.group("target") for match in HTML_LINK.finditer(text))
        for target in targets:
            if not target_exists(path, target):
                missing.append(f"{path.relative_to(ROOT)} -> {target}")
    assert not missing, "Missing internal links:\n" + "\n".join(missing)


def test_markdown_images_have_alt_text() -> None:
    missing: list[str] = []
    for path in sorted(SITE.rglob("*.qmd")):
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"!\[(?P<alt>[^\]]*)\]\((?P<target>[^)]+)\)", text):
            if not match.group("alt").strip():
                missing.append(f"{path.relative_to(ROOT)} -> {match.group('target')}")
    assert not missing, "Images without alt text:\n" + "\n".join(missing)


def test_chart_manifest_matches_processed_evidence() -> None:
    evidence = json.loads(
        (ROOT / "data" / "processed" / "evidence.json").read_text(encoding="utf-8")
    )
    manifest = json.loads(
        (SITE / "assets" / "charts" / "chart-manifest.json").read_text(encoding="utf-8")
    )
    expected_comparison = [row["record_id"] for row in comparison_rows(evidence)]
    expected_cash = [row["record_id"] for row in cash_flow_rows(evidence)]
    assert manifest["company_comparison"]["record_ids"] == expected_comparison
    assert manifest["cash_flow_context"]["record_ids"] == expected_cash
    for item in manifest.values():
        assert (ROOT / item["chart"]).is_file()
        assert (ROOT / item["data"]).is_file()


def test_chart_downloads_and_svgs_match_processed_values() -> None:
    evidence = json.loads(
        (ROOT / "data" / "processed" / "evidence.json").read_text(encoding="utf-8")
    )
    expected_by_chart = {
        "company-comparison": comparison_rows(evidence),
        "cash-flow-context": cash_flow_rows(evidence),
    }
    for stem, expected_rows in expected_by_chart.items():
        with (SITE / "assets" / "data" / f"{stem}.csv").open(
            encoding="utf-8", newline=""
        ) as handle:
            published_rows = list(csv.DictReader(handle))
        assert len(published_rows) == len(expected_rows)
        for published, expected in zip(published_rows, expected_rows, strict=True):
            assert published["record_id"] == expected["record_id"]
            assert published["amount_usd"] == str(expected["amount_usd"])
            assert published["amount_label"] == expected["amount_label"]
            if stem == "company-comparison":
                assert published["included_in_obligation_total"].lower() == str(
                    expected["included_in_obligation_total"]
                ).lower()

        svg = (SITE / "assets" / "charts" / f"{stem}.svg").read_text(encoding="utf-8")
        for expected in expected_rows:
            assert expected["record_id"] in svg
            assert expected["amount_label"] in svg


def test_cash_flow_chart_windows_are_explicit_and_selected_consistently() -> None:
    evidence = json.loads(
        (ROOT / "data" / "processed" / "evidence.json").read_text(encoding="utf-8")
    )
    rows = cash_flow_rows(evidence)
    windows = {row["company"]: row["period_label"] for row in rows}
    assert windows == {
        "Alphabet": "3 months",
        "Microsoft": "3 months",
        "Amazon": "3 months",
        "Meta": "3 months",
        "Oracle": "12 months",
    }
    assert {row["record_id"] for row in rows if row["company"] == "Microsoft"} == {
        "msft-ocf-2026q3",
        "msft-cash-capex-2026q3",
    }


def test_group_totals_match_additive_evidence() -> None:
    evidence = json.loads(
        (ROOT / "data" / "processed" / "evidence.json").read_text(encoding="utf-8")
    )
    published = json.loads(
        (ROOT / "data" / "processed" / "group_totals.json").read_text(encoding="utf-8")
    )
    assert published == additive_group_totals(evidence)


def test_processed_evidence_matches_validated_manual_inputs() -> None:
    published = json.loads(
        (ROOT / "data" / "processed" / "evidence.json").read_text(encoding="utf-8")
    )
    assert published == flattened_rows()


def test_every_evidence_row_has_material_citation_metadata() -> None:
    evidence = json.loads(
        (ROOT / "data" / "processed" / "evidence.json").read_text(encoding="utf-8")
    )
    for row in evidence:
        assert row["source_url"].startswith("https://")
        assert len(row["source_locator"].strip()) >= 3
        assert row["last_verified"] <= "2026-07-20"


def test_main_synthesis_sections_keep_adjacent_citations() -> None:
    text = (SITE / "index.qmd").read_text(encoding="utf-8")

    def section(number: int) -> str:
        start = text.index(f"## {number}.")
        next_heading = f"## {number + 1}."
        end = text.find(next_heading, start)
        return text[start:] if end == -1 else text[start:end]

    assert section(2).count("](") >= 4
    assert section(5).count("](") >= 8
    assert section(7).count("](") >= 4
    assert section(8).count("](") >= 7


def test_reference_register_lists_every_registered_source_url() -> None:
    _, sources = load_models()
    register = (SITE / "references.qmd").read_text(encoding="utf-8")
    missing = [source.source_id for source in sources.sources if source.url not in register]
    assert not missing, "Sources absent from site/references.qmd: " + ", ".join(missing)
