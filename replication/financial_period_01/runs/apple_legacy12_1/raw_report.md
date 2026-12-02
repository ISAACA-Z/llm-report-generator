# Apple Inc. — Revenue Report: FY2024 Q3 and First Nine Months

## Executive Summary

- Q3 FY2024 revenue (2024-03-31 to 2024-06-29): **USD 85,777 million** [S1].
- Nine-month FY2024 revenue (2023-10-01 to 2024-06-29): **USD 296,105 million** [S1].
- H1 revenue (calculated as nine-month minus Q3): **USD 210,328 million**.
- Both required intervals were present in the SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources

- **Scope:** Apple Inc. (CIK 0000320193), revenue from contract with customer excluding assessed tax, for the FY2024 Q3 quarter and the first nine months of FY2024.
- **Source:** SEC company-facts API response for concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31 [S1]. No web search, other APIs, or model memory were used.
- **Selection rule:** Exact start and end dates, USD units, and the latest eligible filing for each interval. The quarter and cumulative figures share the end date 2024-06-29 but are distinct periods and are not additive.
- **Filing context:** Both figures come from the 10-Q filed 2024-08-02 (accession 0000320193-24-000081) [S1]. `fy`/`fp` fields are filing context only and do not define the issuer's fiscal calendar.

## Background and Context

- The concept measures revenue from satisfaction of a performance obligation by transferring a promised good or service to a customer, excluding tax collected from the customer [S1].
- Apple's FY2024 Q3 quarter ran 2024-03-31 to 2024-06-29; the first nine months of FY2024 ran 2023-10-01 to 2024-06-29 [S1].
- The same 10-Q also reported the prior-year nine-month figure (2022-09-25 to 2023-07-01: USD 293,787 million) and prior-year Q2 (2023-04-02 to 2023-07-01: USD 81,797 million), which are outside the requested intervals and are not used here [S1].

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 85,777 | 2024-03-31 | 2024-06-29 | [S1] |
| Nine-month revenue | 296,105 | 2023-10-01 | 2024-06-29 | [S1] |

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 210,328 | Nine-month revenue (296,105) minus Q3 revenue (85,777), whole USD millions |

- Q3 revenue and nine-month revenue are reported facts from the 10-Q filed 2024-08-02 [S1].
- H1 revenue is a calculation derived from those two reported figures, not a separately reported fact.

## Detailed Analysis

- **Q3 revenue (reported):** USD 85,777 million for 2024-03-31 to 2024-06-29, from the 10-Q filed 2024-08-02 [S1].
- **Nine-month revenue (reported):** USD 296,105 million for 2023-10-01 to 2024-06-29, from the same 10-Q [S1].
- **H1 revenue (calculated):** 296,105 − 85,777 = **210,328** USD millions, computed with exact decimal arithmetic. This equals the first-half (2023-10-01 to 2024-03-30) revenue implied by the reported figures.
- The returned evidence also contained a separately reported Q2 FY2024 cumulative figure (2023-10-01 to 2024-03-30: USD 210,328 million) [S1], which is consistent with the calculated H1 value; the calculation above is nonetheless based solely on the two requested intervals.

## Risks and Limitations

- Evidence is limited to the single SEC company-facts response [S1]; no independent verification of the underlying filing content was performed.
- The runtime returned 12 records (a smaller cap than the requested limit of 100); the two required intervals were nonetheless present.
- `fy`/`fp` fields are filing context only; period identification relies on exact start/end dates and USD units.
- H1 revenue is a derived calculation, not a directly reported fact; it is only as reliable as the two inputs.
- No investment recommendation is provided.

## Conclusion

- Both requested intervals were found in the eligible evidence: Q3 FY2024 revenue of USD 85,777 million and nine-month FY2024 revenue of USD 296,105 million [S1].
- The derived H1 revenue is USD 210,328 million (nine-month minus Q3).
- No required interval was missing; no values were marked Unavailable.

## Sources

- [S1] SEC company-facts API, Apple Inc. (CIK 0000320193), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31. https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json
