# Public fast charging in China: operating models and site break-even

Author: Weltin Shao

Data as of December 2026

Keywords: public fast charging · charging service fees · energy per connector · DC charging · station operations · capital recovery

[中文](README.md) · [Download PDF](output/china-public-fast-charging-economics-report-en.pdf) · [Main model](output/china-public-fast-charging.xlsx) · [Additional capacity charges and delivery targets over the operating term (China sheet)](../../output/energy-infrastructure-scenario-supplement.xlsx)

## 01 Public charging capacity

At the end of November 2025, China’s 4.625 million public connectors had 210 GW of rated power. A year later there were 5.341 million and 281 GW. The two published power totals imply an increase of about 34%, faster than connector growth. The National Energy Administration’s published average rose from 45.34 to 52.64 kW per public connector. Counting connectors alone therefore misses part of the expansion in supply. [1][2]

The public count covers both AC and DC equipment. A further 20.725 million private connectors serve a different market. When comparing potential public DC sites, available connectors at nearby competing stations, queues during trading hours and the time vehicles spend in the area are more useful measures of local demand. A shopper who parks for an hour and a driver charging between shifts may respond differently to faster charging, discounts and parking fees.

### Public connector count and rated power

Units: Units by row; AC and DC equipment combined

| Measure | 2025.11 | 2026.11 |
| --- | --- | --- |
| Public connectors (million) | 4.625 | 5.341 |
| Combined rated capacity (GW) | 210 | 281 |
| Rated kW per connector | 45.34 | 52.64 |

Source: [1][2] National Energy Administration, monthly infrastructure statistics.

## 02 What the operator’s accounts measure

TGOOD reported that its TELD network operated about 900,000 public terminals at the end of 2025, including 542,000 DC terminals. It reported about 19.6 billion kWh of charging for the full year. By June 2026 the public network had about 960,000 terminals, including more than 580,000 DC terminals; first-half energy came to about 12.6 billion kWh, up approximately 47% year on year. September’s figures were about 1.02 million public terminals, including about 620,000 DC, and around 20 billion kWh over the first nine months, up more than 45% from the same period in 2025. Terminal counts are closing stocks. The energy figures are network totals: the disclosures do not break out the portions attributable to owned stations, third-party connections or public DC sites. [3][4][8]

Heavy trucks account for part of the network. By September, TGOOD reported more than 6,200 truck charging stations invested in, built and operated on its cumulative measure, with over 91,000 truck terminals. Logistics routes and shift timetables determine where truck demand occurs. A public passenger-car site requires a separate assessment of nearby residents, ride-hailing drivers and occasional visitors. A fleet site calls for dispatch schedules and any minimum-volume commitments. [8]

The contract determines whose earnings are being measured. An owner-operator collects receipts and pays for the site, equipment and upkeep. A joint operator first needs to identify the landlord’s share and which partner owns the equipment. A platform provider earns its contractual settlement fee. TGOOD’s charging-network business reported CNY 1.826 billion of revenue and CNY 30 million of net profit attributable to the listed company’s shareholders in the first half of 2026. Equipment, charging operations, platform services and other activities all contribute to that business. A specific station must be assessed on the amounts it actually earns and pays. [3][4]

### TELD: public terminals and reported energy volumes

Units: Terminals: million; energy: billion kWh

| Period end | Public (approx.) | DC terminals | Energy in period (approx.) |
| --- | --- | --- | --- |
| 2025.12 | 0.90 | ≈ 0.542 | 19.6 (12 months) |
| 2026.06 | 0.96 | > 0.580 | 12.6 (6 months) |
| 2026.09 | 1.02 | ≈ 0.620 | 20.0 (9 months) |

Source: [3][4][8] TGOOD annual summary p. 13, interim report pp. 21, 29 and Q3 report p. 7.

## 03 Where the driver’s payment goes

Shanghai’s development and reform commission reported that in 2024 users of public facilities paid an average of CNY 0.68/kWh for electricity and CNY 0.42/kWh for charging services. The larger part of the combined CNY 1.10 went towards energy. The amount left from the service fee depends on platform charges, who funds discounts and how much electricity is lost between the grid meter and the vehicle. [5]

Qingliu County in Fujian provides a different view: a tariff notice for 12 individual sites, published on 29 September 2026. Beishan Smart Sports Park listed three 120 kW dual-connector DC units, two 7 kW slow chargers and a CNY 0.30/kWh service fee. Songkou Town’s car park listed two of the same DC units, three slow chargers and a CNY 0.35/kWh fee. The notice lists the service fee separately from the electricity charge and directs drivers to the on-site tariff. [6] Shanghai’s historical average and Qingliu’s posted fees help frame a sensitivity test. Actual receipts after discounts must be matched to the electricity bill for the same period.

