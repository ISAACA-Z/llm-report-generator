# Walmart Inc. — FY2025 Q3 and First Nine Months Revenue Report

## Executive Summary

- Q3 FY2025 revenue (2024-08-01 to 2024-10-31): **USD 169,588 million** [S1].
- First nine months FY2025 revenue (2024-02-01 to 2024-10-31): **USD 500,431 million** [S1].
- H1 revenue (calculated as nine-month minus Q3): **USD 330,843 million** (calculation; see Detailed Analysis).
- Both required intervals were present in the returned SEC company-facts evidence; no values were reconstructed.

## Scope and Information Sources

- **Scope:** Walmart Inc. (CIK 0000104169), XBRL concept `Revenues`, fiscal year 2025 (fiscal year ending 2025-01-31).
- **Required intervals:** quarter 2024-08-01 to 2024-10-31; nine months 2024-02-01 to 2024-10-31.
- **Source:** SEC company-facts API response for `Revenues` (identifier 104169, filed on or before 2025-03-31) [S1]. No web search, other APIs, or model memory were used.
- **Selection rule:** exact start AND end date match, USD units, filing date on or before 2025-03-31; latest eligible filing used per interval; repeated filings not additive.

## Background and Context

- The eligible records for both required intervals come from the 10-Q filed 2024-12-06 (accession 0000104169-24-000178), the latest filing covering these periods within the evidence [S1].
- `fy`/`fp` fields are filing context (fy=2025, fp=Q3); the issuer's fiscal calendar is defined by the period start/end dates, not by `frame` [S1].
- The quarter record (start 2024-08-01) and the cumulative nine-month record (start 2024-02-01) share the end date 2024-10-31 but are distinct periods and must not be conflated [S1].

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 169,588 | 2024-08-01 | 2024-10-31 | [S1] |
| Nine-month revenue | 500,431 | 2024-02-01 | 2024-10-31 | [S1] |

- Q3 revenue of USD 169,588 million is a reported fact from the 10-Q filed 2024-12-06 [S1].
- Nine-month revenue of USD 500,431 million is a reported fact from the same filing [S1].
- The calculated H1 figure is derived, not directly reported in the returned evidence.

## Detailed Analysis

- **Q3 revenue (reported):** USD 169,588 million for 2024-08-01 to 2024-10-31, from the 10-Q filed 2024-12-06 [S1].
- **Nine-month revenue (reported):** USD 500,431 million for 2024-02-01 to 2024-10-31, from the same 10-Q [S1].
- **H1 revenue (calculated):** nine-month revenue minus Q3 revenue = 500,431 − 169,588 = **330,843** USD millions, computed via the metrics tool. This is consistent with the separately reported Q2 cumulative figure (2024-02-01 to 2024-07-31) of USD 330,843 million in the evidence, but the reported value was not used as the calculation input [S1].

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 330,843 | Nine-month revenue (500,431) minus Q3 revenue (169,588), USD millions |

## Risks and Limitations

- The API response was truncated (`projection_truncated: true`); only records returned were used, and no missing record was assumed.
- The H1 figure is a derived calculation, not a directly reported line item in the returned evidence.
- Values are converted from whole USD to whole USD millions; no rounding adjustment beyond unit conversion was applied.
- No investment recommendation is provided.

## Conclusion

- Both required intervals were found in the returned SEC company-facts evidence and are reported above with exact period dates and citations.
- Q3 FY2025 revenue: USD 169,588 million; first nine months FY2025 revenue: USD 500,431 million [S1].
- H1 revenue calculated as nine-month minus Q3: USD 330,843 million.

## Sources

- [S1] SEC company-facts API, Walmart Inc. (CIK 0000104169), concept `Revenues`, filed on or before 2025-03-31 — https://data.sec.gov/api/xbrl/companyfacts/CIK0000104169.json (records: 10-Q filed 2024-12-06, accession 0000104169-24-000178).
