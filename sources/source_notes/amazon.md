# Amazon evidence notes

Research cutoff: **2026-07-20, 23:59 America/Los_Angeles**  
Last verified: **2026-07-20**  
Amounts are USD unless stated otherwise. Tables in the filings are in millions; amounts below are converted to billions where helpful.

## Bottom line for normalization

Amazon's latest balance-sheet date before the cutoff is **2026-03-31**. The filing discloses conventional debt, recognized leases, recognized build-to-suit financing obligations, leases not yet commenced, mixed purchase commitments, and customer RPO as different things. They must remain separate.

- Recognized conventional borrowings: **$121.906bn carrying value of long-term debt, including the current portion**, plus **$0.152bn** of separate working-capital borrowings.
- Recognized lease liabilities: **$104.942bn present value**; the related **$126.631bn undiscounted payments** are the maturity-table view of the same liabilities, not another obligation.
- Recognized financing obligations: **$8.540bn excluding future interest**; **$10.183bn including future interest** is the contractual-payment view of the same obligations.
- Leases not yet commenced: **$106.347bn nominal future payments**, not yet a lease liability.
- Unconditional purchase obligations: **$103.768bn nominal**, explicitly off balance sheet, but a mixed bucket containing energy, media, property/equipment, and software.
- Other commitments: **$18.813bn**, a mixed bucket that includes both liabilities and estimates for build-to-suit arrangements; it is not a clean off-balance-sheet infrastructure number.
- RPO for contracts longer than one year: **about $364bn**, primarily AWS future contracted revenue; exclude from every debt or spending total.
- Separate AI-company funding arrangements: a conditional **up-to-$20bn Anthropic financing facility** and a **$35bn OpenAI equity purchase commitment**. These are Amazon funding/investment commitments, not Amazon borrowing and not customer RPO.

Amazon itself presents a **$569.280bn “total commitments”** table. That total deliberately combines debt principal and interest, undiscounted payments for already-recognized leases and financing obligations, uncommenced leases, purchase obligations, and other commitments. It is useful as a payment-schedule reconciliation but is **not** a defensible “hidden debt” total.

## Source register

### AMZN-2025-10K

- Issuer/form: Amazon.com, Inc., Form 10-K
- Accession: **0001018724-26-000004**
- Filed: **2026-02-06**; accepted 2026-02-05 18:44:31 ET
- Fiscal reporting date: **2025-12-31**
- Filing index: <https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/0001018724-26-000004-index.htm>
- Inline filing: <https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm>
- Relevant locations: MD&A pp. 21-31; Note 1 pp. 41-50; Note 3 p. 54; Note 4 pp. 55-56; Note 6 pp. 57-59; Note 7 pp. 59-60; Note 10 pp. 67-71.
- Source tier/status: Tier 1; `regulator_confirmed`.

### AMZN-2026Q1-10Q

- Issuer/form: Amazon.com, Inc., Form 10-Q
- Accession: **0001018724-26-000014**
- Filed: **2026-04-30**; accepted 2026-04-29 18:48:09 ET
- Fiscal reporting date: **2026-03-31**
- Filing index: <https://www.sec.gov/Archives/edgar/data/1018724/000101872426000014/0001018724-26-000014-index.htm>
- Inline filing: <https://www.sec.gov/Archives/edgar/data/1018724/000101872426000014/amzn-20260331.htm>
- Relevant locations: balance sheet p. 6; cash-flow statement and supplemental data pp. 3, 7; Note 1 pp. 7-9; Note 2 pp. 10-12; Note 3 pp. 12-14; Note 4 pp. 14-16; Note 5 pp. 16-18; Note 8 pp. 21-24; MD&A pp. 25-34.
- Source tier/status: Tier 1; `regulator_confirmed`.

### AMZN-2025FY-IR