### Three published service-fee observations

Units: CNY per kWh

| Location | Period and basis | Service fee |
| --- | --- | --- |
| Shanghai | Citywide public average, 2024 | 0.42 |
| Beishan Sports Park | Posted 29 Sep 2026 | 0.30 |
| Songkou Town car park | Posted 29 Sep 2026 | 0.35 |

Source: [5][6] Shanghai DRC and Qingliu Jinyuan Group.

## 04 An eight-connector site

Consider four 120 kW DC cabinets with two connectors sharing each cabinet’s output. The site has eight connectors but only 480 kW of rated power. At 300 kWh delivered per connector per day over 365 days, vehicles receive 876,000 kWh a year. At an assumed grid-to-vehicle efficiency of 96%, the operator must purchase 912,500 kWh.

Suppose electricity is both billed and purchased at CNY 0.72/kWh. The operator pays for each kWh purchased but bills customers only for energy delivered. The difference costs CNY 0.03 per delivered kWh. From the CNY 0.42 service fee, deduct this shortfall, CNY 0.05 for operator-funded promotions and platform charges, and CNY 0.02 for other variable expenses. The remaining CNY 0.32 is available for fixed costs.

Over the year, the site collects CNY 367,920 in service fees and CNY 630,720 in electricity charges. It pays CNY 657,000 for electricity and CNY 61,320 for the other variable costs, leaving CNY 280,320. Subtract CNY 120,000 in rent, CNY 72,000 for fixed maintenance and CNY 48,000 for staffing, insurance and related costs. Annual operating surplus is CNY 40,320. The model sets the demand or capacity charge to zero on the assumption that the site qualifies for the exemption available before 2030 for centralized charging or battery-swapping facilities on a two-part tariff. For shared transformers, landlord-billed electricity and operating years from 2030 onwards, the project requires its own connection terms, applicable charging rules and annual cost budget. [7]

### Annual operating account of the eight-connector station

Units: CNY 10,000 per year

| Item | Amount |
| --- | --- |
| Electricity receipts | 63.072 |
| Service-fee receipts | 36.792 |
| Electricity purchase cost | 65.700 |
| Other variable costs | 6.132 |
| Fixed cash costs | 24.000 |
| Operating surplus | 4.032 |

Source: [5][6][7] Price and policy context; Weltin Research station model.

## 05 Operating break-even and capital recovery

At CNY 0.32 contribution per kWh, covering CNY 240,000 of annual fixed costs takes 750,000 kWh. That is 256.85 kWh per connector per day, or 257 rounded up. At an assumed 30 kWh per session, the target is about 8.6 sessions per connector each day. It corresponds to 17.8% of the energy the site could deliver at rated power throughout the year. Bay occupancy is a separate time-based measurement.

Now assume an upfront outlay of CNY 900,000 and an eight-year operating term. Recovering the original outlay in equal nominal amounts takes an additional CNY 112,500 a year, raising the daily threshold to 378 kWh per connector if no additional demand or capacity charges are incurred throughout the eight years. At 300 kWh the station covers recurring costs but accumulates only CNY 322,560 over eight years, leaving CNY 577,440 unrecovered. If local demand supports only 300 kWh, lower construction costs, a longer lease or lower rent would matter more than gross customer receipts.

An additional demand or capacity charge of R yuan in one operating year increases that year’s daily operating break-even volume per connector by R ÷ (8 connectors × 365 days × CNY 0.32/kWh). The constant daily volume for recovering capital over the eight-year term instead divides eight years of fixed expenses, CNY 900,000 of capex and all additional charges by 8 connectors × 365 days × 8 years × CNY 0.32/kWh. For an illustrative 2027–34 term with three exempt years and CNY 30,000 in added annual charges for the next five years, the extra CNY 150,000 raises the constant threshold to 398 kWh (rounded up). CNY 30,000 is a stress-test assumption; use the applicable rules and bills for the actual years from 2030.

A fee cut to CNY 0.35/kWh reduces unit contribution to CNY 0.25. Operating break-even rises to 329 kWh per connector per day. A rise from 300 to 360 kWh increases sales but yields only CNY 22,800 of annual surplus. Preserving CNY 40,320 requires 384 kWh per day, a 28% increase. A promotion should therefore be judged on the extra contribution it brings, against comparable stations or trading periods without a promotion.

### Daily site-level targets with no additional demand or capacity charge

Units: kWh per connector per day, rounded up; no additional demand charge in eight-year example

![Daily site-level targets with no additional demand or capacity charge](assets/chart-01.en.svg)

Source: [5][6] Pricing context; Weltin Research station model.

