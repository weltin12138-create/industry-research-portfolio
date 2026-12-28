# California grid batteries: capacity growth and project revenue

Author: Weltin Shao

Data as of December 2026

Keywords: grid-scale storage · wholesale electricity · energy arbitrage · frequency regulation · capacity contracts · battery life

[中文](README.md) · [Download PDF](output/california-grid-battery-economics-report-en.pdf) · [Main model](output/california-battery-economics.xlsx) · [Capacity contract renewal and billing conditions (California sheet)](../../output/energy-infrastructure-scenario-supplement.xlsx)

## 01 Where the additional capacity is located

At the end of 2025, the CAISO balancing area had more than 17 GW of installed battery capacity. About 4.1 GW of participating capacity was added there in 2025, or roughly 54% of the 7.6 GW added across the wider ISO market footprint. That footprint includes other Western Energy Imbalance Market (WEIM) balancing areas and extends beyond California. [1][2]

Of the footprint’s 25.7 GW of active battery capacity, about 11.9 GW came from stand-alone projects, 11.5 GW from co-located projects and 2.3 GW from the storage components of hybrid and co-located hybrid resources. A battery and a solar farm using a common connection may have to share limited export capacity. A stand-alone battery’s charging opportunity depends more directly on access to low-priced power at its own grid location. [1]

Power measures the rate at which the fleet can discharge; energy measures how much it can store. Dividing close to 93 GWh of aggregate maximum stored energy by 25.7 GW of power gives about 3.6 hours. A buyer assessing one site needs its usable energy under the temperatures and years of service specified in the contract. [1][2]

### Active battery capacity in the western market footprint

Units: GW, year-end 2025

![Active battery capacity in the western market footprint](assets/chart-01.en.svg)

Source: [1] CAISO Department of Market Monitoring, p. 7.

## 02 How batteries shift electricity into the evening

Across the footprint, charging accounted for about 10% of load from 09:00 to 13:00 (hour-ending intervals HE10–13) in 2025. In the four California balancing areas identified in the monitor’s regional analysis (CAISO, BANC, LADWP and TIDC), batteries supplied about 15% of load from 17:00 to 22:00 (HE18–22). The two figures describe different places and hours, but illustrate the same service: a battery changes when electricity reaches the grid. [1]

Evening output also rose. The highest point on the footprint’s average five-minute net schedule profile reached about 9.1 GW in 2025, compared with 5.7 GW a year earlier, an increase of around 60%. More discharge after sunset helps serve rising net load. For an individual operator, it also means more competing offers at the very hours expected to pay best. [1][2]

Batteries can also adjust output in response to a regulation signal. They met about 85% of the CAISO balancing area’s upward and downward frequency regulation requirements in 2025. Yet a shrinking share of total battery capacity was scheduled for ancillary services as the fleet grew. Demand for rapid response is limited, leaving energy sales to account for more of the opportunity for new installations. [1]

### Charging, evening supply and regulation serve different needs

Units: Share of the specified load or requirement, 2025

| Service | Area | Share |
| --- | --- | --- |
| Charging, 09:00–13:00 | Market footprint | ≈ 10% |
| Supply, 17:00–22:00 | Four California balancing areas | ≈ 15% |
| Regulation requirements | CAISO balancing area | ≈ 85% |

Source: [1] CAISO Department of Market Monitoring, pp. 3, 9, 16.

## 03 Why unit revenue fell

Annual net market revenue for full-year batteries in the CAISO balancing area averaged approximately $78/kW-year in 2023, $53 in 2024 and $45 in 2025. Aggregate net market revenue across the area’s entire battery fleet nevertheless rose by about 2% in 2025. The full-year sample is defined separately in each calendar year. Its average fell from $53 to $45 per kW-year, while the fleet total grew with new installations. The fleet’s total measures market scale; the annual per-kW figures give a starting point for assessing the next facility. [1]

The market monitor attributes the decline per kW largely to lower peak energy prices. Its annual report puts actual 2025 net energy revenue at close to $35/kW-year and regulation revenue at about $9 for batteries operating the full year. The market total includes other settlements such as real-time bid cost recovery. To translate market proceeds into owners’ revenue, first establish who retains each settlement. Charging purchases are already reflected in net energy revenue. [1][2]