- Official release: “Amazon.com Announces Fourth Quarter Results”
- Published/report date: **2026-02-05** / year ended **2025-12-31**
- URL: <https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Fourth-Quarter-Results/default.aspx>
- Also furnished with the SEC on Form 8-K, accession **0001018724-26-000002**: <https://www.sec.gov/Archives/edgar/data/1018724/000101872426000002/amzn-20260205.htm>
- Relevant locator: CEO quotation and cash-flow/non-GAAP tables.
- Source tier/status: Tier 1; `company_confirmed` for the release and regulator-hosted furnished exhibit.

### AMZN-2026Q1-IR

- Official release: “Amazon.com Announces First Quarter Results”
- Published/report date: **2026-04-29** / quarter ended **2026-03-31**
- URL: <https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-First-Quarter-Results/>
- SEC exhibit: <https://www.sec.gov/Archives/edgar/data/1018724/000101872426000012/amzn-20260331xex991.htm> (Form 8-K accession **0001018724-26-000012**)
- Relevant locator: financial highlights and supplemental cash-flow table.
- Source tier/status: Tier 1; `company_confirmed` for the release and regulator-hosted furnished exhibit.

## Latest snapshot: obligations and adjacent items

| Category | As of / period | Amount | Definition and measurement basis | Balance-sheet status | AI specificity | Confirmation / confidence | Exact locator and short evidence | Overlap and treatment |
|---|---:|---:|---|---|---|---|---|---|
| `reported_debt` | 2026-03-31 | **$122.632bn face**; **$121.906bn carrying incl. current** | Total face value of long-term debt less $0.726bn unamortized discount/issuance cost; current portion $2.832bn and noncurrent carrying amount $119.074bn. | Recognized. | `mixed_or_company_wide`; March notes were issued for general corporate purposes. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 5, pp. 16-18. Short evidence: “total face value of long-term debt” and “general corporate purposes.” | Do not add the $203.538bn principal-and-interest schedule; it is the future cash-payment view of this debt. |
| `reported_debt` / short-term facilities | 2026-03-31 | **$0.152bn** | Borrowings under other working-capital credit facilities, included in accrued expenses and other. The $20bn syndicated facilities had no borrowings. | Recognized current liability. | `mixed_or_company_wide`. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 5, p. 18. Short evidence: “$152 million of borrowings outstanding.” | Separate from long-term debt table. The **$9.4bn unused letters of credit** is not borrowing and is excluded. |
| `existing_operating_lease_liability` | 2026-03-31 | **$91.617bn PV** | Present value of fixed operating-lease payments; current $12.550bn, noncurrent $79.067bn. | Recognized. | `mixed_or_company_wide`: lease population includes fulfillment, data center, office, stores, equipment, aircraft, and vehicles. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 3, pp. 12-14. Short evidence: “Present value of lease liabilities.” | Its **$110.135bn gross/undiscounted** maturity amount is the same obligation before imputed interest; never add both. |
| `existing_finance_lease_liability` | 2026-03-31 | **$13.325bn PV** | Present value of fixed finance-lease payments; current $1.578bn, noncurrent $11.747bn. | Recognized. | `mixed_or_company_wide`; leases include server/networking equipment and multiple facility classes. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 3, pp. 12-14. | Its **$16.496bn gross/undiscounted** maturity amount is not incremental. |
| Existing leases, maturity-table view | 2026-03-31 | **$126.631bn nominal** | $110.135bn operating plus $16.496bn finance lease payments, including future imputed interest. | Corresponding PV liability is recognized. | Mixed. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 3 and Note 4 table, pp. 14-15. | Parent/display row only; exclude from additive views containing the PV liabilities. |
| `financing_obligation` | 2026-03-31 | **$8.540bn carrying/ex-interest**; **$10.183bn nominal incl. interest** | Non-cancellable financing obligations for fulfillment-network and data-center facilities; current $0.340bn and noncurrent $8.2bn excluding interest. Weighted-average remaining term 15.0 years; imputed rate 3.1%. | Recognized in accrued expenses and other / other long-term liabilities. | `cloud_or_data_center_related` but also fulfillment-network; not AI-specific. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 4, pp. 14-15. Short evidence: “fulfillment network and data center facilities.” | Two measurement views of the same obligation. These arise when Amazon controls a build-to-suit asset and continues to control it after construction; do not call the nominal amount developer debt. |
| `lease_not_yet_commenced` | 2026-03-31 | **$106.347bn nominal** | Contractual future payments: remainder 2026 $5.135bn; 2027 $9.617bn; 2028 $7.215bn; 2029 $7.296bn; 2030 $7.292bn; thereafter $69.792bn. | Not yet a lease liability; disclosed contractual commitment. | `mixed_or_company_wide`; no facility-type or AI allocation is disclosed for this row. | `regulator_confirmed`; high for amount/basis; medium for economic allocation. | AMZN-2026Q1-10Q, Note 4, pp. 14-15. Short evidence: “Leases not yet commenced.” | Separate from recognized lease liabilities. Do not discount without contract-level timing/rates. |
| `purchase_commitment` parent | 2026-03-31 | **$103.768bn nominal** | Unconditional obligations for energy, digital-media content, property/equipment, and software; remainder 2026 $19.143bn; 2027 $15.825bn; 2028 $8.482bn; 2029 $7.327bn; 2030 $7.330bn; thereafter $45.661bn. | Filing says these are not reflected on the consolidated balance sheet. | `mixed_or_company_wide`; no separable GPU/server/AI amount. | `regulator_confirmed`; high for total and schedule, medium for infrastructure interpretation. | AMZN-2026Q1-10Q, Note 4, pp. 14-15. Short evidence: “not reflected on the consolidated balance sheets.” | Parent row. Do not create child dollar rows for energy, equipment, media, or software; allocations are undisclosed. Open normal-course orders that are generally cancellable are excluded from Amazon's table. |
| `power_commitment` (quantity disclosure) | 2026-03-31 | **~200m MWh**; no dollar total | Energy-contract quantities subject to derivative accounting; weighted-average remaining duration ~15 years, majority delivered beyond nine years. Some contracts extend 20 years and can settle net cash. | Derivative fair values are remeasured on balance sheet; aggregate asset/liability value is not separately disclosed here. Some contracts may qualify for NPNS or await regulatory approval. | `mixed_or_company_wide`; secures electricity for existing/future operations, without AI allocation. | `regulator_confirmed`; high for quantity/duration, unknown for dollars. | AMZN-2026Q1-10Q, Note 1, pp. 7-8. Short evidence: “secure electricity supply for our existing and future operations.” | Fixed/minimum energy purchases may also sit inside the $103.768bn purchase-obligation parent. No dollars means no additive row. Generation-only arrangements without a minimum are excluded from that parent. |
| `other_contractual_commitment` parent | 2026-03-31 | **$18.813bn nominal** | Asset-retirement obligations; estimated rent and tenant improvements for build-to-suit leases under construction; and liabilities for long-term digital-media content agreements. | Mixed: explicitly includes liabilities and estimates. | `mixed_or_company_wide`. | `regulator_confirmed`; high for total, low for infrastructure allocation. | AMZN-2026Q1-10Q, Note 4, pp. 14-15. | Do not label the full amount AI/data-center or fully off balance sheet. Amazon presents it separately from uncommenced leases, but build-to-suit interpretation still requires care. |
| Commitments-table total | 2026-03-31 | **$569.280bn nominal** | Sum of debt principal/interest, gross existing leases, financing obligations incl. interest, uncommenced leases, unconditional purchases, and other commitments. | Mixed recognized/unrecognized. | Mixed. | `regulator_confirmed`; high transcription, **not comparable as debt**. | AMZN-2026Q1-10Q, Note 4, pp. 14-15. | Non-additive display row. Never combine with its children or market it as “hidden debt.” |
| `remaining_performance_obligation` | 2026-03-31 | **~$364bn** | Commitments in customer contracts longer than one year for services Amazon expects to fulfill, primarily AWS; weighted-average remaining life 5.5 years. | Not recognized as revenue; not an infrastructure liability. A portion of customer billings/prepayments can separately appear as unearned revenue. | `cloud_or_data_center_related`, not wholly AI. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 1, p. 9. Short evidence: “primarily related to AWS.” | Exclude from every debt/commitment total. Year-end comparator was ~$244bn and 4.1 years; the $120bn increase is derived, but it should not be mechanically assigned to one customer. |
| Named customer contract within RPO context | announced Q1 2026 | **Existing $38bn expanded by $100bn over 8 years** | OpenAI commitment/commercial arrangement to buy AWS cloud services, including obligations related to performance of AWS chips. | Future contracted revenue to Amazon, not Amazon debt. | `ai_specific`. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 1, p. 9. Short evidence: “expansion ... by $100.0 billion over 8.0 years.” | Likely contributes to RPO, but Amazon does not supply a contract-to-RPO reconciliation. Do not add to the $364bn RPO. |
| `customer_prepayment` / unearned revenue | 2026-03-31 | **$20.887bn current + $4.4bn long-term = $25.287bn derived** | Unearned revenue is recorded when payment is received **or due** before performance; primarily AWS prepayments and Prime memberships. | Recognized liability. | Mixed; no AI allocation. | `derived_from_filing`; medium because the current and long-term pieces are combined and “received or due” is broader than cash collected. | AMZN-2026Q1-10Q balance sheet p. 6 and Note 1 p. 9. | Do not treat the full amount as cash customer funding, GPU funding, or negative infrastructure spending. Do not add to RPO; it can represent a billed/prepaid slice of future performance obligations. |
| `customer_supplied_hardware` | through cutoff | **Not disclosed** | No company disclosure located in the reviewed annual/interim filing that identifies customer-owned or customer-supplied GPUs/hardware. | Unknown. | Unknown. | `unknown`; unknown. | AMZN-2025-10K and AMZN-2026Q1-10Q reviewed. | Absence of a located disclosure is not proof no such arrangements exist. |
| Anthropic customer/investee financing facility | disclosed 2026-04-30; subsequent to 2026-03-31 | **Up to $20bn** | Facility expires 30 months after a defined liquidity event. No amount was available at inception; availability grows as Amazon reaches compute-capacity delivery milestones. Draws deliver cash to Anthropic in exchange for convertible notes or public stock. | Conditional future funding; no separately quantified liability disclosed. | `ai_specific`. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 2, pp. 11-12. Short evidence: “no amount available to be drawn” at inception. | A separate up-to-$5bn future-equity option reduces the facility if exercised; **never add $5bn to $20bn**. This is Amazon financing its customer/investee, not Amazon borrowing or RPO. |
| OpenAI equity purchase commitment | 2026-03-31 | **$35bn** | Commitment to buy additional Series C preferred shares; Amazon may invest earlier, otherwise purchase is triggered by specified milestones or a public listing; terminates if not invested by 2028-12-31, subject to acceleration. | Future funding commitment accounted for with private-company equity investments; filing does not isolate its carrying asset/liability value. | `ai_specific`. | `regulator_confirmed`; high. | AMZN-2026Q1-10Q, Note 2, pp. 11-12. Short evidence: “aggregate purchase price of $35.0 billion.” | Separate from the $15bn already invested in Q1, from OpenAI's AWS purchase commitment, and from Amazon's infrastructure commitments. |
| VIE / guarantee screen | 2026-03-31 | No project-debt guarantee amount disclosed | Anthropic and OpenAI investments are variable interests; Amazon says it is not primary beneficiary and maximum exposure is generally carrying value plus future funding commitments. | Investee entities not consolidated. | AI-specific investees. | `regulator_confirmed`; high for accounting conclusion, medium for exposure because no single total is given. | AMZN-2026Q1-10Q, Note 2, p. 12. | No Amazon guarantee of a third-party data-center developer's debt was located in the reviewed latest filings. Do not infer one from leases or financing obligations. |

