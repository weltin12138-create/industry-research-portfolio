# Replacing split air conditioners in Singapore homes: installed households, annual demand and bill savings

Weltin Shao · Data as of December 2026

Keywords: Singapore housing · Split air conditioners · Household ownership · Replacement demand · Energy payback · Installation capacity

[PDF](output/singapore-residential-ac-replacement-report-en.pdf) · [Excel](output/singapore-residential-ac-replacement-model.xlsx) · [中文](README.md)

## 01 Findings and scope

**Three findings**

- About 1.22 million Singapore resident households have an air conditioner, if the 2023 survey rate is applied to the 2025 household count. This is a household proxy, not a system count. A separate calculation by dwelling type yields a similar base.
- If 85% of AC-owning households use the regulated split systems in scope and replace their principal system every 12 years, roughly 86,300 household replacement occasions arise per year. The industry demand series includes first purchases; it cannot certify this estimate.
- New multi splits already have a five-tick floor; single splits may be four- or five-tick. At the Q4 2026 regulated household tariff including tax, a reduction of 300 kWh per year saves about SGD 467 over five years. At this usage, a larger upgrade premium will not pay for itself from electricity savings alone within five years.

**Method**　Apply national and dwelling-specific ownership rates to the household base, check annual turnover against an independent industry series, then test the upgrade economics at the household meter. All monetary amounts are in Singapore dollars (SGD).

<!--PAGE-->
## 02 Count households before counting equipment

Singapore had 1.4871 million resident households in 2025, up from 1.4634 million in 2024.<a href="#user-content-ref-1">[1]</a> Two bedroom units can share one outdoor unit or use independent condensers. The household survey records the presence of air conditioning, not the configuration. The scope is regulated single-phase non-ducted splits up to 17.6 kW.<a href="#user-content-ref-10">[10]</a><a href="#user-content-ref-12">[12]</a><a href="#user-content-ref-14">[14]</a> The opportunity is a household decision to replace its principal system. First installs, extra rooms, isolated indoor-head replacements, repairs, hotels, offices and non-resident households fall outside that boundary.<a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a>

**Pooled estimate.** The share of resident households with air conditioning rose from 76.1% in 2012/13 to 79.7% in 2017/18 and 81.9% in 2023. At the 2023 rate, the 2025 household base implies 1.218 million AC-owning households. This is not a fresh 2025 ownership survey. Moving the ownership rate by one percentage point changes the estimate by about 14,900 households.<a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a>

### Ownership and the weight of each dwelling type

Units: %; final column in thousands of households, estimated

| Dwelling | Owned AC, 2023 | Household share, 2025 | AC-owning households |
|---|---:|---:|---:|
| HDB 1–2-room | 32.6 | 7.3 | 35.4 |
| HDB 3-room | 70.4 | 16.6 | 173.8 |
| HDB 4-room | 82.3 | 31.2 | 381.9 |
| HDB 5-room and executive | 89.4 | 22.1 | 293.8 |
| Condos and other apartments | 97.8 | 17.9 | 260.3 |
| Landed properties | 98.5 | 4.7 | 68.8 |
| Other | Not reported | 0.2 | 0.0–3.0 |

Sources: <a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a><a href="#user-content-ref-3">[3]</a>. Totals use unrounded intermediate values. Other is bounded by zero to full ownership.

Weighting by dwelling type gives 1.214–1.217 million households, about 900–3,900 below the pooled estimate. Both approaches share the ownership survey; they are not independent samples. Four-room HDB flats have lower ownership than condos but, with their larger base, account for roughly 121,500 more AC-owning households. Equipment age within a large housing category is more useful to installers than the ownership-rate ranking alone.

<!--PAGE-->
## 03 Test annual turnover against the industry series

The household survey does not supply the in-scope split-system share or a distribution of equipment ages. This model assigns one principal replacement occasion per qualifying household per cycle: AC-owning households × share using splits ÷ years per replacement. The formula annualises a stock with dispersed ages and reasonably steady turnover. It is not a quarterly forecast. Housing estates built at similar times may have concentrated replacement years.<a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a>

### Three turnover scenarios

