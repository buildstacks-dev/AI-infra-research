# Raw source cache

The acquisition scripts place SEC filings, official investor-relations documents,
and authoritative accounting or regulatory documents here.

Downloaded HTML and PDF files are intentionally ignored by Git. The repository
versions their canonical URLs, retrieval metadata, checksums, and targeted
excerpts. This keeps the work reproducible while avoiding redistribution of
copyrighted standards or unnecessary copies of public filings.

Run `uv run python -m scripts.fetch_reference_docs` for the pinned FASB/BIS PDFs
and the documented SEC fetch command for filing caches. Never edit downloaded
documents. Corrections and hand-entered facts belong in
`../manual_overrides/*.yml` and require a source and explanation.
