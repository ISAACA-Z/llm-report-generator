# NVIDIA FY2025 Q3 and Nine-Month Revenue Report

## Executive Summary
- Q3 FY2025 revenue (2024-07-29 to 2024-10-27): **35,082 USD millions** [S1].
- Nine-month FY2025 revenue (2024-01-29 to 2024-10-27): **91,166 USD millions** [S1].
- H1 revenue (calculated as nine-month minus Q3): **56,084 USD millions**.
- Both required intervals were found in the SEC company-facts response; no values were unavailable.

## Scope and Information Sources
- Scope: NVIDIA Corp (CIK 0001045810), concept `Revenues`, USD units, filings on or before 2025-03-31.
- Source: SEC company-facts tool response only [S1]. No web search, other APIs, or model memory were used.
- Matching rule: exact start AND end dates, USD units, filing date ≤ 2025-03-31; latest eligible filing per interval; repeated filings not additive.

## Background and Context
- The Q3 and nine-month figures come from the 10-Q filed 2024-11-20 (accession 0001045810-24-000316), the latest eligible filing for both intervals [S1].
- `fy`/`fp` fields are filing context only; `frame` is not the issuer fiscal calendar.
- Quarter and cumulative figures share the end date 2024-10-27 but are distinct periods and were not conflated.

## Key Findings
| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 35,082 | 2024-07-29 | 2024-10-27 | [S1] |
| Nine-month revenue | 91,166 | 2024-01-29 | 2024-10-27 | [S1] |

- Q3 revenue is a reported fact from the 10-Q [S1].
- Nine-month revenue is a reported cumulative fact from the same 10-Q [S1].

## Detailed Analysis
| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 56,084 | Nine-month revenue (91,166) minus Q3 revenue (35,082), whole USD millions |

- H1 revenue is a calculation, not a directly reported figure; it was computed via `calculate_report_metrics` (decimal arithmetic) from the two reported facts above.
- The result is consistent with the separately reported Q2 cumulative figure (2024-01-29 to 2024-07-28: 56,084 USD millions) in the same response [S1], though that figure was not used as an input.

## Risks and Limitations
- Evidence is limited to the single SEC company-facts response [S1]; no independent verification of the underlying filings was performed.
- The tool returned 12 records (a smaller cap than the requested limit of 100); both required intervals were present, so no values were marked Unavailable.
- Values were converted from original USD to whole USD millions; no rounding adjustment was needed.
- This report is not an investment recommendation.

## Conclusion
- NVIDIA's reported Q3 FY2025 revenue was 35,082 USD millions and nine-month FY2025 revenue was 91,166 USD millions [S1].
- The derived H1 revenue of 56,084 USD millions is a calculation from those two reported figures.
- All requested intervals were present in the evidence; no gaps affected the required results.

## Sources
- [S1] SEC company-facts response, NVIDIA CORP (CIK 0001045810), concept `Revenues`, filings on or before 2025-03-31. Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json
