import hashlib
from pathlib import Path

from scripts.validate_data import cross_row_errors, load_models


def test_repository_evidence_and_sources_validate() -> None:
    evidence, sources = load_models()
    assert not cross_row_errors(evidence, sources)


def test_source_ids_are_unique() -> None:
    _, sources = load_models()
    ids = [source.source_id for source in sources.sources]
    assert len(ids) == len(set(ids))


def test_material_source_urls_are_exact_documents() -> None:
    _, sources = load_models()
    for source in sources.sources:
        assert "google.com/search" not in source.url
        assert source.url.startswith("https://")


def test_expected_repository_directories_exist() -> None:
    root = Path(__file__).resolve().parents[1]
    for relative in (
        "data/raw",
        "data/interim",
        "data/processed",
        "data/manual_overrides",
        "sources/source_notes",
        "site/company-notes",
    ):
        assert (root / relative).is_dir()


def test_cash_flow_deficit_direction_is_explicit() -> None:
    evidence, _ = load_models()
    rows = {row.record_id: row for row in evidence.evidence}
    assert rows["amzn-fcf-deficit-2026q1"].amount_direction.value == "negative"
    assert rows["orcl-fcf-deficit-2026"].amount_direction.value == "negative"


def test_registered_local_reference_caches_match_checksums() -> None:
    root = Path(__file__).resolve().parents[1]
    _, sources = load_models()
    for source in sources.sources:
        if not source.local_cache:
            continue
        assert source.checksum_sha256
        path = root / source.local_cache
        assert path.is_file()
        assert hashlib.sha256(path.read_bytes()).hexdigest() == source.checksum_sha256


def test_known_unreconciled_or_mixed_rows_are_never_additive() -> None:
    evidence, _ = load_models()
    rows = {row.record_id: row for row in evidence.evidence}
    nonadditive_ids = {
        "goog-debt-consolidated-2026q1",
        "goog-uncommenced-leases-2026q1",
        "goog-purchase-commitments-2026q1",
        "goog-vie-funding-2026q1",
        "meta-uncommenced-leases-2026q1",
        "meta-contractual-commitments-2026q1",
        "amzn-other-commitments-2026q1",
        "msft-openai-funding-remaining-2026q3",
    }
    assert all(not rows[record_id].included_in_obligation_total for record_id in nonadditive_ids)
