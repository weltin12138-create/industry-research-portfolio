# US home security subscriptions: sizing the market for professional monitoring

Author: Weltin Shao

Data as of December 2026

Keywords: Professional monitoring · Housing stock · Subscriptions · Channel reach · Acquisition cost · Cash payback

[中文](README.md) · [Download PDF](output/us-home-security-subscriptions-report-en.pdf) · [Excel research model](output/us-home-security-subscriptions-model.xlsx)

**Key findings**

- The US had about 134.0m occupied homes in Q3 2026. Owning a camera, installing an alarm and paying for professional monitoring are distinct decisions.

- If 20% of owner households and 8% of renters are willing and eligible, the pool is about 21.25m. It includes existing customers and is not measured adoption or greenfield demand.

- An illustrative territory of 75,000 households yields 1,368 potential wins but, if all require a site visit, first-year gross activations are capped at 1,260. At 1% monthly account churn, upfront cash is recovered in month 17.

Segment US occupied housing by tenure, check product definitions against published tariffs and ADT disclosures, then model local sales, capacity and cohort cash.

## 01 Start with occupied homes; count a paid service

One home may contain several cameras, and its occupants may handle alerts without buying a response service. The purchase unit is one occupied residence, with one paid professional-monitoring subscription selected by the resident. Both professionally fitted and self-installed systems count when the resident pays for professional monitoring. Renter-bought plans count. Hardware, recording-only subscriptions, free trials and building-wide landlord contracts do not.

### Table 1 · US housing stock by occupancy

Unit: thousand units; 2025 comparator revised

| Tenure / status | Q3 2025 | Q3 2026 |
| --- | --- | --- |
| All units | 148,380 | 149,812 |
| Occupied | 133,151 | 133,999 |
| Owner-occupied | 86,970 | 87,749 |
| Renter-occupied | 46,181 | 46,251 |
| Vacant | 15,229 | 15,812 |

Source: [1] Census Bureau, p.4, Table 3. Independent rounding can leave a 1,000-unit residual.

Owners control installation and often the length of use. Renters may face landlord permission, moves and removal costs. Existing equipment is not a current monitoring contract. SimpliSafe lists a \$9.99 monthly recording/self-monitoring plan without professional monitoring, alongside Standard at \$22.99 and Core at \$32.99 with professional monitoring.[4]

### Figure 1 · Occupied base available for household segmentation

Unit: million units; Q3 2026

![Figure 1 · Occupied base available for household segmentation](assets/chart-1-en.svg)

Source: [1] Table 3; reported thousands converted to millions.

## 02 How willingness affects the addressable pool

The housing survey does not ask about alarm subscriptions. Separate owner and renter assumptions describe households that can use a suitable installation channel (including DIY) and would purchase at the evaluated price. Existing subscribers remain in that pool. Winning one from an incumbent is a separate channel question. The scenarios vary these two assumptions, not the Census estimates.[1]

As an external check, Parks Associates reported in October 2025 that 19% of US internet households had professionally monitored systems and 7% paid for nonprofessional services. The 19% covers different vendors, bundles and prices and excludes offline households. The base case below is 15.9% of all occupied homes at a specific \$32.99 offer. The difference does not imply declining category penetration.[5]

### Table 2 · Household-fit scenarios at the same price

Unit: million households; annual fees in USD bn

| Scenario | Owner / renter | Households | Annual fees |
| --- | --- | --- | --- |
| Low | 10% / 3% | 10.16 | 4.02 |
| Base | 20% / 8% | 21.25 | 8.41 |
| High | 30% / 13% | 32.34 | 12.80 |

Source: [1][4] Author scenario. Accounts × \$32.99 × 12 at full-year billing; hardware excluded.

The base pool consists of 17.55m owner households and 3.70m renters. At the modeled price the pool represents \$8.41bn of fees only if every household pays for a full year. No all-vendor US subscriber count matching this definition is supplied by these sources. The figure is not 2026 industry revenue. A lower price could change acceptance; price and fit should ultimately be estimated together.

### Figure 2 · One percentage point of fit has different effects

Unit: thousand households; all other inputs fixed

![Figure 2 · One percentage point of fit has different effects](assets/chart-2-en.svg)

Source: [1] Tenure base × 1%; a sensitivity, not observed net additions.

## 03 What an operator can and cannot validate

ADT served approximately 6.0m security-monitoring subscribers at September 30, 2026. Its US business covers both residential and small business customers, multiple channels and different equipment ownership models. Its accounts do not measure all US households with a subscription. Dividing them by occupied homes would give neither category penetration nor an adequate competitor count.[2]

### Table 3 · A provider’s service, retention and acquisition metrics

Unit: USD m unless otherwise labeled; Sep 30 periods

