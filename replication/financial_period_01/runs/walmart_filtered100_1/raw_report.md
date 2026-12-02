# Walmart Inc. — Revenue Report: FY2025 Q3 and First Nine Months

## Executive Summary

- Q3 FY2025 revenue (2024-08-01 to 2024-10-31): **$169,588 million** [S1].
- Nine-month FY2025 revenue (2024-02-01 to 2024-10-31): **$500,431 million** [S1].
- H1 revenue (derived: nine-month minus Q3): **$330,843 million** (calculation, not a separately reported figure).
- Both required intervals were present in the SEC company-facts response; no values were unavailable.

## Scope and Information Sources

- **Issuer:** Walmart Inc. (CIK 0000104169); concept: `Revenues` (USD).
- **Source:** SEC company-facts API response (single source, [S1]); no web search, other APIs, or model memory used.
- **Filing context:** 10-Q, filed 2024-12-06, accession 0000104169-24-000178, fy=2025, fp=Q3 (filing context only; not the issuer fiscal calendar).
- **Selection rule:** exact start AND end match, USD units, filing date on or before 2025-03-31; latest eligible filing per interval; repeated filings not additive.

## Background and Context

- The `Revenues` concept covers revenue recognized from goods sold, services rendered, and other earning activities, before deduction of interest expense [S1].
- The two returned records share the end date 2024-10-31 but differ in start date: the quarter (start 2024-08-01) and the cumulative nine-month period (start 2024-02-01). They are distinct measures and are not additive.
- The derived "H1 revenue" label here denotes the first six months of the fiscal year (2024-02-01 to 2024-07-31), computed as the difference between the nine-month cumulative and the Q3 quarter.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 169,588 | 2024-08-01 | 2024-10-31 | [S1] |
| Nine-month revenue | 500,431 | 2024-02-01 | 2024-10-31 | [S1] |

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 330,843 | Nine-month revenue (500,431) minus Q3 revenue (169,588), whole USD millions |

## Detailed Analysis

- **Q3 revenue:** $169,588 million for the quarter 2024-08-01 to 2024-10-31, as reported in the 10-Q filed 2024-12-06 [S1].
- **Nine-month revenue:** $500,431 million for the cumulative period 2024-02-01 to 2024-10-31, from the same filing [S1].
- **H1 revenue (calculation):** 500,431 − 169,588 = **330,843** USD millions, computed with exact decimal arithmetic via the metrics tool. This is a derived figure, not a separately reported fact.
- Original USD values (169,588,000,000 and 500,431,000,000) were converted to whole USD millions for presentation.

## Risks and Limitations

- Single-source evidence: all figures derive from one SEC company-facts response [S1]; no cross-check against the underlying 10-Q document text was performed.
- The derived H1 figure is a calculation, not a reported line item; it depends on the correctness of the two reported inputs.
- `fy`/`fp` fields are filing context only and were not used to define the issuer fiscal calendar.
- No evidence gaps: both required intervals were present in the returned data.

## Conclusion

- Walmart's reported Q3 FY2025 revenue was $169,588 million and nine-month FY2025 revenue was $500,431 million [S1].
- The derived first-half (H1) revenue is $330,843 million (nine-month minus Q3).
- All requested intervals were available in the evidence; no values were marked Unavailable.

## Sources

- [S1] SEC company-facts API, Walmart Inc. (CIK 0000104169), concept `Revenues`, filed on or before 2025-03-31; 10-Q filed 2024-12-06 (accession 0000104169-24-000178). https://data.sec.gov/api/xbrl/companyfacts/CIK0000104169.json
