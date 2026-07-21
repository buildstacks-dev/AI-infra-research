# Microsoft — primary-source findings

Research cutoff: **2026-07-20, 23:59 America/Los_Angeles**. Currency is USD; tables below use **billions** unless stated otherwise. Microsoft has a June fiscal year-end. The latest filing available at the cutoff is the quarter ended March 31, 2026 (fiscal Q3 2026); its latest annual filing is the year ended June 30, 2025.

## Primary-source register

| Source ID | Source | Publication / filing date | Fiscal reporting date | Accession | Canonical URL |
|---|---|---:|---:|---|---|
| `microsoft-2026q3-10q` | Microsoft Form 10-Q | 2026-04-29 | 2026-03-31 | `0001193125-26-191507` | https://www.sec.gov/Archives/edgar/data/789019/000119312526191507/msft-20260331.htm |
| `microsoft-2025-10k` | Microsoft Form 10-K | 2025-07-30 | 2025-06-30 | `0000950170-25-100235` | https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/msft-20250630.htm |
| `microsoft-2025-annual-ir` | Microsoft FY2025 annual report (official IR rendering) | 2025-07-30 | 2025-06-30 | same 10-K | https://www.microsoft.com/investor/reports/ar25/index.html |
| `microsoft-2026q1-call` | Microsoft FY2026 Q1 earnings call | 2025-10-29 | 2025-09-30 | n/a | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q1 |
| `microsoft-2026q2-call` | Microsoft FY2026 Q2 earnings call | 2026-01-28 | 2025-12-31 | n/a | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2 |
| `microsoft-2026q3-call` | Microsoft FY2026 Q3 earnings call | 2026-04-29 | 2026-03-31 | n/a | https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3 |

SEC facts are `regulator_confirmed`; call statements are `company_confirmed`; arithmetic is `derived_from_filing`. Directly defined filing facts have **high** confidence unless an overlap/scope caveat is stated.

## Bottom line at the latest reporting date

Microsoft’s disclosed infrastructure exposure is not a single debt measure. At March 31, 2026 it had $40.262 billion of conventional debt carrying value, $85.170 billion of recognized lease liabilities, and $196.6 billion of nominal payments for leases not yet commenced. The last annual filing separately reported datacenter construction and purchase commitments, but Microsoft did not roll those two figures forward in its March 10-Q. Its roughly $190 billion calendar-2026 capex outlook is a forecast, not another contractual-obligation row. Its $633 billion RPO is future contracted revenue and must be excluded from any obligation total.

### Conventional borrowing and leases at March 31, 2026

| Item | Amount / basis | Balance-sheet and cash status | AI specificity | Locator and overlap | Confidence |
|---|---|---|---|---|---|
| Conventional long-term debt, including current portion | **$40.262** carrying value: $8.839 current plus $31.423 noncurrent; face value **$46.156** | Recognized senior unsecured obligations. Estimated fair value was $36.6. | Company-wide financing, not AI-specific. | `microsoft-2026q3-10q`, Note 9, “Debt” table and balance sheet. Do not use face value, fair value, and carrying value in the same additive view. | High |
| Existing operating-lease liability | **$22.238** present-value liability: $5.535 current plus $16.703 noncurrent | Recognized with $24.403 operating ROU assets. | Mixed datacenters, offices, R&D facilities, and equipment; no AI allocation. | Note 12, supplemental balance-sheet table. Corresponds to the operating maturity schedule below. | High |
| Existing finance-lease liability | **$62.932** present-value liability: $4.063 current plus $58.869 noncurrent | Recognized; associated finance-lease PP&E was $63.717 net ($77.633 cost less $13.916 accumulated depreciation). | Mixed but heavily datacenter-related; filing does not isolate AI. | Note 12. Corresponds to the finance maturity schedule below. | High |
| Undiscounted payments on commenced operating leases | **$24.855** nominal: remaining FY2026 $1.735; FY2027 $5.910; FY2028 $4.207; FY2029 $3.011; FY2030 $2.476; thereafter $7.516 | Future cash schedule; less $2.617 imputed interest equals the $22.238 liability. | Same mixed scope. | Note 12, maturity table. **Do not add to the recognized liability.** | High |
| Undiscounted payments on commenced finance leases | **$84.602** nominal: remaining FY2026 $1.633; FY2027 $6.786; FY2028 $6.864; FY2029 $6.232; FY2030 $6.126; thereafter $56.961 | Future cash schedule; less $21.670 imputed interest equals the $62.932 liability. | Same mixed scope. | Note 12, maturity table. **Do not add to the recognized liability.** | High |
| Leases not yet commenced | **$196.6** nominal future payments | Not included in current lease liabilities. Expected commencement FY2026–FY2031 with terms 1–21 years. | Primarily datacenters; cloud/data-center related and plausibly AI-supporting, but no disclosed AI share. | Note 12, final paragraph. Separate from commenced schedules. | High |

