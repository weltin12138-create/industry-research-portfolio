# Shared EV charging in Singapore condominiums: equipment demand, utilization and payback

Author: Weltin Shao

Data as of December 2026

Keywords: Condominiums · Shared charging · AC charge points · Strata management · Utilization · Equipment procurement

[中文](README.md) · [Download PDF](output/singapore-condominium-ev-charging-report-en.pdf) · [Excel research model](output/singapore-condominium-ev-charging-model.xlsx)

**Key findings**

- At end-November 2026, Singapore had 80,323 battery-electric cars, or about 12.4% of the car fleet. The much higher share among newly registered cars cannot predict overnight demand at a particular condo.

- A reference model starting from roughly 266,000 resident households in condos and other apartments yields 2,443 gross point equivalents. After existing service and annual site readiness, about 427 points are serviceable in a year; these are not orders.

- For four sockets sharing 14.8 kW, recovering capital in eight years requires roughly 72 kWh sold per site per day. Occupied parking bays do not establish utilization: reservations, idle time and metered energy answer different questions.

Use LTA vehicle stocks and point classifications to bound a household-demand model; test site cash flow using shared capacity, delivered energy and unit contribution.

## 01 New registrations grow faster than the condo’s relevant fleet

About 63% of new cars registered in the first half of 2026 were electric, versus about 45% in 2025. These shares describe purchase decisions. The Land Transport Authority (LTA) instead counted 80,323 battery-electric cars among 648,481 cars at end-November 2026, or 12.4%. Plug-in hybrids, taxis and commercial vehicles are distinct. A condo committee needs the charging habits of resident drivers, not the national new-registration mix.[1][3]

### Figure 1 · Battery-electric car population

Unit: cars; excludes plug-in hybrids, taxis and tax-exempt vehicles

![Figure 1 · Battery-electric car population](assets/chart-1-en.svg)

Source: [1] LTA M09, p. 1, Cars / Electric.

### Table 1 · Installed points and public accessibility

Unit: points; figures as reported, rounded

| Date | All points | Public access | Private |
| --- | --- | --- | --- |
| Mar 2026 | 30,500 | 12,100 | 18,400 |
| Apr 2026 | 31,400 | 12,300 | 19,100 |
| Aug 2026 | 34,700 | 12,600 | 22,100 |

Source: [2] Dashboard as of 31 August 2026, p. 2. Private use includes condos, fleet premises and landed homes.

The 2030 goal is 60,000 points: 40,000 in public carparks and 20,000 on private premises. That partition is by location. The table classifies access: a publicly accessible mall charger can sit on private property. The 22,100 private-use points in August therefore tell us neither whether the private-premises target has been met nor how many condo orders remain. HDB residents also use a separately procured public-carpark network.[2][4][7]

## 02 Translate household charging demand into equipment units

SingStat counted 1.4871m resident households in 2025. Some 17.9% lived in condominiums and other apartments, versus 77.2% in HDB housing. Multiplying the rounded figures suggests 266,000 resident households in the first group; that is neither parking lots, developments nor enrolled EV customers. Estimate cars mainly charging on site, convert these into daily kWh, then divide by daily throughput per point.[5]

### Table 2 · From household energy to annual serviceable points

Unit: percent, kWh/day and point equivalents; all columns are scenarios

| Input or result | Conservative | Reference | Upside |
| --- | --- | --- | --- |
| Households with a BEV (%) | 4 | 8 | 12 |
| Primarily using on-site charging (%) | 45 | 65 | 80 |
| Daily site energy per active car (kWh) | 5 | 6 | 7 |
| Planning energy per point per day | 30 | 34 | 40 |
| Gross point equivalents | 799 | 2,443 | 4,472 |
| Unserved / ready within year | 30% / 20% | 50% / 35% | 65% / 50% |
| Annual serviceable point equivalents | 48 | 427 | 1,453 |

Source: [5] Household denominator. Other shares and design throughput are Model assumptions, not field measurements.

