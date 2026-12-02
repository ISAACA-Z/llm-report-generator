# Microsoft FY2024 Q3 and First Nine Months — Revenue Report

## Executive Summary
- Q3 FY2024 revenue (2024-01-01 to 2024-03-31): **$61,858 million** [S1].
- Nine-month FY2024 revenue (2023-07-01 to 2024-03-31): **$180,395 million** [S1].
- H1 revenue (calculated as nine-month minus Q3): **$118,537 million**.
- Both required intervals were present in the SEC company-facts response; no values were unavailable.

## Scope and Information Sources
- **Issuer:** Microsoft Corporation (CIK 0000789019) [S1].
- **Concept:** RevenueFromContractWithCustomerExcludingAssessedTax (revenue from contract with customer, excluding assessed tax) [S1].
- **Source:** SEC company-facts API response retrieved with `before=2025-03-31`, `limit=100` [S1]. No web search, other APIs, or model memory were used.
- **Eligibility applied:** exact start and end dates, USD units, filing date on or before 2025-03-31; latest eligible filing used per interval; repeated filings not additive.
- **Filing context:** both facts come from the 10-Q filed 2024-04-25 (accn 0000950170-24-048288), with filing context `fy=2024`, `fp=Q3` [S1].

## Background and Context
- The requested "Q3" interval (2024-01-01 to 2024-03-31) is the quarter ending 2024-03-31; the nine-month interval (2023-07-01 to 2024-03-31) is the cumulative period ending the same date. The two share an end date but are distinct measures (quarter vs. cumulative) and must not be conflated.
- `fy`/`fp` fields are filing context only and do not define the issuer's fiscal calendar; period matching was done on exact start/end dates.

## Key Findings
- Q3 revenue: **$61,858 million** (reported fact) [S1].
- Nine-month revenue: **$180,395 million** (reported fact) [S1].
- H1 revenue: **$118,537 million** (derived calculation, not a separately reported figure).

## Detailed Analysis

### Reported Revenue Facts

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 61,858 | 2024-01-01 | 2024-03-31 | [S1] |
| Nine-month revenue | 180,395 | 2023-07-01 | 2024-03-31 | [S1] |

- Original values converted from USD to whole USD millions: $61,858,000,000 → 61,858; $180,395,000,000 → 180,395 [S1].

### Derived Calculation

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 118,537 | Nine-month revenue (180,395) minus Q3 revenue (61,858), whole USD millions |

- H1 revenue is a calculation (difference of the two reported figures), not a separately reported fact. It was computed via the metrics tool using exact decimal arithmetic.

## Risks and Limitations
- Evidence is limited to the single SEC company-facts response [S1]; no cross-check against the 10-Q document text was performed.
- The H1 figure is derived by subtraction and assumes the nine-month period comprises the first two quarters plus Q3; it is not independently reported.
- `fy`/`fp` are filing context only; period identification relied on exact start/end dates.
- No other periods, segments, or concepts were requested or evaluated.

## Conclusion
- Both required intervals were available in the returned evidence: Q3 revenue of $61,858 million and nine-month revenue of $180,395 million [S1].
- The derived H1 revenue is $118,537 million (nine-month minus Q3).
- No evidence gaps affected the requested facts or calculation. This report is informational and is not an investment recommendation.

## Sources
- [S1] SEC company-facts API response, Microsoft Corporation (CIK 0000789019), concept RevenueFromContractWithCustomerExcludingAssessedTax, retrieved with before=2025-03-31, limit=100. Underlying filing: 10-Q, filed 2024-04-25, accn 0000950170-24-048288. Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json