Consider one cycle delivering 400 MWh. At 85% round-trip efficiency, it takes about 470.6 MWh of purchases. At a charging price of $30/MWh and a sale price of $80/MWh, the cycle contributes approximately $17,882 before wear. A $5 allowance per MWh delivered leaves $15,882. A sale at $50/MWh instead leaves only $3,882 after wear. The sale-price threshold is about $40.29/MWh. Even while cycling is worthwhile, the cash available to cover longer-term costs can narrow sharply.

### Net market revenue per kW fell for full-year operating batteries

Units: USD per kW-year, CAISO balancing area

![Net market revenue per kW fell for full-year operating batteries](assets/chart-02.en.svg)

Source: [1] CAISO Department of Market Monitoring, pp. 29–30, fig. 2.24 (rounded).

## 04 What a capacity buyer receives

A resource adequacy (RA) agreement purchases the ability to deliver under specified conditions. Capacity payments therefore depend on eligible kW and delivery months rather than the amount of energy actually sold. Nameplate capacity, capacity eligible for an RA showing and paid capacity under a contract are distinct. Two 100 MW plants can receive different annual payments at the same monthly rate if their delivery commitments or paid months differ. During successive tight supply hours, state of charge, sustained discharge duration, planned and unplanned outages and contract availability deductions all affect capacity that can actually be paid. [1][3][4]

The CPUC’s contract samples also show why a quoted rate needs context. System RA contracted in 2024 for 2025–26 delivery averaged $25.19/kW-month across 34,529 MW-months. The 2025 contract sample, for 2026–27 delivery, averaged $9.19 across 28,236 MW-months. These are System RA entries reported for the SCE and PG&E areas under the CPUC’s Power Charge Indifference Adjustment (PCIA) mechanism. They cover technologies beyond batteries. The 2025–26 and 2026–27 delivery windows describe the months covered by each sample, not the terms of individual contracts. For procurement, the useful comparison starts with contracted capacity, delivery location, actual paid months and the rights transferred, followed by bids with comparable terms. [3][4]

In our capacity-only case, the seller retains net energy and ancillary-service proceeds. In the full-toll example, all market proceeds go to the buyer. Placing bids on a common basis requires allocating market settlements, charging responsibility and availability penalties to the right party. This reveals what the higher fee buys.

### System RA samples by signing year

Units: Price: USD/kW-month; volume: MW-months

| Signed | Delivery | Weighted price | Volume |
| --- | --- | --- | --- |
| 2024 | 2025–2026 | 25.19 | 34,529 |
| 2025 | 2026–2027 | 9.19 | 28,236 |

Source: [3][4] CPUC, table 1 in each report.

## 05 The revenue a 100 MW project needs

Assume a 100 MW battery with four hours of usable discharge energy. At an illustrative installed cost of $300/kWh, it costs $120 million. Recovering that investment over 20 years at a 7% real hurdle rate requires an equal annual amount of approximately $11.33 million. Annual operating and sustaining expense of $20/kW adds another $2 million, bringing the annual requirement to about $13.33 million. These figures describe the example rather than an observed plant.

If the owner retains market proceeds of $45/kW-year measured against the entire 100 MW nameplate capacity, those contribute $4.50 million per year. A capacity contract must cover the remaining $8.83 million. Capacity fees are instead based on the assumed paid 90 MW. At 12 paid months, there are 1.08 million paid kW-months, so the required rate is $8.17/kW-month. If paid capacity varies by month, divide the $8.83 million shortfall by the sum of paid kW across all twelve months to obtain the equivalent monthly rate. A fee of $6 leaves a $2.35 million annual shortfall; $9 produces a $0.89 million surplus above the annualized hurdle. Assigning all market receipts to the buyer while leaving the same costs with the owner raises the required full-toll fee to $12.34/kW-month.

### Annual revenue needed for the 100 MW example

Units: USD million per year, pre-tax and in real terms

| Item | Amount |
| --- | --- |
| Annualized capital cost | 11.33 |
| Fixed and sustaining expense | 2.00 |
| Total required revenue | 13.33 |
| Retained market revenue | 4.50 |
| Required capacity proceeds | 8.83 |

Source: [1] Market-revenue reference; Weltin Research, Project sheet.

