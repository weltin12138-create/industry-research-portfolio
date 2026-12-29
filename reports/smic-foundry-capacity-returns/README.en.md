# SMIC: wafer capacity, sales mix and the return on expansion

Author: Weltin Shao

Data as of December 2026

Keywords: Foundry · utilization · wafer mix · depreciation · capital spending

[中文](README.md) · [Download PDF](output/smic-foundry-capacity-returns-report-en.pdf) · [Excel research model](output/smic-foundry-capacity-returns-model.xlsx)

**Findings**

- Quarter-end monthly capacity rose about 1.8% in Q3 2026, while wafer shipments rose 5.7%. Utilization and sales mix both supported gross margin.

- D&A in cost of sales rose US\$21.0m, while other manufacturing costs fell US\$29.1m. Adding capacity alone does not explain the gross profit increase.

- A high loading rate need not cover an expansion’s cost of capital. The illustrative project has a negative ten-year pre-tax NPV at 98% loading. This is a screening example, not SMIC’s actual project return.

Reconcile shipments, mix and manufacturing costs; test cash funding in CNY and model standalone expansion economics.

## 01 Capacity additions and the demand to fill them

A foundry manufactures wafers for chip designers. New tools increase production potential, not necessarily customers’ purchases in the same quarter. SMIC sold 9.697m equivalent wafers in 2025 versus 8.021m in 2024; disclosed average selling price fell from CNY6,639 to CNY6,476. Volume increased even as price declined. [1]

By Q3 2026, quarter-end capacity had risen by 20,250 equivalent wafers per month, while shipments rose by 164,188 wafers for the quarter. The first is an exit rate; the second is a period flow. Utilization uses output divided by estimated available quarterly capacity, not shipments. [3][4]

### Table 1　Capacity, shipments and utilization

| Metric | 2025Q3 | 2026Q2 | 2026Q3 |
|---|---|---|---|
| Exit capacity (eq./month) | 1,022,750 | 1,096,500 | 1,116,750 |
| Quarterly shipments (eq.) | 2,499,465 | 2,869,495 | 3,033,683 |
| Utilization (%) | 95.8 | 93.7 | 97.3 |

[3] p.5; [4] p.5. All volumes are eight-inch standard logic equivalents.

### Figure 1　Wafer equivalents shipped

![Wafer equivalents shipped](assets/chart-1-en.png)
[4] p.5.

To judge whether demand can absorb the next expansion, read shipments alongside utilization. Flat deliveries and lower loading after an increase in capacity can reflect a production ramp or soft demand. Subsequent shipments and loading must recover together before treating the dip as temporary.

## 02 A shift in mix changes the revenue per wafer

Industrial and automotive applications accounted for 19.3% of Q3 wafer revenue, up from 11.9% a year earlier; smartphones fell to 14.3%. The denominator is wafer revenue, not group revenue or physical wafers. [4]

Multiplying group sales by the wafer-service share before dividing by equivalent shipments gives about US\$1,008 per wafer in Q3 versus US\$991 in Q2. The service mix is rounded to one decimal place, so these are estimates. A higher average does not establish that a particular customer paid more for the same product. [4]

### Table 2　Sources of wafer revenue

| Share of wafer revenue (%) | 2025Q3 | 2026Q2 | 2026Q3 |
|---|---|---|---|
| Smartphones | 21.5 | 16.9 | 14.3 |
| Computers and tablets | 15.2 | 15.6 | 18.3 |
| Consumer electronics | 43.4 | 44.2 | 40.6 |
| Connectivity and wearables | 8.0 | 6.8 | 7.5 |
| Industrial and automotive | 11.9 | 16.5 | 19.3 |

[4] p.5. Each column sums to 100%.

### Figure 2　Estimated industrial and automotive wafer revenue

![Estimated industrial and automotive wafer revenue](assets/chart-2-en.png)
[4] pp.4–5; group sales × wafer-service share × application share.

SMIC separately disclosed a wafer ASP of CNY6,667 in H1 2026 versus CNY6,482 in H1 2025; those direct CNY observations are comparable with each other. Twelve-inch wafers represented 78.9% of wafer revenue in Q3, but diameter is not a process node. Neither process yield nor product-level profit follows from the mix data. [2][4]

## 03 Reconciling the quarterly gross profit increase

Group revenue rose US\$184.45m in Q3, but gross profit increased by US\$192.55m. Cost of sales fell US\$8.10m: other manufacturing costs declined by more than the rise in depreciation and amortization charged to cost of sales. [4]

### Table 3　Gross profit reconciliation

| US\$ million | 2025Q3 | 2026Q2 | 2026Q3 |
|---|---|---|---|
| Group revenue | 2,381.82 | 3,005.59 | 3,190.04 |
| D&A in cost of sales | 804.41 | 924.80 | 945.76 |
| Other manufacturing costs | 1,054.61 | 1,320.15 | 1,291.09 |
| Group gross profit | 522.81 | 760.64 | 953.19 |
| Group-wide D&A | 995.86 | 1,211.72 | 1,270.42 |

[4] pp.4, 6. Total D&A includes the cost-of-sales charge; do not deduct both.

### Figure 3　Cost-of-sales D&A per shipped equivalent wafer

![Cost-of-sales D&A per shipped equivalent wafer](assets/chart-3-en.png)
[4] pp.5–6; cost-of-sales D&A divided by equivalent shipments.

