# Apple Inc. (CIK 0000320193) — Revenue Report: FY2024 Q3 and First Nine Months

## Executive Summary
- Q3 FY2024 revenue (2024-03-31 to 2024-06-29): **USD 85,777 million** [S1].
- Nine-month FY2024 revenue (2023-10-01 to 2024-06-29): **USD 296,105 million** [S1].
- H1 revenue (calculated as nine-month minus Q3): **USD 210,328 million** (derived, not separately reported).
- Both required intervals were present in the SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources
- Source: SEC company-facts API for CIK 0000320193, concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31 [S1].
- Filing used: Form 10-Q, filed 2024-08-02 (accn 0000320193-24-000081), USD units [S1].
- Matching criteria: exact start and end dates, USD units, filing date on or before 2025-03-31; latest eligible filing per interval; repeated filings not additive.
- No web search, other APIs, or model memory were used for values.

## Background and Context
- The concept measures revenue from contracts with customers, excluding tax collected from the customer [S1].
- Apple's fiscal Q3 FY2024 spans 2024-03-31 to 2024-06-29; the nine-month cumulative period spans 2023-10-01 to 2024-06-29 [S1].
- The quarter and the cumulative period share the same end date (2024-06-29) but differ in start date; they are distinct figures and must not be conflated.

## Key Findings
| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 85,777 | 2024-03-31 | 2024-06-29 | [S1] |
| Nine-month revenue | 296,105 | 2023-10-01 | 2024-06-29 | [S1] |

- Both required intervals were found in the returned evidence; no "Unavailable" entries were needed.

## Detailed Analysis
- Q3 revenue of USD 85,777 million is the reported value for the quarter ending 2024-06-29 [S1].
- Nine-month revenue of USD 296,105 million is the reported cumulative value for the period beginning 2023-10-01 and ending 2024-06-29 [S1].
- H1 revenue is a derived figure: nine-month revenue minus Q3 revenue, representing the first two fiscal quarters (2023-10-01 to 2024-03-30).

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 210,328 | Nine-month revenue (296,105) minus Q3 revenue (85,777), USD millions |

- Calculation performed with exact Decimal arithmetic via the metrics tool; result is a calculation, not a separately reported fact.

## Risks and Limitations
- H1 revenue is derived by subtraction; it is not a directly reported figure in the source.
- The evidence is limited to the single 10-Q filing returned; no other periods, forms, or filings were used.
- Values are converted from USD to whole USD millions; original values were already whole millions, so no rounding distortion occurred.
- No investment recommendation is provided.

## Conclusion
- Apple's reported Q3 FY2024 revenue was USD 85,777 million and reported nine-month FY2024 revenue was USD 296,105 million [S1].
- The derived H1 revenue is USD 210,328 million.
- All requested intervals were available in the evidence; no gaps were identified.

## Sources
- [S1] SEC company-facts API, CIK 0000320193 (Apple Inc.), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, Form 10-Q filed 2024-08-02 (accn 0000320193-24-000081), USD units. https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json