The two March commenced schedules total **$109.457** nominal while their related balance-sheet liabilities total **$85.170** present value. Adding either pair would double count. Adding the $196.6 uncommenced amount produces an approximate nominal lease-payment view, not debt carrying value, and is unnecessary for the core dataset because the components should remain visible.

### Annual-only construction and purchase detail (not silently rolled forward)

Microsoft did not repeat or update the construction-commitment and purchase-commitment amounts in the March 2026 10-Q. Retain the following rows with the **June 30, 2025** as-of date:

| Category | Amount / payment timing | Recognition and scope | AI specificity | Exact locator and overlap | Confidence |
|---|---|---|---|---|---|
| Construction commitments | **$32.149** nominal: $26.859 due FY2026 and $5.290 thereafter | Commitments for new buildings, improvements, and leasehold improvements, primarily datacenters. Expenditures generally become PP&E/leasehold assets as work is performed. | Datacenter-related, but no AI allocation. | `microsoft-2025-10k`, MD&A “Contractual Obligations”; Note 6, final PP&E paragraph. Annual table treats this as separate from purchase commitments. | High as of 2025-06-30; stale at cutoff |
| Purchase commitments | **$109.953** nominal: $103.940 due FY2026 and $6.013 thereafter | Primarily datacenters; includes open purchase orders and take-or-pay contracts. The filing does not split servers, GPUs, power, or services. | Datacenter-related/mixed. Management elsewhere explicitly links capex to cloud and AI, but no AI allocation is supportable. | MD&A “Contractual Obligations,” footnote (d). Filing says these are not presented in construction commitments, so those two categories are nonoverlapping within this annual table. | High as of 2025-06-30; medium current relevance |
| Contractual lease parent total | **$178.701** nominal, including imputed interest: $12.798 due FY2026 and $165.903 thereafter | Contains commenced lease payments and additional uncommenced leases at the annual reporting date. | Mixed, primarily datacenters plus offices/R&D/equipment. | Annual contractual-obligations table. It approximately reconciles to $25.481 operating payments + $60.506 finance payments + $92.7 uncommenced leases (rounding explains the small difference). **Never add the parent to those children.** | High |
| Total annual contractual-obligations table | **$397.045** nominal future payments | Includes debt principal $49.206, debt interest $27.036, construction $32.149, leases $178.701, and purchases $109.953. | Mixed company-wide, not an AI measure. | MD&A “Material Cash Requirements and Other Obligations.” This is **not** reported debt and must not be combined with balance-sheet debt/lease liabilities. | High |

No separately quantified GPU/server, power, renewable-energy, or cloud-capacity commitment was disclosed beyond the purchase-commitment and lease scopes above. Unknown is not zero; do not allocate the $109.953 without contract evidence.

### Strategic funding, supplier-related assets, guarantees, and VIEs

| Item | Amount / basis | Treatment | AI specificity | Locator / overlap | Confidence |
|---|---|---|---|---|---|
| OpenAI funding commitment | **$13.0** total commitment; **$11.8 funded** at March 31, leaving **$1.2 unfunded (derived)** | Equity-method investment in an unconsolidated VIE; Microsoft says it is not OpenAI’s primary beneficiary. This is investment funding, not a datacenter lease or customer RPO. | Explicitly AI-specific, but not disclosed as infrastructure funding. | `microsoft-2026q3-10q`, Note 1, “Investments.” Do not add $13.0 and $11.8; use $1.2 only for remaining commitment. | High inputs / high derivation |
| Server-component facilitation receivables | **$17.8** at March 31, up from $8.2 at June 30 | Recognized in other current assets; a receivable/asset, not an unpaid purchase commitment or customer prepayment. | Explicitly server-related; AI share not disclosed. | Note 1, “Contract Balances and Other Receivables.” Potentially connected to the supply chain behind purchase commitments, but no reconciliation. | High |
| Restricted investments under supplier agreement | **$11.5**: $2.8 short-term investments and $8.7 equity/other investments | Recognized assets restricted by a supplier agreement, not debt. | Supplier/infrastructure link; AI allocation unknown. | Same Note 1 paragraph. Do not add as an obligation. | High |
| Guarantees / project-finance backstops | **No separately quantified material amount located** | The reviewed filings disclose ordinary contingencies but no Alphabet-like infrastructure guarantee or credit-derivative notional. This is an unknown/negative finding, not a zero. | Unknown. | Full-text review of annual/interim commitments, leases, contingencies, VIE, and liquidity sections. | Medium |

