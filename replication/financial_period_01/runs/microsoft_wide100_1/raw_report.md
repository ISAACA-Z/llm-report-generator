# Microsoft Revenue Report — FY2024 Q3 and First Nine Months

## Executive Summary

- Q3 revenue (2024-01-01 to 2024-03-31): **61,858** USD millions [S1].
- Nine-month revenue (2023-07-01 to 2024-03-31): **180,395** USD millions [S1].
- H1 revenue (calculated as nine-month minus Q3): **118,537** USD millions.
- Both required intervals were found in the returned SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources

- **Source:** SEC company-facts API response for CIK 0000789019 (Microsoft Corporation), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31 [S1].
- **Concept definition:** Revenue from satisfaction of a performance obligation by transferring promised goods or services to a customer, excluding tax collected from the customer [S1].
- **Selection rule:** Exact start AND end date match, USD units, latest eligible filing per interval; repeated filings are not additive.
- **Filing used:** 10-Q filed 2024-04-25 (accession 0000950170-24-048288) for both intervals [S1].
- No web search, other APIs, or model memory were used.

## Background and Context

- Microsoft's fiscal year 2024 runs from 2023-07-01 to 2024-06-30; the requested Q3 (2024-01-01 to 2024-03-31) is the third quarter of FY2024, and the nine-month interval covers the first three quarters [S1].
- The `fy`/`fp` fields in the API response are filing context, not the issuer's fiscal calendar; `frame` is not the issuer fiscal calendar.
- The nine-month figure is a cumulative value sharing the end date 2024-03-31 with the quarter; it is not additive with the quarter.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 61,858 | 2024-01-01 | 2024-03-31 | [S1] |
| Nine-month revenue | 180,395 | 2023-07-01 | 2024-03-31 | [S1] |

- Q3 revenue of 61,858 USD millions was reported in the 10-Q filed 2024-04-25 [S1].
- Nine-month revenue of 180,395 USD millions was reported in the same 10-Q [S1].
- Original USD values (61,858,000,000 and 180,395,000,000) were converted to whole USD millions.

## Detailed Analysis

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 118,537 | Nine-month revenue (180,395) minus Q3 revenue (61,858), whole USD millions |

- **H1 revenue (118,537 USD millions)** is a calculated value, not a directly reported fact. It equals the first-half cumulative (2023-07-01 to 2023-12-31) implied by subtracting the Q3 quarter from the nine-month cumulative.
- Cross-check: the API also returns a directly reported 118,537 USD millions for the interval 2023-07-01 to 2023-12-31 (10-Q filed 2024-01-30), consistent with the calculated H1 figure [S1].
- The calculation was performed with exact Decimal arithmetic via the metrics tool; no rounding adjustment was needed.

## Risks and Limitations

- The API response was truncated (`projection_truncated: true`); the returned set may not include every historical filing, though both required intervals were present.
- Values are as reported in the cited filing; the tool verifies arithmetic and source identity, not the semantic correctness of period extraction.
- The H1 figure is derived (nine-month minus Q3); it is not an independently reported line item in the Q3 filing.
- No investment recommendation is provided.

## Conclusion

- Both required intervals were present in the returned evidence: Q3 revenue of 61,858 USD millions and nine-month revenue of 180,395 USD millions, each from the 10-Q filed 2024-04-25 [S1].
- The calculated H1 revenue is 118,537 USD millions, consistent with the directly reported first-half value in the evidence [S1].
- No required interval was absent; no values were marked Unavailable.

## Sources

- [S1] SEC company-facts API, CIK 0000789019 (Microsoft Corporation), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31. Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json. Underlying filings: 10-Q filed 2024-04-25 (accession 0000950170-24-048288); 10-Q filed 2024-01-30 (accession 0000950170-24-008814).
