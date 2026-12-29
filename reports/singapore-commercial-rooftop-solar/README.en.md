# Singapore’s commercial and industrial rooftop solar market: capacity, returns and the installer’s order book

Author: Weltin Shao

Data as of December 2026

Keywords: Commercial rooftops · Industrial rooftops · Solar PV · Self-consumption · Export settlement · Installation contractors

[中文](README.md) · [Download PDF](output/singapore-commercial-rooftop-solar-report-en.pdf) · [Excel research model](output/singapore-commercial-rooftop-solar-model.xlsx)

**Key findings**

- Private-sector grid-connected solar reached 1,540.8 MWp in Q3 2026. This is installed capacity across siting types, not unbuilt commercial roofs.

- For an illustrative 350 kWp project costing S\$332,500, using 75% of generation on site yields S\$77,700 in first-year operating cash. A five-year simple payback requires 54.5% self-use at the same prices.

- In the reference case, 60 qualified-or-not roof leads support 2.84 MWp of expected awards, but the team can deliver only 2 MWp that year. More leads need not mean more installations.

Reconcile installed stock, roof geometry and one-year tenders, then model avoided purchases, export receipts and fifteen years of project cash flows in constant Singapore dollars.

## 01 Installed private capacity is not an order pipeline

At the end of Q3 2026, Singapore had approximately 2,442 MWp of grid-connected PV, including 1,540.8 MWp attributed to private-sector users (63.1%). The Energy Market Authority (EMA) groups installations by user, not by roof, ground or water. A factory roof and an open-land project on the same estate may require different site access, owner approvals and procurement routes.[1][2]

### Table 1 · Grid-connected PV by type of user

Unit: MWp; end of Q3 2026

| User group | Installed MWp |
| --- | --- |
| Private sector | 1,540.8 |
| Town councils and HDB common services | 583.5 |
| Public service agencies | 164.7 |
| Residential | 153.3 |

Source: [1] EMA capacity by user; component precision exceeds the rounded national headline.

### Figure 1 · The national series tracks all mounting types

Unit: MWp; end-period capacity

![Figure 1 · The national series tracks all mounting types](assets/chart-1-en.svg)

Source: [2] EMA quarterly report, p. 2; reported rounded values.

JTC reports around 17 MWp installed across approximately 100 terrace workshops in SolarRoof Phase 4. Phase 5 went to tender in March 2025 for a projected 11 MWp. Its projection is not a Phase 4 delivery. A separate Jurong Island deployment spans open land and five buildings. An installer sourcing multi-roof estates should check whether a landlord has already awarded a portfolio tender before counting any of those roofs.[4]

## 02 From usable area to a one-year procurement window

SERIS mapped the 2014 building stock in three dimensions. Its 2020 roadmap identified 8.056m m² of net usable industrial roof and 1.656m m² of commercial roof. These net areas already reflect physical usability; applying the original roof-use percentage again would double-discount them. Nor are they vacant space in 2026. Existing arrays, demolition and alterations all require an address-level update.[3]

### Table 2 · A historical roof inventory filtered into three procurement cases

Unit: density in kWp/m²; other units shown

| Input or result | Conservative | Reference | Upside |
| --- | --- | --- | --- |
| Density per net m² | 0.17 | 0.19 | 0.21 |
| Technical stock incl. installed (MWp) | 1,651 | 1,845 | 2,040 |
| Uninstalled and uncommitted (%) | 12 | 22 | 32 |
| Commercial fit among open (%) | 45 | 60 | 75 |
| Procurement-ready within year (%) | 10 | 16 | 22 |
| Serviceable annual flow (MWp) | 8.9 | 39.0 | 107.7 |

Source: [3] Table 5.3 for area. Density and all three filters are assumptions in Model.

At 0.19 kWp/m², the 9.712m m² reference area supports approximately 1,845 MWp technically. Applying 22%, then 60%, then 16% yields about 39 MWp that could enter procurement in one year. If fieldwork halves the uninstalled, uncommitted fraction to 11%, with the other filters unchanged, the result falls to about 19.5 MWp. Resolving that fraction matters more than refining the national stock figure.

