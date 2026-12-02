# NVIDIA Revenue Report — FY2025 Q3 and First Nine Months

## Executive Summary
- Q3 revenue (2024-07-29 to 2024-10-27): **35,082** USD millions, per the FY2025 Q3 10-Q filed 2024-11-20 [S1].
- Nine-month revenue (2024-01-29 to 2024-10-27): **91,166** USD millions, same filing [S1].
- H1 revenue (calculated as nine-month minus Q3): **56,084** USD millions.
- Both required intervals were present in the returned evidence; no values were unavailable.

## Scope and Information Sources
- Source: SEC company-facts API response for CIK 1045810 (NVIDIA CORP), concept `Revenues`, filed on or before 2025-03-31 [S1].
- Concept definition (as returned): revenue recognized from goods sold, services rendered, and other earning activities [S1].
- Matching criteria: exact start and end dates, USD units, filing date on or before 2025-03-31; latest eligible filing used per interval; repeated filings not additive.
- No web search, other APIs, or model memory were used.

## Background and Context
- NVIDIA's fiscal year 2025 began 2024-01-29; the Q3 period ended 2024-10-27 [S1].
- The Q3 10-Q (accn 0001045810-24-000316, filed 2024-11-20) reports both the quarter and the cumulative nine-month figure [S1].
- `fy`/`fp` fields are filing context only and do not define the issuer's fiscal calendar.

## Key Findings
| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 35,082 | 2024-07-29 | 2024-10-27 | [S1] |
| Nine-month revenue | 91,166 | 2024-01-29 | 2024-10-27 | [S1] |

- Q3 revenue is a single-quarter figure; nine-month revenue is cumulative and shares the same end date — they are not additive [S1].
- Original values (35,082,000,000 and 91,166,000,000 USD) converted to whole USD millions.

## Detailed Analysis
| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 56,084 | Nine-month revenue (91,166) minus Q3 revenue (35,082), whole USD millions |

- H1 revenue is a calculation, not a directly reported fact; it equals the first-half cumulative (2024-01-29 to 2024-07-28), which the same filing also reports as 56,084,000,000 USD [S1].
- Arithmetic verified via calculate_report_metrics (Decimal, ROUND_HALF_UP).

## Risks and Limitations
- Evidence is limited to the single company-facts API response [S1]; no independent verification of the underlying filings was performed.
- The API response was truncated at the projection level; only records returned were considered.
- Values are as reported in XBRL; no restatements after 2025-03-31 were assessed.
- No investment recommendation is provided.

## Conclusion
- Both required intervals were found in the returned evidence: Q3 revenue of 35,082 USD millions and nine-month revenue of 91,166 USD millions [S1].
- The derived H1 revenue of 56,084 USD millions is consistent with the first-half cumulative figure in the same filing [S1].
- No required fact was unavailable; no reconstruction from unrelated periods was needed.

## Sources
- [S1] SEC company-facts API, CIK 0001045810 (NVIDIA CORP), concept `Revenues`, filed on or before 2025-03-31. https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json