### Revenue-side and customer-arrangement facts — excluded from obligation totals

| Item | Amount / definition | Treatment | Locator / caveat | Confidence |
|---|---|---|---|---|
| Total remaining performance obligations | **$633** at March 31, 2026 | Revenue Microsoft expects to recognize for products/services not yet transferred; includes unearned revenue and amounts expected to be invoiced. About 30% expected in next 12 months. **Not debt or future infrastructure spend.** | `microsoft-2026q3-10q`, Note 11, final paragraph; MD&A critical estimate. | High |
| Commercial RPO | **$627**, weighted-average duration about 2.5 years; about 25% expected in next 12 months | Commercial subset of total RPO, not additive to $633. The Q3 call says growth includes Azure commitments from OpenAI, but it does not update the OpenAI share at March 31. | Note 11; `microsoft-2026q3-call`, Amy Hood prepared remarks. Do not apply the prior quarter's 45% customer share to this later balance. | High total; unknown current customer split |
| Historical OpenAI share of commercial RPO | At December 31, commercial RPO was **$625** and **approximately 45%** was from OpenAI (about **$281 derived**) | Customer-level future contracted revenue at the Q2 date, not Microsoft debt, spending, or a customer prepayment. The approximate derived dollars are analytical context only. | `microsoft-2026q2-call`, Amy Hood prepared remarks and Q&A. This is a historical subset/alternate period, not additive to either the $625 parent or March's $627. | Company-confirmed percentage/parent; high; derived dollars medium precision |
| Incremental OpenAI Azure-services contract | **$250** announced in October 2025 | OpenAI contracted to buy additional Azure services. This is customer demand/future Microsoft revenue, not an obligation of Microsoft to spend $250 or proof of customer-funded hardware. | `microsoft-2026q1-call`, Satya Nadella prepared remarks. Q1 bookings/RPO excluded the just-announced commitment; the Q2 call says the large OpenAI Azure commitment drove bookings. It therefore likely contributes materially to later RPO, but Microsoft publishes no exact contract-to-RPO reconciliation. | Company-confirmed contract value / high; overlap with later RPO high |
| Unearned revenue | **$53.677**: $50.924 current and $2.753 noncurrent | Contract liability. Mainly volume licensing that may include cloud/Software Assurance, plus other offerings paid in advance. It is included within RPO context and is not evidence of customer-funded data-center construction. | Q3 balance sheet; MD&A “Unearned Revenue”; Note 11 roll-forward. | High |
| Customer prepayments for infrastructure / customer-supplied hardware | **No separately quantified disclosure located** | Unearned revenue cannot be relabeled as infrastructure prepayment. No filing evidence establishes customer-supplied GPUs/servers. | Full-text review of latest 10-K/10-Q. | Medium (negative finding) |

## Capital investment, cash flow, depreciation, and useful lives

| Period / metric | Amount | Definition and interpretation | Locator | Status / confidence |
|---|---:|---|---|---|
| Calendar 2026 capital-expenditure outlook | **~$190**, including **~$25** from higher component pricing | Management forecast for capital expenditures, not a signed purchase commitment, recognized liability, or reported debt balance. The call links the spending to GPU, CPU, and storage capacity and cloud/AI demand. The $25 pricing effect is contained in $190 and is not incremental. | `microsoft-2026q3-call`, Amy Hood prepared remarks, “capital expenditures.” | Company-confirmed outlook / high existence; medium eventual amount |
| Fiscal Q3 2026 operating cash flow | **$46.679** | GAAP cash from operations. | Q3 cash-flow statement; earnings call rounds to $46.7. | Regulator-confirmed / high |
| Fiscal Q3 2026 cash PP&E additions | **$30.876** | Cash paid for property and equipment. | Q3 cash-flow statement; earnings call rounds to $30.9. | Regulator-confirmed / high |
| Fiscal Q3 2026 free cash flow | **$15.803 derived**, $15.8 company-reported | $46.679 OCF less $30.876 cash PP&E. Excludes noncash finance-lease additions. | Filing arithmetic; `microsoft-2026q3-call`. | Derived/company-confirmed / high |
| Fiscal Q3 2026 company capex measure | **$31.9** | CFO’s measure; roughly two-thirds short-lived assets, mainly GPUs/CPUs, and one-third long-lived assets supporting monetization for 15+ years. CFO separately cited $4.7 of finance leases, primarily large datacenter sites. | Q3 earnings call, Amy Hood prepared remarks. Do not add $31.9, $30.876, and $4.7; receipt/payment and lease timing differ. | Company-confirmed / medium cross-measure reconciliation |
| Nine months ended March 31, 2026 OCF / cash PP&E / derived FCF | **$127.494 / $80.146 / $47.348** | Project-standard FCF is OCF less cash PP&E. | Q3 cash-flow statement. | Regulator-confirmed inputs; derived FCF / high |
| FY2025 OCF / cash PP&E / derived FCF | **$136.162 / $64.551 / $71.611** | Same definitions for year ended June 30, 2025. | FY2025 cash-flow statement. | Regulator-confirmed inputs; derived FCF / high |
| Depreciation | **$9.0** fiscal Q3 and **$24.0** fiscal nine months; **$22.0** FY2025 | PP&E depreciation. Finance-lease asset amortization is separately disclosed in lease cost ($1.406 Q3, $3.856 nine months). | Q3 Note 6 PP&E; Note 12 leases; FY2025 Note 6. | High |
| PP&E, net | **$283.228** at March 31, up from $204.966 at June 30 | Carrying amount after accumulated depreciation of $111.723. Includes finance-lease PP&E. | Q3 balance sheet / Note 6. | High |