The reference case assumes about 21,295 households with one BEV each, 65% relying mainly on the estate and 6 kWh delivered on site per active car per day. Roughly 83,050 daily kWh divided by 34 kWh per point yields 2,443 gross equivalents. If half of demand is already served and 35% of the remainder clears governance and site constraints within a year, the incremental flow is 427 points. Multi-car homes and nonresponding tenants alter this calculation.

34 kWh per point per day is design throughput, not actual sales. The four-port site below at 24% utilization sells just 21.312 kWh per port per day on average; 34 kWh would require about 38.3% utilization there. Substituting 21.312 as the divisor gives 3,897 gross and 682 annual serviceable equivalents for the same energy demand, not new paying customers. Decide actual port counts using evening coincidence, refused bookings and waiting time.

A supplier does not sell the entire 427. Contacting 50 distinct estates, quoting on 40%, winning 30% of quotes and fitting four points per win gives 24 points, below a delivery ceiling of 32. At an assumed S\$2,000 per point, equipment-only turnover is S\$48,000, excluding installation, platform fees and electricity sales. Deduplicate renewals and phased additions at the same address.

## 03 Four sockets do not provide four independent power allocations

Take an existing carpark with four 7.4 kW sockets sharing a 14.8 kW site allocation. Annual capacity is 14.8 × 8,760, or 129,648 kWh, not twice that amount from summing all socket ratings. Utilization here is billed energy divided by that site capacity. Occupied bays, plugged-in hours and individual socket ratings measure other things.

### Table 3 · Site economics for four shared AC sockets

Unit: SGD excluding GST; no grant assumed

| Measure | Conservative | Reference | Upside |
| --- | --- | --- | --- |
| Retail / grid price (S\$/kWh) | 0.42 / 0.26 | 0.45 / 0.24 | 0.48 / 0.22 |
| Upfront all-in cost (S\$) | 25,000 | 20,000 | 16,000 |
| Utilization of shared capacity (%) | 12 | 24 | 40 |
| Billed energy per year (kWh) | 15,558 | 31,116 | 51,859 |
| Operating cash per year (S\$) | -526 | 3,350 | 9,787 |
| Simple payback (years) | No payback | 5.97 | 1.63 |
| Utilization for 8-year payback (%) | 35.4 | 20.2 | 13.1 |

Source: Model sheet. Prices, power allocation, costs and utilization are project assumptions.

The reference case collects S\$0.45 per delivered kWh. Paying S\$0.24/0.93 for grid energy after losses and S\$0.02 for transaction costs leaves S\$0.172 in contribution per kWh. On approximately 31,116 billed kWh, annual fixed upkeep of S\$2,000 leaves S\$3,350 in operating cash. S\$20,000 all-in capex recovers in 5.97 years. This is a site operator’s ledger, not an amount to add to the equipment supplier’s S\$48,000 order scenario.

At those prices, roughly 9.0% utilization covers operating costs. An eight-year payback needs 20.2%, equivalent to about 71.7 kWh per site per day or 3.59 sessions of 20 kWh. Between those thresholds the site can meet running costs without earning back capital fast enough.

Suppose a retrofit needs an extra S\$10,000 of common works. This is a quote scenario, not a market price. All-in capex rises from S\$20,000 to S\$30,000; the eight-year hurdle rises to 91.6 kWh/day, or 25.8% utilization. At the same 24% utilization, payback rises from 5.97 to 8.96 years and misses the target. Separate the initial installation bid from additional distribution/common works, and assign costs to the MCST or operator under the actual agreement; extra sockets alone do not lift the shared power cap.

## 04 When to add hardware and when to change operating rules

An estate might see evening queues while selling only 50 kWh per day on average. If fully charged cars occupy bays all night, installing four more sockets may simply create four more blocked bays. Record queue windows, idle minutes after charging, energy per session and refused reservations. Compare booking rules and moving finished cars against expansion. Low average energy also does not rule out a genuine peak bottleneck.

### Figure 2 · Payback at unchanged tariffs and different utilization

Unit: years; S\$20,000 capex and S\$2,000 annual fixed costs