Sample industrial sheds, warehouses and commercial buildings separately. For each stratum, record net usable kWp, uninstalled and uncommitted kWp, commercially fit kWp and kWp ready for procurement within a year. Divide each stage by the preceding eligible capacity, not the roof count. Extrapolate each stratum using its independently dated net-capacity total, then aggregate. Remove committed but not commissioned capacity and deduplicate multi-roof tenders. Without a current islandwide roster, 39 MWp is a screening figure for due diligence, not a sales quota.

## 03 The owner’s return depends on when power is used

A kilowatt-hour used on site displaces the marginal energy charge under the supply contract. A kilowatt-hour exported earns the applicable export settlement. EMA’s Enhanced Central Intermediary Scheme uses half-hourly wholesale prices; eligible Simplified Credit Treatment customers receive the regulated tariff less grid charges. Fixed capacity or demand charges do not automatically disappear when panels are installed.[5]

### Table 3 · Three outcomes for the same 350 kWp roof

Unit: SGD excluding GST; year-one cash after operating costs

| Metric | Conservative | Reference | Upside |
| --- | --- | --- | --- |
| Self-consumption (%) | 55 | 75 | 90 |
| Year-one energy (thousand kWh) | 385 | 420 | 455 |
| Avoided / export price (S\$/kWh) | 0.19 / 0.06 | 0.23 / 0.10 | 0.27 / 0.13 |
| Initial investment (S\$) | 402,500 | 332,500 | 280,000 |
| Year-one operating cash (S\$) | 43,628 | 77,700 | 112,280 |
| Simple payback (years) | 9.23 | 4.28 | 2.49 |
| 5-year net present value (S\$) | -220,724 | -8,474 | 188,365 |
| 15-year net present value (S\$) | -11,885 | 383,054 | 765,081 |

Source: [5] Settlement structure. Prices, output and results are Model assumptions or calculations, not price observations.

The reference project generates 420,000 kWh in year one. On-site use of 315,000 kWh saves S\$72,450; 105,000 kWh of exports earn S\$10,500. Subtract S\$5,250 of operating costs and the owner keeps S\$77,700. This is an owner-funded case. A third-party-financed contract leaves the owner with its agreed discount or roof rent, not both that payment and the generator’s project cash.[4][5]

Simple payback holds year-one cash constant. NPV instead uses 0.5% annual degradation, a year-eight replacement and a 6% real discount rate. The reference project has a fifteen-year NPV of S\$383,054. With only five legally usable years and no renewal, compensation, salvage or removal charge, the same case has an NPV of −S\$8,474 despite a 4.28-year simple payback. The conservative case also has a negative fifteen-year NPV of S\$11,885.

## 04 Installer sales stop at the smaller of orders and delivery capacity

Suppose a team reaches 60 distinct roofs, can quote on 45%, wins 30% of quotes and averages 0.35 MWp per win. This yields 8.1 expected awards, or 2.835 MWp; actual jobs come in whole sites. With a 2 MWp delivery ceiling, 2 MWp is feasible. At S\$950/kWp, that represents S\$1.90m of equipment-and-installation turnover, not gross profit.

### Table 4 · One installer’s deliverable capacity over one year

Unit: illustrative; not company guidance

| Commercial input | Conservative | Reference | Upside |
| --- | --- | --- | --- |
| Distinct roof leads | 30 | 60 | 90 |
| Quote-ready / win rate | 30% / 20% | 45% / 30% | 55% / 40% |
| Delivery ceiling (MWp) | 0.80 | 2.00 | 5.00 |
| Expected deliverable (MWp) | 0.36 | 2.00 | 5.00 |

Source: Scenario model, rows leads through som.

### Figure 2 · Five-year payback depends on on-site consumption

