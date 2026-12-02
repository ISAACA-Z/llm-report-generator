# Walmart Inc. (CIK 0000104169) — FY2025 Q3 and First Nine Months Revenue Report

## Executive Summary

- **Q3 revenue** (quarter 2024-08-01 to 2024-10-31): **USD 169,588 million** [S1].
- **Nine-month revenue** (2024-02-01 to 2024-10-31): **USD 500,431 million** [S1].
- **H1 revenue** (calculated: nine-month minus Q3): **USD 330,843 million** (calculation).
- Both required intervals were found in the SEC company-facts response for concept `Revenues`, in USD, from the 10-Q filed 2024-12-06 (accession 0000104169-24-000178) [S1].
- No required interval was missing; no values were reconstructed from unrelated periods.

## Scope and Information Sources

- **Scope:** Walmart Inc. (CIK 0000104169), concept `Revenues`, fiscal year 2025 (filing context `fy=2025`, `fp=Q3`), for:
  - Quarter interval: 2024-08-01 to 2024-10-31
  - Nine-month interval: 2024-02-01 to 2024-10-31
- **Source:** SEC company-facts API response (XBRL company facts), retrieved with `before=2025-03-31`, `limit=100` [S1]. No web search, other APIs, or model memory were used.
- **Selection rule:** exact start AND end date match, USD units, filing date on or before 2025-03-31; latest eligible filing per interval; repeated filings are not additive.
- **Note:** `fy`/`fp` are filing context; `frame` is not the issuer fiscal calendar.

## Background and Context

- Walmart's fiscal year 2025 began 2024-02-01; the third fiscal quarter ended 2024-10-31 [S1].
- The 10-Q filed 2024-12-06 reports both the quarter (2024-08-01 to 2024-10-31) and the cumulative nine-month (2024-02-01 to 2024-10-31) revenue figures [S1].
- The same filing also reports the prior-year quarter (2023-08-01 to 2023-10-31: USD 160,804 million) and prior-year nine months (2023-02-01 to 2023-10-31: USD 474,737 million), which are context only and not part of the requested intervals [S1].

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 169,588 | 2024-08-01 | 2024-10-31 | [S1] |
| Nine-month revenue | 500,431 | 2024-02-01 | 2024-10-31 | [S1] |

- Q3 revenue of USD 169,588 million is a reported fact from the 10-Q filed 2024-12-06 [S1].
- Nine-month revenue of USD 500,431 million is a reported fact from the same filing [S1].
- The two figures share the end date 2024-10-31 but are distinct: one is the single quarter, the other is the cumulative nine-month total; they are not additive.

## Detailed Analysis

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 330,843 | Nine-month revenue (500,431) minus Q3 revenue (169,588), USD millions |

- **H1 revenue: 330,843** (USD millions) — calculated as Nine-month revenue minus Q3 revenue using exact Decimal arithmetic via `calculate_report_metrics`.
- This is a **calculation**, not a directly reported figure. It represents the first two fiscal quarters (2024-02-01 to 2024-07-31) implied by the reported cumulative and quarter figures.
- Consistency check (context): the 10-Q filed 2024-08-30 separately reports the six-month cumulative (2024-02-01 to 2024-07-31) as USD 330,843 million [S1], which matches the calculated H1 revenue. This is noted as corroboration only; the reported value used in this report is the calculated one per the requested basis.

## Risks and Limitations

- **Single source:** All figures derive from one SEC company-facts API response [S1]; no independent verification was performed.
- **Concept definition:** `Revenues` is the XBRL concept as defined by the SEC (revenue recognized from goods sold, services rendered, and other earning activities) [S1]; it is not restated or redefined here.
- **Truncation:** The API response indicated `projection_truncated=true`; the returned set may not include every historical record, though both required intervals were present.
- **Calculation basis:** H1 revenue is derived (nine-month minus Q3) and is not a separately reported line item in the source.
- **No investment recommendation** is made or implied.

## Conclusion

- Walmart's FY2025 Q3 revenue (2024-08-01 to 2024-10-31) was **USD 169,588 million** and first-nine-months revenue (2024-02-01 to 2024-10-31) was **USD 500,431 million**, both reported in the 10-Q filed 2024-12-06 [S1].
- The derived **H1 revenue: 330,843** USD millions equals nine-month revenue minus Q3 revenue.
- All required intervals were present in the evidence; no values were marked Unavailable and none were reconstructed from unrelated periods.

## Sources

- [S1] SEC XBRL company facts, Walmart Inc. (CIK 0000104169), concept `Revenues`, retrieved via `sec_company_facts` (before=2025-03-31, limit=100). Source URL: https://data.sec.gov/api/xbrl/companyfacts/CIK0000104169.json. Underlying filings: 10-Q filed 2024-12-06 (accession 0000104169-24-000178); 10-Q filed 2024-08-30 (accession 0000104169-24-000141, context only).