![Figure 2 · Payback at unchanged tariffs and different utilization](assets/chart-2-en.svg)

Source: Sensitivity sheet; prices and efficiency held fixed. Dashed line marks eight years.

A passing driver buys speed; a resident typically needs a charged car by morning. Collect a complete billing cycle of overnight data and reconcile it with residents’ stated use. Near the 71.7 kWh threshold, retest tariff discounts, a new supply contract and extra common works (addcapital in Model). If demand concentrates on a few nights, assess deliverable capacity by time window. Confirm basement connectivity for payment and remote service rather than inferring it from building-wide coverage.[8]

LTA’s common charger grant applies to eligible shared areas in private non-landed residences. The site limit is 1% of residential parking lots, rounded up, through 31 December 2026 or support for 3,500 chargers, whichever occurs first. A 140-lot condo therefore has a ceiling of two grant-eligible chargers; eligibility is not approval for all four sockets. Price the contract with no grant until an offer is confirmed. The next owners’ vote, usage log and firm capacity-upgrade quotation matter more to a site decision than the national 2030 target.[6][7]

## Scope and definitions

Existing shared AC retrofits at non-landed private residences in Singapore, procured by a management corporation (MCST) or charging operator. Excludes HDB public carparks, commercial fast charging, fleets, landed home chargers and statutory provision in new buildings. A point serves one vehicle at a time; site power can be lower than the sum of port ratings. Resident households are a proxy and exclude nonresident-only renters. All price assumptions are in SGD excluding GST, grant, financing and terminal value.

## Sources

[1] [LTA · Motor vehicle population by type of fuel used](https://www.lta.gov.sg/content/dam/ltagov/who_we_are/statistics_and_publications/statistics/pdf/M09-Vehs_by_Fuel_Type.pdf) · snapshot to 2026-11-30 · M09 p. 1, Cars: Electric and total; excludes tax-exempt and RU plates

[2] [LTA · Electric vehicle dashboard](https://file.go.gov.sg/evdashboard.pdf) · data as of 2026-08-31 · p. 2, No. of EV Charging Points, March–August 2026; categories by accessibility; chart labels rounded

[3] [Singapore Public Sector Outcomes Review · Transport](https://www.spor.gov.sg/transport/) · updated 2026-12-22 · Meeting Singapore’s climate goals; August points and 1H26 new registrations

[4] [Ministry of Transport · Deployment of EV Charging Infrastructure in New Towns](https://www.mot.gov.sg/news-resources/newsroom/deployment-of-ev-charging-infrastructure-in-new-towns/) · 2026-05-06; March count · ministerial reply, para. 1; 2030 targets by premises

[5] [SingStat · Resident households, latest data](https://www.singstat.gov.sg/find-data/explore-data-themes/households/resident-households/latest-news-data) · 2025 survey, checked 2026-12-28 · Number of resident households and distribution by dwelling type

[6] [LTA · Charger Grants](https://www.lta.gov.sg/content/ltagov/en/industry_innovations/technologies/electric_vehicles/charger_grants.html) · scheme terms checked 2026-12-28 · ECCG eligibility, co-funded components and application procedure

[7] [Ministry of Transport · Electric vehicles](https://www.mot.gov.sg/what-we-do/green-transport/electric-vehicles/) · checked 2026-12-28 · EVCA safeguards; condo voting; HDB carpark coverage

[8] [MOT · Telecom coverage gaps in private estates](https://www.mot.gov.sg/news-resources/newsroom/addressing-telecommunications-coverage-gaps-in-private-estates-limiting-electric-vehicle-charger-deployment-and-measures-to-address-connectivity-gaps/) · 2026-10-07 · EV operator deployment considerations and in-building coverage

## Image credit

[EV Charging Stations in Singapore 20240929 143136.jpg](https://commons.wikimedia.org/wiki/File:EV_Charging_Stations_in_Singapore_20240929_143136.jpg) · ZKang123 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · Scaled to fit; JPEG recompressed and metadata stripped. The used photo retains its original license; no endorsement implied.