## Contractual payment table, latest and annual comparator

All values below are **nominal future payments**, not present value. They reproduce Amazon's categories so a later pipeline can validate totals without treating the total as one kind of obligation.

| Category | 2025-12-31 | 2026-03-31 | Recognition / caution |
|---|---:|---:|---|
| Long-term debt principal and interest | $108.202bn | $203.538bn | Debt recognized at amortized cost; table includes future interest. |
| Operating lease liabilities | $106.914bn | $110.135bn | Undiscounted view of recognized operating leases. |
| Finance lease liabilities incl. interest | $14.917bn | $16.496bn | Undiscounted view of recognized finance leases. |
| Financing obligations incl. interest | $9.615bn | $10.183bn | Undiscounted view of recognized financing obligations. |
| Leases not yet commenced | $96.373bn | $106.347bn | Unrecognized lease commitment until commencement. |
| Unconditional purchase obligations | $84.772bn | $103.768bn | Off-balance-sheet mixed purchase bucket. |
| Other commitments | $18.868bn | $18.813bn | Mixed recognized/unrecognized bucket. |
| **Amazon table total** | **$439.661bn** | **$569.280bn** | Presentation total only; not “debt.” |

Source: AMZN-2025-10K Note 7 pp. 59-60 and AMZN-2026Q1-10Q Note 4 pp. 14-15. The quarter-over-quarter increase is driven partly by the March debt issuance and should not be described as a comparable increase in off-balance-sheet AI commitments.

