# Montage Technology: sizing DDR5 server memory-interface chips

Author: Weltin Shao

Data as of December 2026

Keywords: DDR5 · Servers · DIMMs · Interface chips · Market sizing

[中文](README.md) · [Download PDF](output/montage-server-interconnect-market-report-en.pdf) · [Excel research model](output/montage-server-interconnect-market-model.xlsx)

**Key findings**

- Q3 interconnect sales were approximately CNY 2.047bn, about 98% of group sales, broader than DDR5 server interface chips.

- Starting from 5.5m worldwide quarterly systems, the baseline implies 29.7m eligible DDR5 modules. The illustrative RCD, MRCD and MDB market is USD 365m.

- Lower module population and mix reduce the opportunity to USD 211m. At unchanged baseline configuration, three assumed price sets span USD 244m–487m. System retimers are excluded.

Use global server volume, configuration eligibility, populated sockets and installed DIMMs; derive chip counts by module architecture and stress pricing separately from supplier allocation.

## 01 DDR5 interfaces within Montage’s interconnect business

Montage reported Q3 interconnect sales of CNY 2.047bn at 68.4% gross margin, or CNY 5.158bn at 68.9% over nine months. The third through fifth DDR5 RCD sub-generations gained shipment mix. Interconnect accounted for about 98.5% of CNY 2.079bn group Q3 revenue, but the reported product line covers more than server DDR5 interface chips. [3]

Server DIMMs connect the processor and memory. A registered DIMM (RDIMM) uses one RCD; a multiplexed-rank DIMM (MRDIMM) uses one MRCD and ten MDB data buffers. These are separate architectures, so no standard RCD is added to an MRDIMM. Other module types and ancillary power or temperature chips are outside scope. [1][6]

### Table 1 · Chip counts per DDR5 module

Unit: chips per module

| Architecture | Interface chip | Chips per DIMM |
| --- | --- | --- |
| Registered DIMM | RCD | 1 |
| Multiplexed-rank DIMM | MRCD | 1 |
| Multiplexed-rank DIMM | MDB | 10 |

Source: [1] pp. 20–21, 35–36; [6] PDF p.136.

In September the company announced mass production of the fifth-generation RCD. Volume production of one generation does not guarantee supplier allocation across every platform, and reported product-line sales cannot establish three separate chip shipment volumes. [3][5]

## 02 Count installed modules before applying chip prices

IDC’s 21 December release estimates 5.5m worldwide Q3 2026 server shipments, not DDR5 systems or Montage customers. Assume 60% use eligible DDR5 RDIMMs or MRDIMMs, with 1.5 populated CPU sockets and six relevant installed modules per socket: 5.5m × 60% × 1.5 × 6 = 29.7m modules. All three coefficients are explicit assumptions verifiable against customer configurations, not observed worldwide counts. Physical slot capacity is not installed population. [4]

The January 30 Hong Kong prospectus describes a broad industry price range of approximately USD 0.2–16 across memory interconnect products, including supporting and interface chips. It is neither a Q3 SKU quote nor a current hard cap. The baseline uses illustrative net prices of USD 9, 12 and 3 for RCD, MRCD and MDB, within that broad range. These are not inferred realized ASPs from the range or company revenue. [6]

### Table 2 · Baseline three-chip component opportunity

Unit: as shown in column headers

| Chip | Million units | Assumed USD/unit | USD million |
| --- | --- | --- | --- |
| RCD | 26.73 | 9 | 240.57 |
| MRCD | 2.97 | 12 | 35.64 |
| MDB | 29.70 | 3 | 89.10 |
| Total | — | — | 365.31 |

Source: Author scenario: configuration [1][6], systems [4]. 90% RDIMM, 10% MRDIMM assumed.

At baseline prices a standard module carries USD 9 in interface chips, while a high-bandwidth module carries USD 12 + 10 × 3 = USD 42. A 90%/10% mix weights the average to USD 12.30 per module. These configurations directly determine chip quantities and value, independently of processor count.

## 03 Separate population, architecture mix and prices

Reduce population from six to four modules per socket with other factors fixed: eligible modules become 19.8m and value falls from USD 365.31m to USD 243.54m. Then reduce MRDIMM mix from 10% to 5%; value falls to USD 210.87m. The sequential losses are USD 121.77m and USD 32.67m, conditional on their order. At baseline volume each additional percentage point of MRDIMM mix adds USD 9.801m to interface-chip value.

### Figure 1 · Sequential configuration effects

Unit: USD million

![Figure 1 · Sequential configuration effects](assets/chart-1-en.svg)