| ADT metric | Q3 2025 | Q3 2026 |
| --- | --- | --- |
| Monitoring and related service revenue | 1,097.6 | 1,083.8 |
| Installation, product and other revenue | 200.4 | 265.2 |
| End-of-period monthly recurring revenue | 362 | 360 |
| Net cash subscriber acquisition cost | 355 | 355 |
| Trailing 12-month revenue attrition | 13.0% | 13.1% |
| Trailing revenue payback (years) | 2.3 | 2.3 |

Source: [2][3] 10-Q, p.35; presentation, pp.6, 9–11. Prior-year measures include the subsequently divested multifamily business where applicable.

Installation/product revenue rose about \$64.79m while monitoring and related service revenue declined \$13.76m. More professionally installed equipment was sold outright, affecting recognition; divestiture of the multifamily business affected the service comparison. A hardware sale can change current recognized revenue without increasing the home subscription base.[2]

Revenue attrition of 13.1% is revenue-weighted, excluding contracts monitored but not owned and DIY customers; it is not annual subscriber-count churn. The 2.3-year revenue payback uses contractual recurring fees to recover net subscriber acquisition cost, without deducting ongoing service costs. Neither measure can be transferred directly into a different operator’s household cash-payback model.[2][3]

## 04 What one territory can actually serve

Consider a hypothetical service area of 75,000 occupied households. At a local mix of 60% owners and 40% renters and the base-case fit rates of 20% and 8%, 11,400 households qualify, including incumbents. The 40% reach assumption describes a stock of contestable prospects in the initial trial window, not a renewable 4,560 prospects every year. This is not a particular Census locality. Replace it with actual tenure in covered ZIP codes before assigning a sales budget.

### Table 4 · From qualified households to first-year activations

Unit: row units distinguish household stock and first-year flows; all on-site pilot

| Stage | Basis | Result |
| --- | --- | --- |
| Qualified stock (households) | 45,000 × 20% + 30,000 × 8% | 11,400 |
| Contestable stock in window (homes) | 11,400 × 40% | 4,560 |
| Potential first-year wins (homes) | 4,560 × 30% | 1,368 |
| Site installations (first-year slots) | 3 × 2 × 210 | 1,260 |
| All on-site gross activation cap (homes) | min(1,368; 1,260) | 1,260 |

Source: Author assumptions: 40% excludes unreachable/locked-in homes; 30% is first-year wins among initial contestable prospects. All contracts require a site visit in this example.

For an all-on-site channel, three technicians with 210 working days each and two completed jobs per day cap first-year activations at 1,260. Demand could support 108 more. Extra appointments alone cannot increase capacity; only additional completed installations, through better realized scheduling or more technician capacity, could close that 108-account gap. DIY channels need their own conversion, activation and retention data. The figure is neither national obtainable market share nor a renewable annual flow.

### Figure 3 · Sales opportunities compared with installation capacity

Unit: first-year accounts; all-on-site scenario, before churn

![Figure 3 · Sales opportunities compared with installation capacity](assets/chart-3-en.svg)

Source: Author scenario; the lesser of these constraints caps first-year gross activations.

## 05 Cash payback depends on retention and contribution

Suppose equipment costs \$160 per activation, installation labor \$90 and sales/marketing acquisition \$120. Collecting \$70 upfront leaves \$300 of net cash invested. A \$32.99 subscription less \$13 of variable service cost yields \$19.99 per active account-month. The \$120 acquisition expense is only one component of the initial cash requirement.[4]

### Table 5 · Cohort cash under different account churn rates

Unit: USD per initial activation; before fixed overhead, tax and financing

| Monthly account churn | Payback month | 24-month net cash |
| --- | --- | --- |
| 0.5% | 16 | 153.16 |
| 1.0% | 17 | 128.43 |
| 2.0% | 18 | 84.03 |

Source: Author scenario. All accounts pay in month one; churn occurs at month end. Deduct the \$300 upfront outlay from survival-weighted contribution.

Under 1% monthly churn, each initial activation contributes \$19.99 in month one and an expected \$19.99 × 99% in month two, declining thereafter. Cumulative expected contribution first recovers \$300 in month 17. At 1,260 first-year activations in the all-on-site channel, gross upfront investment net of deposits totals \$378,000 across cohorts. Staggered installations mean it is neither day-one cash spend nor 1,260 full years of first-year subscription revenue.

### Figure 4 · Higher churn reduces two-year net cash contribution

Unit: USD per initial activation; 24 months

![Figure 4 · Higher churn reduces two-year net cash contribution](assets/chart-4-en.svg)

Source: Author scenario; monthly surviving share × contribution, less upfront acquisition and installation cash.

