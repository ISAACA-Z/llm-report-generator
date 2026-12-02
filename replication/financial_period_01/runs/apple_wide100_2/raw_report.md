# Apple Inc. — FY2024 Q3 and First Nine Months Revenue Report

## Executive Summary

- Q3 revenue (2024-03-31 to 2024-06-29): **85,777** USD millions [S1].
- Nine-month revenue (2023-10-01 to 2024-06-29): **296,105** USD millions [S1].
- H1 revenue (calculated as nine-month minus Q3): **210,328** USD millions.
- Both required intervals were present in the returned SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources

- **Scope:** Apple Inc. (CIK 0000320193) revenue from contract with customer, excluding assessed tax, for FY2024 Q3 and the first nine months of FY2024.
- **Source:** SEC company-facts tool response for concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31 [S1]. No web search, other APIs, or model memory were used.
- **Selection rule:** Exact start AND end date match, USD units, latest eligible filing per interval; repeated filings are not additive.
- **Eligible filing:** 10-Q filed 2024-08-02 (accn 0000320193-24-000081) supplied both required intervals [S1].

## Background and Context

- Apple's fiscal year 2024 began 2023-10-01; the Q3 interval (2024-03-31 to 2024-06-29) is the third quarter of that fiscal year [S1].
- The nine-month interval (2023-10-01 to 2024-06-29) is a cumulative period ending on the same date as Q3; the two figures must not be confused or added [S1].
- The `fy`/`fp` fields in the tool response are filing context, not the issuer's fiscal calendar; `frame` is not the issuer fiscal calendar.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 85,777 | 2024-03-31 | 2024-06-29 | [S1] |
| Nine-month revenue | 296,105 | 2023-10-01 | 2024-06-29 | [S1] |

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 210,328 | Nine-month revenue (296,105) minus Q3 revenue (85,777), whole USD millions |

- Q3 revenue and nine-month revenue are reported facts from the 10-Q filed 2024-08-02 [S1].
- H1 revenue is a calculation derived from the two reported figures, not a separately reported value.

## Detailed Analysis

- **Q3 revenue:** 85,777 USD millions for 2024-03-31 to 2024-06-29, reported in the FY2024 Q3 10-Q (filed 2024-08-02) [S1].
- **Nine-month revenue:** 296,105 USD millions for 2023-10-01 to 2024-06-29, reported in the same filing [S1].
- **H1 revenue (calculated):** 296,105 − 85,777 = 210,328 USD millions, representing the first two fiscal quarters (2023-10-01 to 2024-03-30). This is a derived figure; the tool response does not report it as a standalone fact.
- Consistency check: the Q2 10-Q (filed 2024-05-03) reported 210,328 USD millions for 2023-10-01 to 2024-03-30 [S1], matching the calculated H1 figure.

## Risks and Limitations

- The tool response was truncated (`projection_truncated: true`); only records returned were used, and both required intervals were present.
- Values are converted from original USD to whole USD millions; no rounding adjustment was needed (values were already whole millions).
- H1 revenue is a derived calculation, not a directly reported fact; it depends on the accuracy of the two source figures.
- No investment recommendation is provided.

## Conclusion

- Apple's FY2024 Q3 revenue was 85,777 USD millions and first-nine-months revenue was 296,105 USD millions, both reported in the 10-Q filed 2024-08-02 [S1].
- The calculated H1 revenue of 210,328 USD millions is consistent with the Q2 10-Q's reported cumulative figure [S1].
- All required intervals were available in the evidence; no values were marked Unavailable.

## Sources

- [S1] SEC company-facts tool response, Apple Inc. (CIK 0000320193), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31. Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json
