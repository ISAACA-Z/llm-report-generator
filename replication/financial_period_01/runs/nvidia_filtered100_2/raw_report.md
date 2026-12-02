# NVIDIA FY2025 Q3 and First Nine Months — Revenue Report

## Executive Summary

- Q3 FY2025 revenue (2024-07-29 to 2024-10-27): **USD 35,082 million** [S1].
- First nine months of FY2025 (2024-01-29 to 2024-10-27): **USD 91,166 million** [S1].
- H1 revenue (nine-month minus Q3): **USD 56,084 million** (calculated).
- Both required intervals were present in the SEC company-facts response; no values were unavailable.

## Scope and Information Sources

- **Scope:** NVIDIA Corp (CIK 0001045810), concept `Revenues`, USD units, filing date on or before 2025-03-31.
- **Required intervals:** Q3 = 2024-07-29 to 2024-10-27; nine-month = 2024-01-29 to 2024-10-27.
- **Source:** SEC company-facts API response (single 10-Q filing, accn 0001045810-24-000316, filed 2024-11-20) [S1]. No web search, other APIs, or model memory were used.
- **Method:** Exact start AND end date matching; latest eligible filing per interval; repeated filings not additive.

## Background and Context

- The evidence is a single 10-Q filing (form 10-Q, fp Q3, fy 2025, filed 2024-11-20) containing both the quarter and cumulative revenue facts [S1].
- `fy`/`fp` are filing context only; the issuer fiscal calendar is defined by the period start/end dates, not by those fields.
- The quarter and cumulative figures share the end date 2024-10-27 but differ in start date; they are distinct measures, not additive.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 35,082 | 2024-07-29 | 2024-10-27 | [S1] |
| Nine-month revenue | 91,166 | 2024-01-29 | 2024-10-27 | [S1] |

- Q3 revenue of USD 35,082 million is a reported fact from the 10-Q [S1].
- Nine-month revenue of USD 91,166 million is a reported cumulative fact from the same 10-Q [S1].
- Original USD values (35,082,000,000 and 91,166,000,000) were converted to whole USD millions.

## Detailed Analysis

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 56,084 | Nine-month revenue minus Q3 revenue (91,166 − 35,082), whole USD millions |

- **H1 revenue (USD 56,084 million)** is a calculation, not a directly reported figure: it equals the first nine months of FY2025 revenue minus the third quarter, i.e., the first two quarters (2024-01-29 to 2024-07-28).
- The calculation was performed with exact Decimal arithmetic via the metrics tool; inputs and result are in whole USD millions.
- No other derived metrics were requested; no additional comparisons are made.

## Risks and Limitations

- Evidence is limited to one SEC company-facts response; no independent verification of the underlying filing content was performed.
- The `Revenues` concept is a broad XBRL tag; the values are taken as reported without segment or product breakdown.
- H1 revenue is derived by subtraction and inherits any error in the two input facts.
- No values were missing; no reconstruction from unrelated periods was needed.
- This report is not an investment recommendation.

## Conclusion

- NVIDIA's reported Q3 FY2025 revenue was USD 35,082 million and first-nine-months FY2025 revenue was USD 91,166 million [S1].
- The derived H1 revenue is USD 56,084 million (calculated as nine-month minus Q3).
- All requested intervals were available in the returned evidence; no gaps were disclosed.

## Sources

- [S1] SEC company-facts API, NVIDIA Corp (CIK 0001045810), concept `Revenues`, as of 2025-03-31 — 10-Q filing accn 0001045810-24-000316, filed 2024-11-20. https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json