The equal annual cost approach uses constant purchasing-power dollars. The $8.17 threshold requires equivalent present value over the full 20 years; a short-term agreement secures revenue only for its contracted months. For example, a renewal at $6 per paid kW-month would leave the project about $2.35 million short of the annual hurdle in renewal years if market revenue and paid capacity remain unchanged. The investment screen should model initial contracts and later years separately, discounting net operating cash flow at the assumed 7% real rate against the $120 million upfront investment.

The price can change quickly if two risks move together. At $35/kW-year of retained market revenue and 80 MW of paid capacity, the required capacity-only fee rises to $10.24/kW-month. For a developer, a useful stress test starts with a conservative estimate of paid capacity and renewal assumptions at contract expiry rather than a period of unusually high spot revenue.

### Annualized fee thresholds under two contract structures

Units: USD per paid kW-month; 90 MW paid; 20-year constant real cash flows

![Annualized fee thresholds under two contract structures](assets/chart-03.en.svg)

Source: [1] Market-revenue reference; Weltin Research, Project sheet.

## 06 What to watch

Batteries already make a measurable contribution to California’s evening supply. Rising discharge and declining revenue per kW are compatible: one describes the grid’s use of flexibility, the other the prices earned when competing facilities deliver at similar times. A new site is best assessed using the prices at its own connection, the capacity it can reliably sell and the settlement rights the owner keeps.

The mix of services is also evolving. In the third quarter of 2026, batteries provided about 70% of upward flexible ramping capacity and 29% of downward capacity procured for the group of WEIM balancing areas passing the resource sufficiency evaluation. This product reserves flexibility for deviations from expected conditions and is distinct from frequency regulation. A procurement share identifies what batteries can do; the settlement price, volume awarded and cost of meeting each obligation determine what the service is worth. [5]

A buyer can improve a tender by specifying the months, hours and continuous delivery duration that matter and asking for separate capacity-only and full-dispatch offers. A developer can improve the screen by obtaining hourly local prices, connection limits, qualifying-capacity records and warranty terms before replacing the modeled 90 MW with a supported contract quantity. The annual schedule should distinguish the first contract’s term, renewal rates and months for which capacity is not paid. If market rates fall further, those details will matter at least as much as the next reduction in equipment cost.

## Scope

This report uses public disclosures. Settlement results refer to the CAISO balancing area; broader geographic measures are labeled where used. The annual scenario is pre-tax, unlevered and in constant dollars, with a flat sustaining allowance and no tax credits, residual value or explicit degradation path. The single-cycle margin is a separate illustration and is not added to annual revenue.

## Sources

[1] CAISO Department of Market Monitoring. [2025 Special Report on Battery Storage](https://www.caiso.com/documents/2025-special-report-on-battery-storage-oct-28-2026.pdf). 2026-10-28; 3–4, 7–9, 16, 29–30, 33–34; Figs 2.1, 2.11, 2.24.

[2] CAISO Department of Market Monitoring. [2025 Annual Report on Market Issues and Performance](https://www.caiso.com/documents/2025-annual-report-on-market-issues-and-performance.pdf). 2026-06-26; printed 23, 82–83, 119–120 (PDF 35, 94–95, 131–132); Fig 1.61, Tables 1.7–1.8.

[3] California Public Utilities Commission. [Local Capacity Requirement Reduction Compensation Mechanism, 2025](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/lcr-rcm-2025.pdf). 2025-03-14; p. 1, Table 1; p. 2 staff notes.

[4] California Public Utilities Commission. [Local Capacity Requirement Reduction Compensation Mechanism, 2026](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/2026-lcr-rcm.pdf). 2026-03-17; p. 1, Table 1.

[5] CAISO Department of Market Monitoring. [2026 Third Quarter Report on Market Issues and Performance](https://www.caiso.com/documents/2026-third-quarter-report-on-market-issues-and-performance.pdf#page=154). 2026-11; pp. 141, 154, section 11.2.3; group of WEIM balancing areas passing resource sufficiency evaluation.

## Photo credit

Sig. Chiocciola · [Stanton Battery Energy Storage (SBES) 10-8-2024.jpg](https://commons.wikimedia.org/wiki/File:Stanton_Battery_Energy_Storage_%28SBES%29_10-8-2024.jpg) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。 The Stanton battery energy storage site in California. Proportionally resized and compressed without cropping.