Annual accounting policy (`microsoft-2025-10k`, Note 1):

- PP&E uses straight-line depreciation over the shorter of estimated useful life or lease term: internal-use software **3 years**; computer equipment **2–6 years**; buildings/improvements **5–15 years**; leasehold improvements **3–15 years**; furniture/equipment **1–10 years**; land is not depreciated.
- Operating leases are presented as operating ROU assets, other current liabilities, and operating lease liabilities. Finance leases are presented in PP&E, other current liabilities, and other long-term liabilities.
- No new tangible-asset useful-life change was disclosed in the reviewed FY2025 annual or March 2026 interim filing.
- Microsoft tests goodwill annually on May 1 and between tests upon indicators; it found no impairment in the May 2023–2025 tests. Intangible assets are evaluated when events/circumstances suggest revised lives or impairment; no material intangible impairment occurred in FY2023–FY2025. The latest Q3 filing mentions Gaming impairment/related expense but does not identify it as an AI-infrastructure asset impairment.

## Year-end-to-March lease movement (lineage, not additive)

| Measure | 2025-06-30 | 2026-03-31 | Comment |
|---|---:|---:|---|
| Conventional debt carrying value | $43.151 | $40.262 | Senior unsecured debt; face values differ. |
| Operating-lease liability | $22.861 | $22.238 | Present value. |
| Finance-lease liability | $46.172 | $62.932 | Present value; substantial new datacenter finance leases. |
| Uncommenced lease payments | $92.7 | $196.6 | Nominal future payments, primarily datacenters, not yet recognized. |
| Total RPO | $375 | $633 | Future revenue; $368 and $627 were commercial portions at the two dates. |

## Short source-language extracts

- March 10-Q (Note 12): “additional leases, primarily for datacenters, that had not yet commenced of $196.6 billion.”
- FY2025 10-K (MD&A): “Purchase commitments primarily relate to datacenters and include open purchase orders and take-or-pay contracts.”
- FY2026 Q3 call: “roughly two thirds of our capex was for short-lived assets, primarily GPUs and CPUs.”
- FY2026 Q2 call: “Approximately 45% of our commercial RPO balance is from OpenAI.”

## Unresolved items / cautions for the dataset

1. The June 2025 $32.149 construction and $109.953 purchase commitments are the most recent detailed figures, but the March 2026 10-Q does not update them. Do not portray them as March balances or mechanically subtract nine-month cash capex.
2. Microsoft does not allocate purchase commitments among GPUs, CPUs, servers, power, third-party cloud capacity, and other datacenter items. Do not estimate an AI share.
3. The annual $178.701 lease row is a parent combining commenced and uncommenced future payments. It must not be added to Note 13’s maturity schedules or $92.7 uncommenced amount.
4. Q3 call capex ($31.9), cash PP&E ($30.876), finance-lease ROU additions in the filing ($4.009), and the CFO’s “total finance leases” ($4.7) are distinct measures affected by receipt, payment, and commencement timing. The public materials do not fully reconcile the $0.691 difference between the two lease-addition references.
5. Microsoft quantified OpenAI at approximately 45% of the **December 31** $625 commercial RPO, but did not update that share for March's $627 balance. The separately announced $250 Azure commitment likely overlaps later RPO; no exact reconciliation is public. All are future-revenue measures and cannot offset leases/purchases in an obligation total.
6. No separately quantified infrastructure guarantee/backstop, customer infrastructure prepayment, or customer-supplied hardware figure was located. Preserve these as unknown rather than zero.
7. The roughly $190 calendar-2026 capex outlook includes about $25 of higher component pricing and likely converts portions of existing purchase/lease arrangements into assets over time. It is a forecasted investment measure, not another contractual-commitment parent to add to the June 2025 commitment table.