Cost-of-sales D&A rose in dollars, yet fell from US\$322 to US\$312 per equivalent wafer shipped. This intensity measure is not a product standard cost: timing differences between output and sales, and other activities, affect the match. Management attributed the margin rise from 25.3% to 29.9% to utilization and mix without quantifying their separate contributions. [4]

## 04 Like-period funding of capital expansion

In the first nine months of 2026, operating cash rose from CNY12.29bn to CNY28.63bn and cash purchases of long-lived assets fell from CNY42.20bn to CNY29.14bn, compared with the same prior-year period. The gap narrowed from CNY29.91bn to CNY516m. Higher operating cash contributed CNY16.34bn and lower asset purchases CNY13.06bn. This is group funding coverage, not cash distributable to the parent’s shareholders. [3]

### Table 4　Like-period CNY funding coverage

| CNY million | 9M 2025 | 9M 2026 |
|---|---|---|
| Operating cash flow | 12,287.6 | 28,625.5 |
| Cash purchases of long-lived assets | 42,199.3 | 29,141.8 |
| Operating cash less purchases | −29,911.8 | −516.3 |

[3] pp.15–16; same nine-month periods.

### Figure 4　Quarterly capex in the separate USD disclosure

![Quarterly capex in the separate USD disclosure](assets/chart-4-en.png)
[4] p.5. These USD capex disclosures are not spliced into the CNY cash-flow series.

The coverage gap was positive CNY1.03bn in H1 2026 and negative CNY1.55bn for Q3 alone; improvement has not occurred in every quarter. SMNC became wholly owned after the June minority-interest purchase; it was already consolidated, so the equity transaction did not itself add group capacity. Q3 China ASBE sales of CNY21.98bn and IFRS sales of US\$3.19bn remain in their respective currencies and standards; no exchange rate is inferred. [2][3][4]

## 05 High loading is not sufficient to earn the cost of capital

Consider a standalone, hypothetical US\$60m expansion with annual saleable capacity of 18,000 equivalent wafers. Each wafer earns US\$1,000 and costs US\$500 in variable cash costs; annual fixed cash cost is US\$2m and maintenance capex US\$0.4m. Assume ten years of straight-line depreciation, zero residual value and an 8% discount rate. Each loading case is constant from year one, and all output sells.

### Table 5　Illustrative ten-year project at three loading levels

| Metric | 75% | 90% | 98% |
|---|---|---|---|
| Annual equivalent shipments | 13,500 | 16,200 | 17,640 |
| Annual EBIT (US\$m) | −1.25 | 0.10 | 0.82 |
| Annual pre-tax cash flow (US\$m) | 4.35 | 5.70 | 6.42 |
| Pre-tax NPV (US\$m) | −30.81 | −21.75 | −16.92 |

Weltin Shao illustrative model; not SMIC project prices or budgets.

### Figure 5　Higher loading narrows but does not close the NPV gap

![Higher loading narrows but does not close the NPV gap](assets/chart-5-en.png)
Same assumptions as table; initial outlay plus ten end-of-year discounted cash flows.

At 90% loading, annual EBIT is slightly positive at US\$0.10m, but NPV is negative US\$21.75m. Holding costs constant, the price must reach about US\$1,200, or initial investment must be no more than roughly US\$38.25m. Loading alone would have to reach an infeasible 126%. The illustration excludes taxes, working capital, subsidies, financing and any construction or ramp delay.

A zero discount rate is allowed: under the middle loading case, ten-year net cash equals 5.7×10−60 = negative US\$3m. The workbook uses the limiting ten-year annuity factor. Only a viable non-negative-NPV case warrants deeper validation of commitments, qualification and staged investment. Q4 guidance of 4%–6% sequential sales growth and 26%–28% margin is not an achieved result. [4]

## Scope and definitions

The study uses consolidated public disclosures. CNY accounts and USD IFRS results remain distinct, with no currency conversion or aggregation. Capacity is an exit rate; utilization relates to output; application mix uses wafer sales. The illustrative expansion is a project screen, not a company budget.


## Sources

[1] [SMIC 2025 Annual Report (China ASBE)](https://static.cninfo.com.cn/finalpage/2026-03-27/1225037057.PDF#page=6), 2026-03-27, PDF 6, 24–27, 129

[2] [SMIC 2026 Interim Report (China ASBE)](https://static.cninfo.com.cn/finalpage/2026-08-28/1225520297.PDF#page=7), 2026-08-28, PDF 7–8, 22, 73, 144

[3] [SMIC 2026 Third Quarter Report (China ASBE)](https://static.cninfo.com.cn/finalpage/2026-11-13/1225669092.PDF#page=3), 2026-11-13, PDF 3–5, 15–16

[4] [SMIC Unaudited Results for the Three Months Ended September 30, 2026 (IFRS)](https://static.cninfo.com.cn/finalpage/2026-11-12/1225669186.PDF#page=1), 2026-11-12, PDF 1–6

## Image credit

SMIC’s Pingshan site in Shenzhen, January 2022. [SMIC，Shenzhen Factory.jpg](https://commons.wikimedia.org/wiki/File:SMIC%EF%BC%8CShenzhen_Factory.jpg) · Lhzss8 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Resized proportionally and JPEG re-encoded; original licence retained. No crop.