Unit: years; all other reference assumptions fixed

![Figure 2 · Five-year payback depends on on-site consumption](assets/chart-2-en.svg)

Source: Sensitivity sheet; simple year-one cash payback. Dashed line marks five years.

Test two price-changing facts first. Overlay half-hourly load and generation, including weekend shutdowns and a possible tenant change. Then establish the enforceable roof term. Enter remaining (legally usable years) and exitcost (removal and reinstatement costs) in the workbook to test NPV at expiry. Confirm who receives electricity savings and who bears exit costs. Obtain a binding quote only if the owner-funded investment meets the return hurdle within that term. The 3 GWp and 4 GWp targets for 2030 and 2035 cover all siting types; EMA has commissioned a roadmap refresh. If new capacity shifts to façades, public roofs or water, industrial-roof contractors will not share that growth proportionately.[6][7]

## Scope and definitions

Existing grid-connected industrial and commercial rooftops in Singapore, including factories, warehouses and commercial buildings. Excludes housing, ground, water and façades. MWp and kWp denote DC peak nameplate capacity; kWh is delivered energy. The geometric stock includes existing installations. Scenario filters remove installed, committed, unsuitable and not-yet-ready sites. Monetary assumptions are in SGD excluding GST. Cases are joint scenarios, not statistical confidence intervals.

## Sources

[1] [EMA · Grid-connected solar capacity by user type](https://www.ema.gov.sg/resources/statistics/installed-capacity-of-grid-connected-solar-photovoltaic-systems) · updated 2026-12-17 · Q3 2026, summary and linked capacity spreadsheet

[2] [EMA · Singapore Solar Photovoltaic Report](https://www.ema.gov.sg/content/dam/corporate/resources/statistics/files/pdf/EMA-Statistics-Solar-PV-Report-Q32026.pdf.coredownload.pdf) · Q3 2026; linked 2026-12-17 · PDF pp. 2–3, total MWp and installation counts

[3] [SERIS, National University of Singapore · Update of the Solar PV Roadmap for Singapore](https://www.seris.nus.edu.sg/wp-content/uploads/2023/07/Update-of-the-Solar-Roadmap-for-Singapore-March-2020.pdf) · 2020-03 · Table 5.3, PDF p. 29; 2014 building-stock 3D model

[4] [JTC · Sustainability Report FY2024](https://www.jtc.gov.sg/-/media/project/jtc-cx/corpweb/assets/about-jtc/resources/documents/jtc-sustainability-report-fy2024.pdf) · FY2024 report · printed p. 26, SolarRoof Phases 4 and 5

[5] [EMA · Payment Schemes](https://www.ema.gov.sg/consumer-information/solar/payment-schemes) · checked 2026-12-28 · Simplified Credit Treatment and Enhanced Central Intermediary Scheme

[6] [EMA · Five-Year Energy Infrastructure Plan](https://www.ema.gov.sg/news-events/news/media-releases/2026/five-year-infrastructure-plan-to-meet-unpredecented-future-demand) · 2026-10-26 · Solar deployment targets for 2030 and 2035

[7] [EMA · New Initiatives to Boost Solar Deployment](https://www.ema.gov.sg/news-events/news/media-releases/2026/ema-launches-new-initiatives-to-boost-solar-deployment-in-singapore) · 2026-10-27 · paras. 2–4, refreshed SERIS roadmap and grid study

[8] [EMA · Number of grid-connected installations by user type](https://www.ema.gov.sg/resources/statistics/number-of-grid-connected-solar-photovoltaic-installations) · Q3 2026; checked 2026-12-28 · Installations by user type; count, not a cadastral rooftop inventory

## Image credit

[Solar Panels on Punggol HDB flats.jpg](https://commons.wikimedia.org/wiki/File:Solar_Panels_on_Punggol_HDB_flats.jpg) · Deoma12 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · Scaled to fit; JPEG recompressed and metadata stripped. The used photo retains its original license; no endorsement implied.