## 06 Outlook and operating decisions

National power capacity and network energy sales are rising. The test at a site is whether it can attract repeat business that covers its own costs. An existing operator can place vehicle-metered sales, grid purchases and realized service fees side by side by time of day. Where peak queues coexist with idle off-peak capacity, targeted discounts or fleet reservations are worth testing. Where demand is low throughout the day, additional connectors would simply spread the existing volume across more equipment.

For a proposed site, replace the illustrative lease, grid connection and equipment costs with actual quotes. Test the implied sessions against paid transactions and energy delivered per session at comparable local stations in the same trading hours. At 378 kWh per connector, the eight-connector station must deliver 3,024 kWh a day, or around 101 daily sessions at the assumed 30 kWh/session. That energy is equivalent to about 6.3 hours at its full 480 kW cabinet rating. Hourly delivery in practice depends on vehicles’ acceptance rates, charging curves, shared cabinet output and bay turnover. Even if the daily session target is met, concentrated arrivals may prevent delivery of the required energy. Check those constraints against observed interval data. With no additional demand or capacity charges, the three thresholds answer different questions: 257 kWh for operating break-even, 378 kWh to recover capital on time and 384 kWh to preserve the original surplus after a discount. Below the first threshold, verify demand before adding capacity. Above it but short of the second, revisit the investment or lease. Recalculate the thresholds under the applicable cost scenarios when the term extends beyond the exemption. Once both price and demand hold up, consider additional cabinet power only if interval records confirm a persistent power or queue bottleneck rather than limitations from available bays, vehicle acceptance or site electrical supply.

Three developments deserve attention: whether nearby openings dilute demand, how much of a vehicle’s stop can be spent charging at higher power and whether extra sales persist after a promotion ends. Expansion creates a return only when these conditions translate into repeat orders, reconcilable settlements and enough time to recover the investment.

### At 300 kWh per connector per day, the service fee determines annual surplus

Units: CNY 10,000 per year; labels show service fee per kWh

![At 300 kWh per connector per day, the service fee determines annual surplus](assets/chart-02.en.svg)

Source: [5][6] Price references; Weltin Research fee sensitivity.

## Scope

This report uses public disclosures for mainland China and CNY throughout. The station illustration uses constant annual assumptions on a consistent tax basis. VAT adjustments, financing, income tax, subsidies, residual value and discounting are excluded. Section 5 also varies additional charges for years after the exemption. Replace assumptions about policy eligibility, rent, taxes and major maintenance with project-specific terms.

## Sources

[1] [National Energy Administration, National EV charging infrastructure, November 2025; first paragraph.](https://www.nea.gov.cn/20251223/44812bebc45e4ba6b8f8e918ea86ff13/c.html) 2025-12-23

[2] [National Energy Administration, National EV charging infrastructure, November 2026; first paragraph.](https://www.nea.gov.cn/20261222/a302c83782e64c228c4007fb5c72b821/c.html) 2026-12-22

[3] [Qingdao TGOOD Electric, 2025 Annual Report Summary, pp. 12–13.](https://static.cninfo.com.cn/finalpage/2026-04-09/1225086348.PDF#page=13) 2026-04-09

[4] [Qingdao TGOOD Electric, 2026 Interim Report, pp. 19–21 and 29.](https://static.cninfo.com.cn/finalpage/2026-08-25/1225498964.PDF#page=29) 2026-08-25

[5] [Shanghai Development and Reform Commission, reply to municipal People’s Congress recommendation 0208, section III.](https://fgw.sh.gov.cn/fgw_rddbjy/20250519/6d4e1a06773f4caf8c834ddc32809719.html) 2025-05-19

[6] [Qingliu Jinyuan Urban and Rural Construction Development Group, public charging tariff notice, sections I–III and site schedule, rows 1 and 6.](https://www.fjql.gov.cn/zwgk/gggs/202609/t20260929_2324121.htm) 2026-09-29

[7] [National Development and Reform Commission and National Energy Administration, circular 545 (2023), section I(3), demand/capacity charge.](https://www.ndrc.gov.cn/xxgk/zcfb/tz/202305/t20230517_1355814.html) 2023-05-17

[8] [Qingdao TGOOD Electric, 2026 Third-Quarter Report, p. 7, item 4.](https://static.cninfo.com.cn/finalpage/2026-10-27/1225625589.PDF#page=7) 2026-10-27

## Photo credit

Renek78 · [BYD Flash Charging in Guilin 2.jpg](https://commons.wikimedia.org/wiki/File:BYD_Flash_Charging_in_Guilin_2.jpg) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。 Public charging equipment in Guilin, China. Proportionally resized and compressed without cropping.