Units: %, years and thousands of household-events per year. Share and cycle are assumptions.

| Scenario | In-scope split households among AC owners | Cycle | Annual replacement occasions |
|---|---:|---:|---:|
| Slower turnover | 75% | 15 years | 60.9 |
| Reference | 85% | 12 years | 86.3 |
| Fast-turnover stress test | 95% | 9 years | 128.6 |

Sources: <a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a> household inputs; <a href="#user-content-ref-4">[4]</a> broad context for testing equipment lives. Replace both assumptions in the workbook.

Singapore's greenhouse gas inventory models stationary air conditioning over 7–15 years, across domestic AC, variable refrigerant flow systems and chillers.<a href="#user-content-ref-4">[4]</a> It does not say the typical household replaces a room AC after 12 years. Extending the reference cycle from 12 to 15 years while holding the split share unchanged cuts the estimate from 86,300 to 69,000 household-events.

### Room AC demand as a scale check

Units: thousands of units; includes first purchases and replacements

![Singapore demand for single- and multi-split room ACs](assets/chart-1-en.svg)

Source: <a href="#user-content-ref-5">[5]</a> JRAIA June 2025, Table 2, Singapore row. Series ends in 2024. The indexed primary row was checked; its original URL currently redirects to the temporary site. Rounded 2022 components differ from the published total by 1,000 units.

JRAIA estimates 2024 Singapore room AC demand at 105,000 units: 35,000 single splits and 70,000 multi splits.<a href="#user-content-ref-5">[5]</a> Do not multiply the multi-split count by the number of connected rooms. Even at one system per occasion, a flat market at its 2024 size could not absorb the fast case without exceeding all demand. At 82% of the historical gross series, the reference scenario is a scale comparison, not a measured replacement share: year, buyer coverage and initial purchases differ. No separate public total of household replacements was verified.

<!--PAGE-->
## 04 From national replacement occasions to jobs a team can deliver

An installed base is not an order book. Since 1 April 2025, regulated new single splits must meet at least four ticks and multi splits five; previously supplied stock had a one-year exemption.<a href="#user-content-ref-10">[10]</a><a href="#user-content-ref-12">[12]</a><a href="#user-content-ref-14">[14]</a> After allowing for reach, separate multi splits (five ticks required) from single splits (four or five). Selling more jobs than a team can install does not increase completed orders.

### An illustrative operator, not a measured market share

Unit: household jobs per year. All operating parameters are scenarios.

| Level | Boundary | Reference result |
|---|---|---:|
| All household split replacements (TAM) | No first installs or system extensions | 86,270 |
| Serviceable five-tick jobs (SAM) | 80% reachable; 60% of these multi split (all five ticks); 50% of remaining single splits choose five | 55,213 |
| Jobs won before capacity cap | Assume 2% share of serviceable market | 1,104 |
| Installation capacity | 2 crews × 1 job/day × 220 field days × 75% net booked | 330 |
| Executable jobs (SOM) | Lower of demand won and capacity | 330 |

Source: author scenarios, workbook Market. Let m be the multi-split share within covered replacement jobs, and q the five-tick share within covered single splits. SAM = TAM × reach × [m + (1−m)q]. Both shares are assumptions, not derived from industry units. Levels overlap; do not add them.

Teams can replace assumptions with site visits recording the reason for the call, complete-system replacement versus repair, dwelling type, quoted scope, acceptance and crew hours per job. With demand in hand, capacity limits this example to 330 jobs. If there are fewer than 330 orders, qualified enquiries deserve attention before another crew is hired. About 0.60% of SAM fills capacity; 2% is a market-share assumption, not lead conversion. With q at 50%, moving m from 30% to 90% gives 44,900–65,600 SAM jobs. Actual enquiries determine which scenario is useful.

**Contract values need observed prices.** In a 2024 survey of Singapore retailers and online stores, single splits at or below 10,000 Btu/h ranged from SGD 800 to 1,674.<a href="#user-content-ref-8">[8]</a> The survey predates the 2025 rules. This is neither a current installed-price average nor a multi-split quote. To estimate spend, separate hardware, removal, installation, pipework and service cover. Price completed jobs by system configuration; do not equate household spend with a distributor's net revenue.