## Capital spending, cash generation, and asset recognition

| Measure | 2025 | Q1 2026 | TTM ended 2026-03-31 | Basis / source |
|---|---:|---:|---:|---|
| Operating cash flow | $139.514bn | $26.032bn | $148.531bn | GAAP cash-flow statement; AMZN-2025-10K p. 34 and AMZN-2026Q1-10Q p. 3. |
| Gross cash purchases of property/equipment | $131.819bn | $44.203bn | $151.003bn | GAAP cash-flow statement. |
| Project-derived FCF: OCF less gross cash P&E purchases | **$7.695bn** | **$(18.171)bn** | **$(2.472)bn** | `derived_from_filing`; high arithmetic confidence. This follows the research-plan default and does not deduct acquisitions or debt/lease principal. |
| Amazon-reported P&E purchases net of proceeds/incentives | $128.320bn | $43.234bn (derived from $44.203bn less $0.969bn) | $147.299bn | Non-GAAP reconciliation basis. |
| Amazon-reported FCF | **$11.194bn** | Not presented for the standalone quarter | **$1.232bn** | OCF less net P&E purchases; AMZN-2025-10K MD&A p. 30 and AMZN-2026Q1-10Q MD&A p. 33 / Q1 release. |
| Total net additions to P&E | $142.352bn | $54.757bn | — | Includes non-cash activity, so it is not cash capex. AWS was $96.496bn in 2025 and $41.516bn in Q1 2026. |
| P&E acquired under finance leases | $2.911bn | $1.565bn | $4.422bn | Non-cash acquisition disclosure. |
| Increase in P&E acquired but not yet paid | $10.155bn | $9.920bn | $16.967bn | Supplemental non-cash disclosure; balances sit in accounts payable. |