Source: Author scenario; assumes unchanged chip prices. Inputs in workbook.

Hold the baseline 29.7m modules and 10% MRDIMM mix fixed. Compare low assumed net prices of USD 6/8/2, baseline 9/12/3 and high 12/16/4. The corresponding values are USD 243.54m, 365.31m and 487.08m; USD 16 in the high set is illustrative, not a measured MRCD transaction ceiling.

### Figure 2 · Net-price sensitivity at fixed configuration

Unit: USD million

![Figure 2 · Net-price sensitivity at fixed configuration](assets/chart-2-en.svg)

Source: Author scenarios, not published product quotes or price forecasts.

## 04 From the addressable configuration to supplier allocation

Qualification involves compatibility and reliability evaluation by CPU platform and memory-module manufacturers before procurement allocation; qualification in one generation does not guarantee every OEM or the next generation. [6] The workbook separates value-weighted qualification coverage and share after qualification. Illustrative values of 70% and 30% imply USD 76.715m allocated at baseline, and USD 44.283m at the lower configuration. Neither is measured Montage share, awarded orders or recognized revenue.

If share after qualification falls to an assumed 10%, the baseline allocation becomes about USD 25.572m without changing the three-chip market. Order confirmation, delivery, acceptance and revenue recognition may fall in different periods. Tracking these stages is more useful than dividing revenue by assumed chip prices to infer a supposed market share.

As of October 26 the company reported CNY 2.50bn–2.79bn of interconnect orders expected to ship in Q4, covering the entire line. For only the USD-denominated portion, the issuer used the PBoC rate of CNY 6.7162 per USD on October 26, 2026; this report does not perform another translation. This cannot be compared directly with the Q3 USD illustration of three server DDR5 chips or used to infer the 60% eligibility or supplier allocation assumptions. [3]

The next step is deployment-weighted DDR5 platform bills of materials, then configuration by generation and module manufacturer, and finally replacement of placeholder prices. Volume-production milestones expand the opportunity to compete but cannot replace actual allocation, shipment or revenue evidence.

## 05 Appendix: system interconnect remains outside the memory market

A PCIe retimer restores system-link signals and is not a DIMM component. The interim report illustrates an eight-card system using 8–16 retimers. A separate assumption of 5% worldwide servers in that topology, ten retimers each and USD 25 per chip (independent illustrative price, outside the memory-chip price reference) implies USD 68.75m. None of the DDR5 market or allocation figures includes this system-level value. [2]

## Scope and definitions

Company results retain consolidated CNY; global component scenarios use USD assumed net prices without translating group results. Coverage is limited to RCD, MRCD and MDB on server DDR5 RDIMMs and MRDIMMs; DDR4, LRDIMMs, PC interfaces, module supporting chips and system-level interconnect are excluded.

## Sources

[1] [Montage · 2025 Annual Report / 2025 年年度报告](https://www.montage-tech.com/uploads/files/202605/688008_2025_Annual_20260331.pdf) · 2026-03-31 · PDF pp. 19–21, 35–36, 47–48; FY25

[2] [Montage · 2026 Interim Report / 2026 年半年度报告](https://www.montage-tech.com/uploads/files/202608/688008_2026_H1_20260829.pdf) · 2026-08-29 · PDF pp. 43–44, 54; 6M ended 2026-06-30

[3] [Montage · 2026 Q3 Report / 2026 年第三季度报告](https://static.cninfo.com.cn/finalpage/2026-10-30/1225643270.PDF) · 2026-10-30 · PDF pp. 1–3 incl. p.3 footnote 2; Q3 / nine months to 2026-09-30; issuer Oct26 FX used for USD orders

[4] [IDC · Worldwide Server Market / Worldwide Quarterly Server Tracker](https://www.idc.com/tech-market-trends/servers/) · 2026-12-21 · 3Q26, worldwide server market; updated Dec 21, 2026; market units

[5] [Montage · DDR5 fifth-generation RCD enters mass production](https://www.montage-tech.com/cn/Press_Releases/20260928) · 2026-09-28 · Issuer product release, 28 September 2026

[6] [Montage · 香港招股书 / Hong Kong prospectus](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0130/2026013000007.pdf) · 2026-01-30 · PDF pp. 136, 199 (printed pp. 126, 189); industry overview and product qualification

## Image credit

[SK Hynix DDR5 form factors](https://commons.wikimedia.org/wiki/File:SK_Hynix_DDR5_form_factors.jpg) · 4300streetcar · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Scaled to fit; JPEG recompressed and metadata stripped. The used photo retains its original license; no endorsement implied.
