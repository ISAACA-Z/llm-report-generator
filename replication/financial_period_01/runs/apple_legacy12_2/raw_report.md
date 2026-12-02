# Apple Inc. — Revenue Report: FY2024 Q3 and First Nine Months

## Executive Summary

- Apple reported FY2024 Q3 revenue (quarter ended 2024-06-29) of **$85,777 million** [S1].
- Apple reported FY2024 first-nine-months revenue (2023-10-01 to 2024-06-29) of **$296,105 million** [S1].
- Calculated H1 revenue (nine months minus Q3) is **$210,328 million** (calculation, not a separately reported figure).
- Both figures come from Apple's 10-Q filed 2024-08-02 (the latest eligible filing for both intervals) [S1].

## Scope and Information Sources

- **Scope:** Revenue from contract with customer, excluding assessed tax (XBRL concept `RevenueFromContractWithCustomerExcludingAssessedTax`), for Apple Inc. (CIK 0000320193).
- **Intervals:** Q3 = 2024-03-31 to 2024-06-29; nine months = 2023-10-01 to 2024-06-29.
- **Source:** SEC company-facts API response only (single source [S1]); no web search, other APIs, or model memory used.
- **Selection rule:** Exact start AND end match, USD units, filing date on or before 2025-03-31; latest eligible filing per interval; repeated filings not additive.

## Background and Context

- Apple's fiscal year 2024 began 2023-10-01; the Q3 quarter ended 2024-06-29 [S1].
- The requested figures were reported in the 10-Q filed 2024-08-02 (accession 0000320193-24-000081), the latest filing on or before the 2025-03-31 cutoff that covers both intervals [S1].
- The same filing also reports prior-year comparatives (e.g., nine months ended 2023-07-01: $293,787 million), which are outside the requested scope [S1].

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 85,777 | 2024-03-31 | 2024-06-29 | [S1] |
| Nine-month revenue | 296,105 | 2023-10-01 | 2024-06-29 | [S1] |

- Q3 revenue of $85,777 million is the quarterly (non-cumulative) figure for the quarter ending 2024-06-29 [S1].
- Nine-month revenue of $296,105 million is the cumulative figure for the period beginning 2023-10-01 and ending 2024-06-29 [S1].
- The two figures share the end date 2024-06-29 but are distinct: one is a single quarter, the other a nine-month cumulative total [S1].

## Detailed Analysis

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 210,328 | Nine-month revenue (296,105) minus Q3 revenue (85,777), USD millions |

- **H1 revenue (calculation):** 296,105 − 85,777 = **210,328** USD millions. This is a derived figure computed from the two reported values above, not a separately reported line item.
- **Consistency check (reported fact):** The same 10-Q separately reports the six-month cumulative revenue for 2023-10-01 to 2024-03-30 as $210,328 million [S1], which matches the calculated H1 revenue exactly.
- All values were converted from the original USD amounts to whole USD millions (e.g., $85,777,000,000 → 85,777).

## Risks and Limitations

- **Single source:** All figures derive from one SEC company-facts API response [S1]; no independent corroboration was performed.
- **API record cap:** The tool returned 12 records despite a requested limit of 100; the required intervals were present, so no impact on this report.
- **Derived metric:** H1 revenue is a calculation (nine months minus Q3); it is not a separately reported figure, though it matches the reported six-month cumulative value in the same filing [S1].
- **Scope limits:** Prior-year comparatives and other periods in the response (e.g., FY2024 full-year $391,035 million) are outside the requested scope and were not used [S1].
- No investment recommendation is made.

## Conclusion

- Apple's FY2024 Q3 revenue was **$85,777 million** and first-nine-months revenue was **$296,105 million**, both from the 10-Q filed 2024-08-02 [S1].
- The calculated H1 revenue of **$210,328 million** (nine months minus Q3) is consistent with the six-month cumulative figure reported in the same filing [S1].
- No required interval was missing from the returned evidence; no values were reconstructed from unrelated periods.

## Sources

- [S1] SEC company-facts API response, Apple Inc. (CIK 0000320193), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31. Underlying filing: 10-Q filed 2024-08-02 (accession 0000320193-24-000081). Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json
