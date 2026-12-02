# Microsoft FY2024 Q3 and First Nine Months — Revenue Report

## Executive Summary
- The required evidence (SEC company-facts for CIK 789019, concept `RevenueFromContractWithCustomerExcludingAssessedTax`) was retrieved, but it contains **no record matching either required interval**.
- **Q3 revenue (2024-01-01 to 2024-03-31): Unavailable** — no matching record in the returned evidence.
- **Nine-month revenue (2023-07-01 to 2024-03-31): Unavailable** — no matching record in the returned evidence.
- **H1 revenue (Nine-month minus Q3): Unavailable** — both inputs are missing, so the calculation cannot be performed.
- No values were reconstructed from unrelated periods, and no model memory or external sources were used.

## Scope and Information Sources
- **Source used:** SEC company-facts API, identifier `789019`, concept `RevenueFromContractWithCustomerExcludingAssessedTax`, `before=2025-03-31`, `limit=100` [S1].
- **Returned records:** 12 facts (the runtime returned 12 records; `projection_truncated=false`) [S1].
- **Matching rules applied:** exact start AND end dates, USD units, filing date on or before 2025-03-31; latest eligible filing per interval; repeated filings not additive [S1].
- **Excluded by design:** web search, other APIs, model memory, and any value not present in the returned evidence.

## Background and Context
- The concept measures revenue from satisfaction of a performance obligation, excluding tax collected from the customer [S1].
- The returned set spans fiscal periods from FY2024 (10-K, filed 2024-07-30) through FY2025 Q2 (10-Q, filed 2025-01-29), plus an 8-K (filed 2024-12-03) [S1].
- The requested intervals correspond to Microsoft's fiscal Q3 2024 (Jan–Mar 2024) and the first nine months of FY2024 (Jul 2023–Mar 2024). Neither interval appears in the returned records.

## Key Findings
- **No record matches the required quarter interval (2024-01-01 to 2024-03-31).** The closest quarter records in the evidence are 2024-07-01→2024-09-30 and 2023-07-01→2023-09-30, which are different periods and were not used [S1].
- **No record matches the required nine-month interval (2023-07-01 to 2024-03-31).** The evidence contains a 2023-07-01→2023-12-31 record and a 2023-07-01→2024-06-30 record, but neither has the required end date of 2024-03-31 [S1].
- Because both required facts are absent, the dependent H1 calculation is also unavailable.

## Detailed Analysis
### Required Facts
| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | Unavailable | 2024-01-01 | 2024-03-31 | [S1] |
| Nine-month revenue | Unavailable | 2023-07-01 | 2024-03-31 | [S1] |

### Derived Metric
| Metric | Result | Basis |
|---|---|---|
| H1 revenue | Unavailable | Nine-month revenue minus Q3 revenue (both inputs unavailable) |

- The calculation was submitted to the metrics tool with `report_label` values matching the three labels above; the tool returned `unavailable` for all three because the required inputs are missing [S1].
- No numeric conversion was performed because no eligible source values exist for the required intervals.

## Risks and Limitations
- **Evidence gap:** The returned company-facts set does not include the two required intervals, so the requested figures cannot be reported from this evidence.
- **No substitution:** Per the task constraints, values were not reconstructed from unrelated periods (e.g., the 2023-07-01→2023-12-31 or 2023-07-01→2024-06-30 records) nor from any other source.
- **Scope of source:** Only the single SEC company-facts response was used; other filings or web sources were not consulted.
- This report is a factual evidence summary and is **not an investment recommendation**.

## Conclusion
- The required Q3 (2024-01-01 to 2024-03-31) and nine-month (2023-07-01 to 2024-03-31) revenue figures are **Unavailable** in the provided evidence, and the derived H1 revenue is therefore also **Unavailable**.
- All three requested values are reported as Unavailable rather than reconstructed, consistent with the task's evidence constraints.

## Sources
- [S1] SEC company-facts, CIK 0000789019 (Microsoft Corporation), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, retrieved with `before=2025-03-31`, `limit=100` (12 records returned). Source: https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json
