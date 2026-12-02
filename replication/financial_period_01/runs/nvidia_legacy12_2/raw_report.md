# NVIDIA Revenue Report — FY2025 Q3 and First Nine Months

## Executive Summary
- Q3 FY2025 revenue (2024-07-29 to 2024-10-27): **35,082 USD millions** [S1].
- Nine-month FY2025 revenue (2024-01-29 to 2024-10-27): **91,166 USD millions** [S1].
- H1 revenue (calculated as nine-month minus Q3): **56,084 USD millions**.
- Both required intervals were present in the SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources
- **Scope:** NVIDIA Corp (CIK 0001045810), concept `Revenues`, FY2025 Q3 and first nine months.
- **Source:** SEC company-facts tool response only (identifier `1045810`, concept `Revenues`, before `2025-03-31`, limit 100) [S1]. No web search, other APIs, or model memory were used.
- **Selection rule:** Exact start AND end match, USD units, filing date on or before 2025-03-31; latest eligible filing per interval; repeated filings not additive.
- **Eligible filing:** 10-Q, filed 2024-11-20 (accn 0001045810-24-000316) [S1].

## Background and Context
- NVIDIA's fiscal year 2025 began 2024-01-29; the Q3 period ended 2024-10-27 [S1].
- `fy`/`fp` fields are filing context (fy=2025, fp=Q3) and do not define the issuer's fiscal calendar; the matched start/end dates define the periods used here.
- The 10-Q contains both the quarter (2024-07-29 to 2024-10-27) and the cumulative nine-month (2024-01-29 to 2024-10-27) figures; these share an end date but are distinct measures and were not combined.

## Key Findings
| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 35,082 | 2024-07-29 | 2024-10-27 | [S1] |
| Nine-month revenue | 91,166 | 2024-01-29 | 2024-10-27 | [S1] |

- Q3 revenue of 35,082 USD millions is a reported fact from the 10-Q [S1].
- Nine-month revenue of 91,166 USD millions is a reported fact from the same 10-Q [S1].
- Original USD values (35,082,000,000 and 91,166,000,000) were converted to whole USD millions.

## Detailed Analysis
| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 56,084 | Nine-month revenue (91,166) minus Q3 revenue (35,082), whole USD millions |

- **H1 revenue: 56,084** — a calculation (difference), not a directly reported figure; computed via `calculate_report_metrics` with Decimal arithmetic.
- The H1 figure is consistent with the separately reported Q2 cumulative value (2024-01-29 to 2024-07-28: 56,084 USD millions) in the same evidence set [S1], which serves as a cross-check only; the reported H1 value used here is the calculated difference.
- No other derived metrics were requested; no growth rates or extrema were computed.

## Risks and Limitations
- Evidence is limited to the single SEC company-facts response [S1]; no independent verification of the underlying filing text was performed.
- The tool returned 12 records (runtime cap below the requested limit of 100); both required intervals were nonetheless present.
- `Revenues` is the XBRL concept as defined by the SEC; it may include components beyond product revenue per the concept description.
- H1 revenue is a derived value (nine-month minus Q3) and is not a separately reported line item in the evidence.
- No investment recommendation is provided.

## Conclusion
- Q3 FY2025 revenue: **35,082 USD millions** (reported) [S1].
- Nine-month FY2025 revenue: **91,166 USD millions** (reported) [S1].
- H1 revenue: **56,084 USD millions** (calculated as nine-month minus Q3).
- All required intervals were found in the evidence; no values were marked Unavailable.

## Sources
- [S1] SEC company-facts API response, NVIDIA Corp (CIK 0001045810), concept `Revenues`, filed on or before 2025-03-31; underlying filing: 10-Q filed 2024-11-20 (accn 0001045810-24-000316). https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json