Before rollout, verify three records: paid conversion by tenure at the actual offered price, installed appointments that become paying activations, and retention plus service cost at months 3, 6 and 12 by acquisition cohort. Low conversion calls for a product or channel change; a backlog of paid wins calls for capacity. If early sales are healthy but retained contribution is weak, repair cohort economics before expanding the footprint.

## 06 Set acquisition budgets for two price points

Standard and Core list professional monitoring at \$22.99 and \$32.99 per month.[4] To isolate price, assume both incur \$13 monthly variable service cost, require \$300 net upfront cash including \$120 sales acquisition expense, and lose 1% of active accounts at each month end. Actual tier costs, acceptance and churn may differ.

### Table 6 · Price-tier decisions with identical costs and retention

Unit: USD / initial activation; payback in whole months

| Scenario metric | Standard | Core |
| --- | --- | --- |
| Monthly fee | 22.99 | 32.99 |
| Contribution per active month | 9.99 | 19.99 |
| First cash-payback month | 36 | 17 |
| 24-month net cash | −85.89 | 128.43 |
| Maximum sales CAC for 24-month payback | 34.11 | 248.43 |

Source: [4] Posted monthly fees; all remaining inputs are author scenarios. CAC ceiling = 24-month surviving contribution less \$180 other net upfront outlay.

### Figure 5 · Acquisition ceiling for a 24-month payback

Unit: USD / initial activation; same scenario inputs

![Figure 5 · Acquisition ceiling for a 24-month payback](assets/chart-5-en.svg)

Source: Author cohort cash model with month-end churn; not actual provider acquisition spend.

A 24-month objective permits about \$34.11 in sales CAC for Standard versus \$248.43 for Core under the chosen common costs. This does not rule out Standard: stronger paid conversion, a shorter installation path or lower service costs could make it preferable. Verify actual sales CAC, service costs, conversion at offered prices and account churn separately, then tailor budgets by tier and channel.

The workbook also handles zero and extreme churn. Monthly account churn outside 0–100% is invalid and flagged consistently in survival, cohort cash and payback. If positive initial outlay cannot be recovered by surviving contribution in any finite month, it explicitly reports no finite payback rather than zero months.

## Scope and definitions

US household-paid professional security monitoring, in USD. Survey estimates supply housing stock, not adoption or reach. The national pool includes self-installed equipment with paid professional monitoring. Annual fee potential assumes a full year of service; contestable prospects are initial-window stock and the activation ceiling is a first-year gross flow for an all-site-visit channel and cash payback starts with an individual cohort’s activation.

## Sources

[1] [US Census Bureau | Quarterly Residential Vacancies and Homeownership, Q3 2026](https://www.census.gov/housing/hvs/files/qtr326/Q326press.pdf) · 2026-10-28 · Table 3, printed p.4 and footnotes: total housing inventory, occupied, owner and renter units; estimates in thousands; Q3 2025 revised.

[2] [ADT Inc. | Form 10-Q, Sep 30, 2026](https://www.sec.gov/Archives/edgar/data/1703056/000170305626000116/adt-20260930.htm) · 2026-11-03 · MD&A pp. 31–35, Our Business, Key Performance Indicators, Subscribers, Results of Operations. Note 2, Revenue and Receivables.

[3] [ADT Inc. | Third Quarter 2026 Earnings Presentation](https://s201.q4cdn.com/833622905/files/content_files/ADT-Third-Quarter-2026-Earnings-Presentation.pdf) · 2026-11-03 · Slides 6, 9–11; Additional key metrics, Financial & Operating Measures, Net Subscriber Acquisition Cost Calculation. Q3 and trailing twelve months to Sep 30.

[4] [SimpliSafe | Residential monitoring plans (US)](https://support.simplisafe.com/articles/alarm-event-monitoring/what-are-the-service-plan-options?lang=en_US) · Observed 2026-12-28 · Residential plans: Core, Standard, Self-Monitoring w/Camera Recordings and Unmonitored; product support page, no dated price notice.

[5] [Parks Associates | Residential Security Dashboard release](https://www.parksassociates.com/blogs/energy-pr/nineteen-percent-of-us-internet-households-have-professionally-monitored-systems-while-7-pay-for-non-professional-services-like-alerts-and-video-storage) · 2025-10-28 · Survey publisher’s disclosure, opening findings: US internet households. Field dates and owner/renter cross-tabs not supplied in this release.

## Image credit

[McMansions on Charleston Square](https://commons.wikimedia.org/wiki/File:McMansions_on_Charleston_Square.jpg) · Nyttend · [Public domain (author release)](https://commons.wikimedia.org/wiki/File:McMansions_on_Charleston_Square.jpg#Summary) · Scaled to fit; JPEG recompressed and metadata stripped. The used photo retains its original license; no endorsement implied.
