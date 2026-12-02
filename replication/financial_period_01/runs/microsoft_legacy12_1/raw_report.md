# Microsoft Revenue Report — FY2024 Q3 and First Nine Months

## Executive Summary
- **Q3 revenue (2024-01-01 to 2024-03-31): Unavailable** — no record with this exact start/end interval was returned by the permitted SEC company-facts tool.
- **Nine-month revenue (2023-07-01 to 2024-03-31): Unavailable** — no record with this exact start/end interval was returned.
- **H1 revenue (nine months minus Q3): Unavailable** — both inputs are missing, so the calculation cannot be performed.
- The tool returned 12 records for the concept, but none match the two required intervals exactly. Per instructions, no reconstruction from unrelated periods was performed.

## Scope and Information Sources
- **Source:** SEC company-facts API, CIK 0000789019 (Microsoft Corporation), concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31 [S1].
- **Matching rule:** exact start AND end dates, USD units, filing date ≤ 2025-03-31; latest eligible filing per interval; repeated filings not additive.
- **Returned records (12):** intervals include 2024-07-01→2024-12-31, 2024-10-01→2024-12-31, 2023-07-01→2023-12-31, 2023-10-01→2023-12-31, 2023-07-01→2024-06-30, 2022-07-01→2023-06-30, 2021-07-01→2022-06-30, 2024-07-01→2024-09-30, 2023-07-01→2023-09-30, and prior full-year periods [S1].
- **Not returned:** any record with start 2024-01-01/end 2024-03-31 (FY2024 Q3) or start 2023-07-01/end 2024-03-31 (first nine months of FY2024).

## Background and Context
- Microsoft's fiscal year ends June 30; FY2024 Q3 is the quarter ending 2024-03-31, and the first nine months of FY2024 span 2023-07-01 to 2024-03-31.
- The requested concept is revenue from contracts with customers, excluding assessed tax, reported in USD.
- The `fy`/`fp` fields in the API are filing context, not the issuer's fiscal calendar; `frame` is likewise not the issuer fiscal calendar.

## Key Findings
- **Q3 revenue: Unavailable** — required interval 2024-01-01 to 2024-03-31 absent from returned evidence.
- **Nine-month revenue: Unavailable** — required interval 2023-07-01 to 2024-03-31 absent from returned evidence.
- **H1 revenue: Unavailable** — dependent on both missing facts.
- No eligible record was excluded on filing-date grounds; the gap is purely an interval-match gap in the returned dataset.

## Detailed Analysis

### Required Facts

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | Unavailable | 2024-01-01 | 2024-03-31 | — |
| Nine-month revenue | Unavailable | 2023-07-01 | 2024-03-31 | — |

### Derived Metric

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | Unavailable | Nine-month revenue minus Q3 revenue (both inputs unavailable) |

- Calculation was submitted to `calculate_report_metrics` with both inputs marked unavailable; the tool returned H1 revenue as unavailable with missing inputs Q3 and Nine-month revenue.
- No values were reconstructed from other periods (e.g., the 2023-07-01→2024-06-30 full-year figure of USD 245,122 million [S1] is a different interval and was not used).

## Risks and Limitations
- **Evidence gap:** The permitted tool response does not contain the two required intervals; both facts and the derived metric are therefore Unavailable.
- **No substitution:** Per instructions, values from memory, other filings, or unrelated periods were not used.
- **Scope:** This report covers only the requested concept and intervals; no other financial metrics are reported.
- **Not an investment recommendation.**

## Conclusion
- The requested FY2024 Q3 and first-nine-months revenue figures for Microsoft could not be reported because the permitted SEC company-facts response did not include records matching the exact required intervals. All three required outputs (Q3 revenue, Nine-month revenue, H1 revenue) are Unavailable.

## Sources
- [S1] SEC company-facts API, CIK 0000789019, concept `RevenueFromContractWithCustomerExcludingAssessedTax`, filed on or before 2025-03-31. https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json
