# Apple Inc. — FY2024 Q3 and First Nine Months Revenue Report

## Executive Summary

- Q3 FY2024 revenue (2024-03-31 to 2024-06-29): **85,777 USD millions** [S1].
- Nine-month FY2024 revenue (2023-10-01 to 2024-06-29): **296,105 USD millions** [S1].
- H1 revenue (calculated as nine-month minus Q3): **210,328 USD millions**.
- Both required intervals were present in the SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources

- **Issuer:** Apple Inc. (CIK 0000320193) [S1].
- **Concept:** `RevenueFromContractWithCustomerExcludingAssessedTax` (revenue from contract with customer, excluding assessed tax) [S1].
- **Evidence:** Single SEC company-facts tool response, filtered to filings on or before 2025-03-31 [S1]. No web search, other APIs, or model memory were used.
- **Selection rule:** Exact start AND end date match, USD units, latest eligible filing per interval; repeated filings are not additive.
- **Intervals requested:**
  - Quarter: 2024-03-31 to 2024-06-29
  - Nine months: 2023-10-01 to 2024-06-29

## Background and Context

- Apple's fiscal year 2024 began 2023-10-01; the fiscal Q3 ended 2024-06-29 [S1].
- The eligible records for both intervals come from the 10-Q filed 2024-08-02 (accession 0000320193-24-000081), the latest filing on or before 2025-03-31 covering these intervals [S1].
- `fy`/`fp` fields are filing context only; `frame` is not the issuer fiscal calendar [S1].

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 85,777 | 2024-03-31 | 2024-06-29 | [S1] |
| Nine-month revenue | 296,105 | 2023-10-01 | 2024-06-29 | [S1] |

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 210,328 | Nine-month revenue (296,105) minus Q3 revenue (85,777), whole USD millions |

- Q3 and nine-month figures are reported facts from the 10-Q filed 2024-08-02 [S1].
- H1 revenue is a derived calculation (nine-month cumulative minus the Q3 quarter), not a separately reported figure.

## Detailed Analysis

- **Q3 revenue (reported):** 85,777 USD millions for the quarter 2024-03-31 to 2024-06-29, from the 10-Q filed 2024-08-02 [S1].
- **Nine-month revenue (reported):** 296,105 USD millions for the cumulative period 2023-10-01 to 2024-06-29, from the same 10-Q [S1]. The cumulative record shares the end date 2024-06-29 with the quarter record but is distinguished by its start date (2023-10-01 vs. 2024-03-31).
- **H1 revenue (calculated):** 296,105 − 85,777 = 210,328 USD millions, computed via `calculate_report_metrics` (difference, whole USD millions). This equals the first two fiscal quarters (Q1 + Q2) of FY2024.
- Original USD values (85,777,000,000 and 296,105,000,000) were converted to whole USD millions without rounding adjustment.

## Risks and Limitations

- Evidence is limited to the single SEC company-facts response [S1]; no independent verification of the underlying filing content was performed.
- The tool response was flagged as projection-truncated; only records returned were used, and both required intervals were present.
- H1 revenue is a derived figure (nine-month minus Q3) and is not a separately reported line item.
- No investment recommendation is provided.

## Conclusion

- Apple's FY2024 Q3 revenue was 85,777 USD millions and first-nine-months revenue was 296,105 USD millions, both reported in the 10-Q filed 2024-08-02 [S1].
- The calculated H1 revenue is 210,328 USD millions.
- All required intervals were available in the evidence; no values were marked Unavailable.

## Sources

- [S1] SEC company-facts API response, Apple Inc. (CIK 0000320193), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filings on or before 2025-03-31. Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json
