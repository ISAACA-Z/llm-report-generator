# NVIDIA Revenue Report — FY2025 Q3 and First Nine Months

## Executive Summary

- Q3 FY2025 revenue (2024-07-29 to 2024-10-27): **35,082 USD millions** [S1].
- Nine-month FY2025 revenue (2024-01-29 to 2024-10-27): **91,166 USD millions** [S1].
- H1 revenue (calculated as nine-month minus Q3): **56,084 USD millions**.
- Both required intervals were found in the SEC company-facts response; no values were unavailable.

## Scope and Information Sources

- **Source:** SEC XBRL company facts for NVIDIA Corp (CIK 0001045810), concept `Revenues`, filed on or before 2025-03-31 [S1].
- **Eligible filing:** 10-Q filed 2024-11-20 (accn 0001045810-24-000316), the latest eligible filing containing both required intervals [S1].
- **Matching criteria:** exact start and end dates, USD units, filing date on or before 2025-03-31.
- **Out of scope:** web search, other APIs, and model memory were not used; no values were reconstructed from unrelated periods.

## Background and Context

- NVIDIA's fiscal year 2025 began 2024-01-29; the `fy`/`fp` fields in the data are filing context, not the issuer's fiscal calendar.
- The Q3 interval (2024-07-29 to 2024-10-27) is a single quarter; the nine-month interval (2024-01-29 to 2024-10-27) is cumulative and shares the same end date. They are distinct measures and are not additive.
- The returned dataset was truncated by the runtime record cap, but both required intervals were present.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 35,082 | 2024-07-29 | 2024-10-27 | [S1] |
| Nine-month revenue | 91,166 | 2024-01-29 | 2024-10-27 | [S1] |

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 56,084 | Nine-month revenue (91,166) minus Q3 revenue (35,082), in whole USD millions |

- Q3 revenue and nine-month revenue are reported facts from the 10-Q [S1].
- H1 revenue is a calculation derived from those two reported figures.

## Detailed Analysis

- **Q3 revenue (35,082 USD millions):** reported for the quarter 2024-07-29 to 2024-10-27 in the 10-Q filed 2024-11-20 [S1].
- **Nine-month revenue (91,166 USD millions):** reported for the cumulative period 2024-01-29 to 2024-10-27 in the same 10-Q [S1].
- **H1 revenue (56,084 USD millions):** calculated as 91,166 − 35,082. This equals the first-half (Q1+Q2) cumulative revenue implied by the reported figures.
- Original USD values (35,082,000,000 and 91,166,000,000) were converted to whole USD millions without rounding loss.

## Risks and Limitations

- The company-facts response was truncated by the runtime record cap; only the returned records were used.
- The `Revenues` concept is the issuer's reported revenue line; no segment, product, or geographic breakdown is provided in this source.
- H1 revenue is a derived calculation, not a separately reported figure.
- No investment recommendation is made.

## Conclusion

- Both required intervals were present in the eligible 10-Q filing [S1].
- Q3 FY2025 revenue was 35,082 USD millions; nine-month FY2025 revenue was 91,166 USD millions; the derived H1 revenue was 56,084 USD millions.
- No evidence gaps affected the required facts or the dependent calculation.

## Sources

- [S1] SEC XBRL company facts, NVIDIA Corp (CIK 0001045810), concept `Revenues`, filed on or before 2025-03-31. https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json
