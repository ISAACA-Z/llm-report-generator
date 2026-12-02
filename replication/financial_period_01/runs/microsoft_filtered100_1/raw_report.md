# Microsoft Corporation — Revenue Report: FY2024 Q3 and First Nine Months

## Executive Summary

- Q3 revenue (2024-01-01 to 2024-03-31): **$61,858 million** [S1].
- Nine-month revenue (2023-07-01 to 2024-03-31): **$180,395 million** [S1].
- H1 revenue (calculated as nine-month minus Q3): **$118,537 million**.
- Both required intervals were present in the SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources

- **Scope:** Microsoft Corporation (CIK 0000789019), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, USD units, filings on or before 2025-03-31.
- **Source:** SEC company-facts tool response (single record set, 10-Q filed 2024-04-25, accession 0000950170-24-048288) [S1]. No web search, other APIs, or model memory were used.
- **Matching basis:** Exact start AND end dates, USD units, filing date ≤ 2025-03-31. `fy`/`fp` treated as filing context only; `frame` not used.

## Background and Context

- The concept measures revenue from satisfaction of performance obligations by transferring promised goods or services to customers, excluding tax collected from the customer [S1].
- The 10-Q filed 2024-04-25 (filing context: fy 2024, fp Q3) is the latest eligible filing for both requested intervals; repeated filings are not additive [S1].
- Quarter and cumulative figures share the end date 2024-03-31 but differ by start date and must not be conflated.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 61,858 | 2024-01-01 | 2024-03-31 | [S1] |
| Nine-month revenue | 180,395 | 2023-07-01 | 2024-03-31 | [S1] |

- Q3 revenue of $61,858 million is a reported fact from the 10-Q [S1].
- Nine-month revenue of $180,395 million is a reported fact from the same 10-Q [S1].

## Detailed Analysis

- Original USD values: Q3 = $61,858,000,000; nine-month = $180,395,000,000 [S1]. Converted to whole USD millions as shown above.
- H1 revenue is a derived calculation, not a separately reported figure.

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 118,537 | Nine-month revenue (180,395) minus Q3 revenue (61,858), whole USD millions |

- Calculation performed via `calculate_report_metrics` (difference, Decimal arithmetic): 180,395 − 61,858 = 118,537.

## Risks and Limitations

- Evidence is limited to the single SEC company-facts response [S1]; no independent verification of the underlying filing content was performed.
- H1 revenue is a derived value (nine-month minus Q3) and is not a directly reported period figure.
- The tool response returned only two records; any other eligible filings or periods were not available in this evidence set.
- No investment recommendation is provided.

## Conclusion

- Both required intervals were available in the evidence: Q3 revenue of $61,858 million and nine-month revenue of $180,395 million [S1].
- The derived H1 revenue is $118,537 million (nine-month minus Q3).
- No required interval was missing; no values were marked Unavailable.

## Sources

- [S1] SEC company-facts tool response — Microsoft Corporation (CIK 0000789019), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, as of 2025-03-31; 10-Q filed 2024-04-25, accession 0000950170-24-048288. Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json
