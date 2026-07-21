# AI infrastructure commitments

This repository independently examines the claim that Alphabet, Microsoft,
Amazon, Meta, and Oracle have roughly $1.65 trillion of “hidden AI debt.” It
reconstructs the evidence from filings and authoritative accounting sources,
keeps unlike categories separate, and renders a static Quarto research site.

Research cutoff: **2026-07-20, 23:59 America/Los_Angeles**.

The project does not publish a single grand total. Conventional borrowing,
existing lease present values, nominal leases that have not commenced, purchase
and power commitments, contingent support, customer funding, period cash flows,
and future contracted revenue answer different questions. The evidence ledger
preserves those distinctions and records every inclusion, exclusion, overlap,
estimate, and unknown.

## Repository map

- `RESEARCH_PLAN.md` — questions, source policy, date rules, taxonomy, and
  publication gate.
- `data/manual_overrides/*.yml` — source-linked human-reviewed evidence inputs.
- `data/processed/` — normalized CSV/JSON generated from validated evidence.
- `sources/*.yml` — machine-readable source inventories.
- `sources/source_notes/` — detailed filing extracts and company reasoning.
- `scripts/` — acquisition, extraction, validation, normalization, and chart
  generation.
- `AUDIT_REPORT.md` — generated row-level inclusion/exclusion ledger.
- `site/` — Quarto article, methodology, company notes, charts, diagrams,
  limitations, source register, review checklist, and X draft.
- `tests/` — schema, amount, overlap, citation, link, and chart-integrity checks.

## Requirements

- [uv](https://docs.astral.sh/uv/)
- [Quarto](https://quarto.org/docs/get-started/)

Python is pinned to 3.12 in `.python-version`. The supported project range is
Python 3.12–3.13 because the current chart stack is not compatible with Python
3.14.

## Rebuild everything

From the repository root:

```bash
uv sync --locked --all-groups
uv run python -m scripts.fetch_reference_docs
uv run python -m scripts.validate_data
uv run python -m scripts.normalize_data
uv run python -m scripts.generate_charts
uv run ruff check .
uv run mypy scripts
uv run pytest
quarto render site
```

The rendered site is written to `site/_site/` and is intentionally ignored by
Git. To preview with live reload:

```bash
quarto preview site
```

Then open the local URL printed by Quarto.

## Refreshing SEC evidence

The fetcher uses canonical SEC submission metadata, a descriptive User-Agent,
rate limiting, local caches, and SHA-256 checksums:

```bash
SEC_USER_AGENT="AI infrastructure research contact@example.com" \
  uv run python -m scripts.fetch_sec
uv run python -m scripts.extract_filings
```

Some SEC requests returned HTTP 403 in the original research environment. The
repository therefore retains direct EDGAR URLs, accession numbers, exact filing
locators, and detailed source notes; it does not pretend the local SEC cache is
complete. Re-fetching and checksum review are explicit pre-publication tasks.

The FASB and BIS PDFs are also local-only. Recreate them from their registered
official URLs and verify their pinned SHA-256 hashes with:

```bash
uv run python -m scripts.fetch_reference_docs
```

## Data and chart integrity

`scripts/schema.py` rejects extra fields and invalid category/measurement
combinations. `scripts/validate_data.py` additionally prevents additive
parent/child rows, RPO in obligation totals, present-value labeling of
uncommenced leases, and automatic treatment of customer-supplied hardware as
cash. `scripts/generate_charts.py` writes a manifest that tests reconcile back to
processed evidence.

Negative cash-flow results are stored as non-negative magnitudes with an explicit
`amount_direction: negative` field that the audit renderer preserves. Unknown
amounts are null, never zero.

## GitHub Pages

Repository: <https://github.com/buildstacks-dev/AI-infra-research>  
Canonical site: <https://buildstacks-dev.github.io/AI-infra-research/>

The repository includes two workflows:

- `verify.yml` validates, tests, generates charts, and renders without
  publishing.
- `pages.yml` is **manual-only** (`workflow_dispatch`) and publishes the rendered
  site to `gh-pages` after repeating all checks.

The public repository, `main` branch, and GitHub Pages deployment were approved
and created on July 20, 2026. Future Pages releases remain manual so a reviewer
can inspect the evidence and complete `site/review-checklist.qmd` before each
publication.

## Editorial status

The published article and proposed X thread remain research drafts. They are
neutral and do not contain stock-price forecasts. X publication has not been
approved. Outstanding human-review items are listed in
`site/review-checklist.qmd`.