Amazon's Q1 filing says cash capex primarily reflected technology infrastructure, “the majority” supporting AWS growth. The official Q1 release says the TTM increase in P&E purchases “primarily reflects investments in artificial intelligence.” That supports an AI-driven direction of change, but not an AI percentage for the balance sheet or commitments.

The official FY release says Amazon expected about **$200bn of 2026 capital expenditures across Amazon**, citing AI, chips, robotics, and low-earth-orbit satellites. This is a forward plan, not a contractual obligation and not AI-only. Source: AMZN-2025FY-IR, CEO quotation. `company_confirmed`; medium confidence for forecast realization.

## Depreciation, useful lives, and impairment

- Property/equipment depreciation and amortization was **$41.860bn in 2025**, including $3.284bn of finance-lease asset amortization. AWS's allocated share was **$21.450bn**. Source: AMZN-2025-10K, Note 3 p. 54 and Note 10 p. 71; `regulator_confirmed`, high.
- Q1 2026 property/equipment depreciation and amortization was **$12.834bn**, of which AWS was **$7.277bn**. The cash-flow statement's broader $18.945bn adjustment also includes content, operating-lease assets, and other amortization, so do not substitute it for P&E depreciation. Source: AMZN-2026Q1-10Q, Note 8 p. 24 and cash-flow statement p. 3.
- At 2025-12-31, estimated lives were: servers/network equipment **5-6 years**; heavy equipment **10-13 years**; other equipment 3-10 years; buildings up to 40 years/remaining underlying life. Amazon changed servers from five to six years effective 2024-01-01, then changed a subset from six back to five years effective 2025-01-01 because of faster technology development, particularly AI/ML. The 2025 shortening increased depreciation/amortization by **$1.4bn**, reduced net income by **$1.0bn**, and reduced basic and diluted EPS by **$0.10**, primarily in AWS. Source: AMZN-2025-10K, Note 1 pp. 41 and 46-47; `regulator_confirmed`, high.
- Amazon reviews long-lived assets, including lease assets, when triggering events occur. Recoverability uses undiscounted probability-weighted cash flows; any loss is carrying amount less fair value. Amazon recorded approximately **$1.3bn** of asset impairments in 2025, primarily property/equipment and operating leases related to physical stores; it did not disclose a separate AI-infrastructure impairment amount. Source: AMZN-2025-10K, Note 1 pp. 41 and 50; `regulator_confirmed`, high for the total/policy, unknown for an AI-only amount.

