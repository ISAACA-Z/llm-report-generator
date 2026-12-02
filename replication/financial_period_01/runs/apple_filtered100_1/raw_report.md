# Apple Inc. — Revenue Report: FY2024 Q3 and First Nine Months

## Executive Summary

- Q3 FY2024 revenue (2024-03-31 to 2024-06-29): **$85,777 million** [S1].
- Nine-month FY2024 revenue (2023-10-01 to 2024-06-29): **$296,105 million** [S1].
- H1 revenue (nine-month minus Q3): **$210,328 million** (calculated).
- Both required intervals were present in the SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources

- **Scope:** Apple Inc. (CIK 0000320193), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, USD, filed on or before 2025-03-31.
- **Source:** SEC company-facts API response (single filing, 10-Q, filed 2024-08-02, accession 0000320193-24-000081) [S1]. No web search, other APIs, or model memory were used.
- **Method:** Exact start-and-end matching in USD; latest eligible filing per interval; repeated filings not additive.

## Background and Context

- The concept measures revenue from contracts with customers, excluding tax collected from the customer [S1].
- The filing context is FY2024, period Q3 (10-Q); `fy`/`fp` are filing context, not the issuer's fiscal calendar.
- The quarter interval (2024-03-31 to 2024-06-29) and the nine-month interval (2023-10-01 to 2024-06-29) share an end date but are distinct periods; they are not additive.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 85,777 | 2024-03-31 | 2024-06-29 | [S1] |
| Nine-month revenue | 296,105 | 2023-10-01 | 2024-06-29 | [S1] |

- Both required intervals were found in the returned evidence and are reported as facts [S1].

## Detailed Analysis

- **Q3 revenue (reported fact):** $85,777 million for 2024-03-31 to 2024-06-29, from the 10-Q filed 2024-08-02 [S1].
- **Nine-month revenue (reported fact):** $296,105 million for 2023-10-01 to 2024-06-29, from the same filing [S1].
- **H1 revenue (calculation):** Nine-month revenue minus Q3 revenue = 296,105 − 85,777 = 210,328 (USD millions), computed via `calculate_report_metrics`.

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 210,328 | Nine-month revenue minus Q3 revenue (USD millions) |

- The H1 figure is a derived calculation, not a separately reported fact.

## Risks and Limitations

- Evidence is limited to a single SEC company-facts response; no independent verification of the underlying filing text was performed.
- Values are converted from USD to whole USD millions; no rounding adjustment was needed (values were already whole millions).
- The tool checks citation identities and arithmetic, not semantic extraction; period and unit matching was done manually against the returned records.
- No missing evidence: both required intervals were available, so no "Unavailable" entries were needed.

## Conclusion

- Apple's FY2024 Q3 revenue was $85,777 million and first-nine-months revenue was $296,105 million, both reported in the 10-Q filed 2024-08-02 [S1].
- The derived H1 revenue is $210,328 million (nine-month minus Q3).
- This report contains no investment recommendation.

## Sources

- [S1] SEC company-facts API, Apple Inc. (CIK 0000320193), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, as of 2025-03-31. Filing: 10-Q, filed 2024-08-02, accession 0000320193-24-000081. https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json
