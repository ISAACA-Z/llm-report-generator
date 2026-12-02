# Walmart Inc. — Revenue Report: FY2025 Q3 and First Nine Months

## Executive Summary

- Q3 FY2025 revenue (2024-08-01 to 2024-10-31): **USD 169,588 million** [S1].
- Nine-month FY2025 revenue (2024-02-01 to 2024-10-31): **USD 500,431 million** [S1].
- H1 revenue (calculated as nine-month minus Q3): **USD 330,843 million** (derived; see Detailed Analysis).
- Both required intervals were present in the SEC company-facts evidence; no values were unavailable.

## Scope and Information Sources

- **Issuer:** Walmart Inc. (CIK 0000104169).
- **Concept:** `Revenues` (SEC XBRL company facts).
- **Evidence:** Single SEC company-facts tool response [S1], filtered to filings on or before 2025-03-31. No web search, other APIs, or model memory were used.
- **Eligible filing:** Form 10-Q, filed 2024-12-06 (accession 0000104169-24-000178), covering fiscal year 2025, period Q3. This is the latest eligible filing for both requested intervals.
- **Matching criteria:** exact start AND end dates, USD units, filing date on or before 2025-03-31.

## Background and Context

- The `Revenues` concept captures revenue recognized from goods sold, services rendered, and other earning activities, per the SEC concept definition [S1].
- The two returned records share the same end date (2024-10-31) but differ in start date: the quarter (start 2024-08-01) and the cumulative nine-month period (start 2024-02-01). They are distinct periods and are not additive.
- `fy`/`fp` fields are filing context only; the issuer's fiscal calendar is not assumed from them.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 169,588 | 2024-08-01 | 2024-10-31 | [S1] |
| Nine-month revenue | 500,431 | 2024-02-01 | 2024-10-31 | [S1] |

- Both required intervals were found in the returned evidence; no "Unavailable" entries were needed.
- Original USD values (169,588,000,000 and 500,431,000,000) were converted to whole USD millions.

## Detailed Analysis

- **Q3 revenue (reported fact):** USD 169,588 million for 2024-08-01 to 2024-10-31, from the 10-Q filed 2024-12-06 [S1].
- **Nine-month revenue (reported fact):** USD 500,431 million for 2024-02-01 to 2024-10-31, from the same 10-Q [S1].
- **H1 revenue (calculation):** Nine-month revenue minus Q3 revenue = 500,431 − 169,588 = **USD 330,843 million**, computed via `calculate_report_metrics` (Decimal arithmetic).

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 330,843 | Nine-month revenue (500,431) minus Q3 revenue (169,588), whole USD millions |

- The H1 figure is a derived calculation, not a separately reported fact.

## Risks and Limitations

- Evidence is limited to a single SEC company-facts response [S1]; no independent verification of the underlying filing content was performed.
- The tool response is a data snapshot; citation identity was checked, but semantic extraction and period matching rely on the stated start/end dates and units.
- The H1 figure is derived by subtraction and assumes the nine-month period is the sum of the first two quarters plus Q3; it is not a directly reported line item.
- No other periods, concepts, or filings were used; values present elsewhere but not in this response were not permitted.

## Conclusion

- Walmart's reported Q3 FY2025 revenue was USD 169,588 million and nine-month FY2025 revenue was USD 500,431 million [S1].
- The derived H1 revenue is USD 330,843 million (calculation).
- All requested intervals were available in the evidence; no gaps required "Unavailable" treatment. This report is informational and is not an investment recommendation.

## Sources

- [S1] SEC XBRL company facts, Walmart Inc. (CIK 0000104169), concept `Revenues`, filings on or before 2025-03-31. Form 10-Q, filed 2024-12-06, accession 0000104169-24-000178. Source: https://data.sec.gov/api/xbrl/companyfacts/CIK0000104169.json