## Interpretation and non-additivity rules

1. **Recognized borrowing is not the same as the payment schedule.** Use $121.906bn carrying value for long-term debt, not $203.538bn principal and interest, in a balance-sheet debt view.
2. **Existing lease PV is not additive with gross rent.** Use either $104.942bn PV or $126.631bn nominal, labeled clearly.
3. **The $106.347bn uncommenced-lease amount is nominal and off balance sheet at the reporting date.** Upon commencement, Amazon's policy recognizes a lease asset and liability at the present value of fixed payments.
4. **The $103.768bn purchase bucket cannot be split into GPUs, servers, power, and media from public data.** It is not defensible to call all of it AI infrastructure.
5. **Power can overlap purchase obligations.** The 200m-MWh derivative quantity is a physical/contract-duration disclosure, not an incremental dollar commitment.
6. **RPO and named AWS customer contracts are future revenue.** The OpenAI AWS commitment must not be added to Amazon obligations or to the $364bn RPO parent.
7. **Customer prepayments are not all cash-funded infrastructure.** Amazon's unearned-revenue policy includes amounts received or merely due, and includes Prime.
8. **The Anthropic facility and OpenAI equity commitment run in the opposite direction from customer RPO:** Amazon may send cash and receive securities. Keep them outside infrastructure purchase/lease totals and outside conventional debt.

## Unresolved questions / manual-review flags

- Amazon does not allocate the **$106.347bn uncommenced leases** between data centers, fulfillment, offices, stores, equipment, or other assets.
- Amazon does not allocate the **$103.768bn purchase obligations** among energy, media, property/equipment, software, GPUs, servers, or AI.
- The filing gives **200m MWh**, duration, and accounting for certain energy contracts but no aggregate nominal dollar spend or separately stated fair-value balance.
- No exact amount of developer/project debt economically supported by Amazon leases is disclosed. Financing obligations are Amazon-recognized build-to-suit obligations, not evidence that every lessor's debt is guaranteed.
- The precise overlap between Amazon's conditional Anthropic/OpenAI funding commitments and any internal liquidity/capex plan is undisclosed.
- Amazon does not reconcile the $364bn RPO by customer, and the OpenAI expansion must not be assumed to explain the full quarterly increase.
- No customer-supplied-GPU or customer-owned-hardware amount was located in the reviewed filings.
- Amazon quantifies the 2025 income-statement effect of its server-useful-life change, but it does not disclose an AI-only asset base, remaining depreciation tail, or cash-flow effect; do not extrapolate one.