<!--PAGE-->
## 05 What energy savings can justify

When replacement is already due, compare the difference between two installed quotes for compliant systems providing the same cooling service. Single splits can compare four and five ticks. For multi splits, compare annual kWh between two compliant five-tick configurations; five ticks alone are not an upgrade. The whole new-system cost is not the premium. Singapore's Q4 2026 regulated residential tariff was SGD 0.3116/kWh including GST. Retail-contract households should use the marginal rate on their own bill. Holding a quarterly tariff fixed for five years is a stress test, not a tariff forecast.<a href="#user-content-ref-6">[6]</a><a href="#user-content-ref-11">[11]</a>

### Simple payback at three levels of annual electricity savings

Units: SGD unless indicated; the assumed incremental quote is SGD 300, not a price difference between real models

| Assumed annual saving | Annual bill reduction | Simple payback (years) | Maximum five-year premium |
|---|---:|---:|---:|
| 150 kWh | 46.74 | 6.42 | 233.70 |
| 300 kWh | 93.48 | 3.21 | 467.40 |
| 500 kWh | 155.80 | 1.93 | 779.00 |

Sources: <a href="#user-content-ref-6">[6]</a><a href="#user-content-ref-7">[7]</a><a href="#user-content-ref-11">[11]</a>. The energy differences are sensitivity inputs; a tick rating alone does not deliver them.

![Maximum upgrade premium recoverable from five years of assumed electricity savings](assets/chart-2-en.svg)

Source: calculation above. Constant tariff; no discounting or maintenance difference.

A SGD 300 premium needs annual savings of about 193 kWh to break even in five years. Compare the annual kWh of matched quotes before applying the household's tariff. The NEA air-conditioner label assumes eight hours of operation and 16 hours on standby per day.<a href="#user-content-ref-7">[7]</a> A weekend-only user should not assume the full label difference translates into bill savings. For a still-working system, early replacement is a separate decision: compare buying now to buying later, accounting for remaining life, repairs and actual electricity use.

<!--PAGE-->
## 06 Procurement, missing observations and model updates

**Compare like with like.** Vouchers cover five-tick air conditioners among eligible goods at participating retailers.<a href="#user-content-ref-9">[9]</a><a href="#user-content-ref-13">[13]</a> Citizens or permanent residents registered and residing in HDB flats, and citizens registered and residing in private homes, qualify. One set of up to SGD 400 (300 + 100) is shared per registered address until 31 December 2027. The model uses cash prices: if both quotes qualify, the same voucher does not reduce their price difference. Where only one qualifies and there is no better use, deduct only the incremental available amount. Eligibility does not prove voucher balances or incremental sales.

**Separate replacement from additions.** At enquiry, distinguish a first installation, a new room, a head-only repair and a full replacement. For procurement, collect installation cohorts and recent completed replacements. For an expenditure model, obtain installed prices for matched capacities and indoor-head configurations. For energy savings, verify hours, thermostat settings and metered usage. Household ownership and the industry series bound the scale; they do not establish any brand's next-year sales.

**Scope and limitations.** A resident household is defined by a Singapore citizen or permanent resident household reference person. Source periods are retained. Household ownership, the split fraction, turnover cycle, channel reach, five-tick choice and crew capacity serve distinct purposes. Scenario endpoints are not confidence intervals. Dwelling checks retain unrounded intermediate calculations, but the official input percentages are themselves rounded. Update the workbook when tariff, usage, installation capacity or scheme terms change.

## Sources

<a name="user-content-ref-1"></a>

