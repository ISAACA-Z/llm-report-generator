# Microsoft FY2024 Q3 and First Nine Months — Revenue Report

## Executive Summary

- Q3 FY2024 revenue (2024-01-01 to 2024-03-31): **61,858 USD millions** [S1].
- First nine months FY2024 revenue (2023-07-01 to 2024-03-31): **180,395 USD millions** [S1].
- H1 revenue (calculated as nine-month minus Q3): **118,537 USD millions**.
- Both required intervals were present in the returned SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources

- **Scope:** Microsoft Corporation (CIK 0000789019), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, USD units, filings on or before 2025-03-31.
- **Source:** Single SEC company-facts tool response [S1] (source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json). No web search, other APIs, or model memory were used.
- **Selection rule:** Latest eligible filing for each requested interval; exact start AND end date match; repeated filings are not additive.
- **Eligible filing used:** 10-Q, accession 0000950170-24-048288, filed 2024-04-25 (fy=2024, fp=Q3 — filing context only) [S1].

## Background and Context

- The concept measures revenue from satisfaction of performance obligations by transferring promised goods or services to customers, excluding tax collected from customers [S1].
- Microsoft's fiscal year ends June 30; the requested intervals are calendar-based (Q3 = Jan–Mar 2024; nine months = Jul 2023–Mar 2024) and are not the issuer's fiscal quarter labels.
- The returned dataset was truncated at the runtime record cap (`projection_truncated: true`), but both required intervals were present in the returned records [S1].

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 61,858 | 2024-01-01 | 2024-03-31 | [S1] |
| Nine-month revenue | 180,395 | 2023-07-01 | 2024-03-31 | [S1] |

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 118,537 | Nine-month revenue (180,395) minus Q3 revenue (61,858), USD millions |

- Q3 revenue and nine-month revenue are reported facts from the 10-Q filed 2024-04-25 [S1].
- H1 revenue is a derived calculation, not a separately reported figure.

## Detailed Analysis

- **Q3 revenue (61,858 USD millions):** single-quarter value for 2024-01-01 to 2024-03-31, reported in the 10-Q (accession 0000950170-24-048288, filed 2024-04-25) [S1].
- **Nine-month revenue (180,395 USD millions):** cumulative value for 2023-07-01 to 2024-03-31 from the same filing [S1]. The quarter and cumulative figures share the end date 2024-03-31 but are distinct periods and were not combined.
- **H1 revenue (118,537 USD millions):** calculated via `calculate_report_metrics` as 180,395 − 61,858, representing the first half of the fiscal year (2023-07-01 to 2023-12-31). This matches the nine-months-2023 cumulative value (118,537 USD millions, 2023-07-01 to 2023-12-31) also present in the returned evidence [S1], providing a consistency check.

## Risks and Limitations

- The tool response was truncated at the runtime record cap; only returned records were used, and both required intervals were present [S1].
- `fy`/`fp` fields are filing context only and do not define the issuer's fiscal calendar; period matching relied on exact start/end dates and USD units.
- H1 revenue is a derived figure (nine-month minus Q3), not a directly reported fact; it is subject to the same source limitations as its inputs.
- No investment recommendation is provided.

## Conclusion

- Both required intervals were found in the returned SEC company-facts evidence: Q3 revenue of 61,858 USD millions and nine-month revenue of 180,395 USD millions [S1].
- The derived H1 revenue is 118,537 USD millions, consistent with the separately reported nine-months-2023 cumulative value in the same dataset [S1].
- No evidence gaps affected the requested facts or calculation.

## Sources

- [S1] SEC company-facts response, Microsoft Corporation (CIK 0000789019), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31. Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json. Key records: 10-Q accession 0000950170-24-048288 (filed 2024-04-25) for the 2024-01-01→2024-03-31 and 2023-07-01→2024-03-31 intervals.