[1] [SingStat · Resident Households](https://www.singstat.gov.sg/find-data/explore-data-themes/households/resident-households/latest-news-data). 2025; 2024 comparator. Household counts, thousands.

<a name="user-content-ref-2"></a>

[2] [SingStat · Household Expenditure Survey 2023](https://www.singstat.gov.sg/files/a8aac6d0-0250-4804-bfb0-3712695cdf24.pdf#page=78). 2012/13, 2017/18, 2023. Charts 5.6, 5.8; print pp. 67, 69.

<a name="user-content-ref-3"></a>

[3] [SingStat · General Household Survey 2025](https://www.singstat.gov.sg/files/29bce4c5-9d5d-4833-acb9-3ba8742f5adb.pdf#page=1). 2025. Dwelling-type distribution, p. 1.

<a name="user-content-ref-4"></a>

[4] [Singapore National Inventory Document 2024](https://unfccc.int/sites/default/files/resource/Singapore%20NID%202024.pdf#page=59). 2024. Table 112, print p. 115.

<a name="user-content-ref-5"></a>

[5] [JRAIA · Estimates of world AC demand by country](https://www.jraia.or.jp/statistic/250620_World_AC_Demand_2025_j_ver3%28final%29.pdf#page=5). June 2025; demand 2022–24. Room AC table, print p. 4; original association site may redirect temporarily.

<a name="user-content-ref-6"></a>

[6] [EMA · Buying at Regulated Tariff](https://www.ema.gov.sg/consumer-information/electricity/buying-electricity/buying-at-regulated-tariff). Q4 2026. Regulated tariff with and without GST.

<a name="user-content-ref-7"></a>

[7] [NEA · The Energy Label](https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/household-sector/the-energy-label). available December 2026. Label assumptions: annual use and standby.

<a name="user-content-ref-8"></a>

[8] [IIEC for U4E · Retailer Survey of High-Efficiency Room Air Conditioner Models in Singapore](https://united4efficiency.org/wp-content/uploads/2025/03/Singapore-Retailer-Survey-Report-Final.pdf#page=17). October 2024. Retailer and online survey, fig. 2-11, print p. 12.

<a name="user-content-ref-9"></a>

[9] [NEA/PUB · Enhanced Climate Friendly Households Programme](https://www.climate-friendly-households.gov.sg/where-to-spend/products/). 13 July 2026 update. Five-tick air conditioners eligible.

<a name="user-content-ref-10"></a>

[10] [NEA · Minimum Energy Performance Standards](https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/household-sector/minimum-energy-performance-standards). available December 2026. Household AC / split systems.

<a name="user-content-ref-11"></a>

[11] [SP Group · Electricity tariff revision](https://www.spgroup.com.sg/about-us/media-resources/news-and-media-releases/Electricity-Tariff-Revision-for-the-Period-1-October-to-31-December-2026). 30 September 2026. Q4 2026 tariff revision.

<a name="user-content-ref-12"></a>

[12] [NEA · Enhancing Energy Efficiency Requirements of Home Appliances](https://www.nea.gov.sg/media/news/news/index/enhancing-energy-efficiency-requirements-of-home-appliances). 2 March 2023; effective April 2025. Annex, Table 1: April 2025 single four ticks and multi five ticks; one-year stock exemption.

<a name="user-content-ref-13"></a>

[13] [NEA/PUB · Climate Voucher Terms and Conditions](https://www.climate-friendly-households.gov.sg/about/terms-cv/). 15 July 2026 update. Clauses 1–6 and registered address footnote.

<a name="user-content-ref-14"></a>

[14] [NEA · Revised MEPS circular](https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/circulars/circular-requirements-for-regulated-goods-under-the-energy-conservation-act-%28eca%291-with-effect-from-1st-april-2025.pdf#page=5). Effective 1 April 2025. Revised MEPS effective 1 April 2025.

Cover photograph: [Aaaatu, External units of air conditioners in Singapore](https://commons.wikimedia.org/wiki/File:External_units_of_air_conditioners_in_Singapore.jpg), 1 February 2024. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Resized and recompressed; cropped in the cover layout. The adapted photograph retains the original licence and illustrates equipment only.

## Photo credit

[External units of air conditioners in Singapore.jpg](<https://commons.wikimedia.org/wiki/File:External_units_of_air_conditioners_in_Singapore.jpg>) · Aaaatu · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Air-conditioning outdoor units in Singapore, photographed in 2024 for illustration. Scaled and JPEG recompressed; cover display cropped. Adapted photo remains CC BY-SA 4.0. No endorsement.
