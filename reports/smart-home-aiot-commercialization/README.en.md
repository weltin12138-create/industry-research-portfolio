# Commercialization of Smart Home and AIoT Ecosystems

Weltin Shao　｜　Data as of December 2026

Keywords: smart home, AIoT, Matter, device interoperability, cloud services, lifecycle cost

[中文](README.md) · [Download PDF](output/smart-home-aiot-commercialization-report-en.pdf) · [Main model Excel](output/smart_home_aiot_commercialization_evidence.xlsx) · [Supplemental calculations: shared platform economics and business gross profit](../../output/smart_home_aiot_commercialization_review_supplement.xlsx) · [Source log](source_log.csv)

## 01　Consumer Demand and Device Ecosystems

Connected household devices have expanded from smart speakers, lighting and plugs to climate control, cleaning, environmental monitoring and other appliances. Devices work together through communication protocols and control platforms, allowing consumers to use multiple products within a home. As connected devices proliferate, competition is expanding into initial setup, cross-device automation, sustained use and after-sales service.

Overall consumer demand and growth in specific smart product categories follow different patterns. China's National Bureau of Statistics reports RMB 990.6 billion of retail sales of household appliances and audiovisual equipment by above-designated-size entities in January–November 2026, down 3.7% year on year. November sales reached RMB 97.9 billion, up 1.3%. These statistics cover general appliances and audiovisual equipment, with nominal growth calculated on the comparable statistical scope. They establish the broader consumer environment for smart home products.[\[1\]](#user-content-ref-1)

**Exhibit 01    Development of Xiaomi's AIoT connection and user metrics｜2026Q3 company-reported YoY; Unit: %**

![Growth in Xiaomi AIoT connections and users](assets/xiaomi-ecosystem.en.svg)

Sources: [\[2\]](#user-content-ref-2)[\[3\]](#user-content-ref-3) Xiaomi Q3 presentation p. 19 and results announcement p. 5. Connected devices and multi-device users excluded smartphones, tablets and laptops before 2026; since 2026, they exclude smartphones and tablets.

**Exhibit 02    Xiaomi AIoT platform coverage and usage measures｜Company disclosures for third quarters; Unit: million devices, million users, %**

| Metric | 2025Q3 | 2026Q3 | Reported YoY |
| --- | ---: | ---: | ---: |
| Connected IoT devices (period-end) | 1,035.5 | 1,203.5 | 16.2% |
| Users with at least five connected devices (period-end) | 21.6 | 25.6 | 18.7% |
| Xiaomi Home App MAU (last month of quarter) | 114.6 | 124.1 | 8.3% |
| Xiaomi AI Assistant MAU (last month of quarter) | 153.4 | 175.9 | 14.7% |

Sources: [\[2\]](#user-content-ref-2)[\[3\]](#user-content-ref-3) Xiaomi Q3 presentation p. 19 and results announcement p. 5; year-on-year growth uses company-reported percentages (displayed volumes are rounded).

Xiaomi's public metrics illustrate the reach of consumer device ecosystems. At the end of September 2026, approximately 1.204 billion devices were connected and 25.6 million users had connected at least five devices; the Xiaomi Home app had 124.1 million monthly active users in September. Xiaomi changed the device-count scope for the first two indicators in 2026 to include laptops, so changes between the historical and current figures also reflect this reporting change. Xiaomi Home and Xiaomi AI Assistant represent distinct applications and access points, with potentially overlapping users. To assess whether the same users continue to purchase multiple products, order and activation records need to establish actual additional purchases and device use over a comparable period.

The smart home sector offers two main commercial opportunities. First, system-wide automation can provide further value from existing consumer devices and encourage households to add or replace products. Second, device brands can deliver connectivity, control, maintenance and cloud services on an ongoing basis, expanding their revenue sources. Commercial value ultimately depends on delivery quality, actual purchases, integration costs across ecosystems, and services required over the device lifecycle.

## 02　Device Interoperability and Product Architecture

Smart home products commonly involve end devices, home networks, controllers, mobile applications and optional cloud services. Sensors and actuators sense conditions, perform computations and execute actions, while home controllers coordinate devices based on rules or user commands. Devices working together require coordinated connectivity, control instructions, state feedback and permission management.

**Exhibit 03    Key layers from device connection to smart home control｜Author's industry framework**

| Layer | Key function | Customer and product verification |
| --- | --- | --- |
| End device | Sensors, microcontrollers, actuators | Basic functionality, response time and safe state |
| Home network | Wi-Fi, Thread and other connectivity | Coverage, reconnection, power and network changes |
| Controller and gateway | Onboarding, rule execution, bridging older devices | Completed setup, compatibility, offline operation |
| Platform and application | User authorization, device display, automation management | Multi-admin permissions, consistent state and removal process |
| Cloud services | Remote access, backup, selected intelligent analytics | Usage, response, ongoing service costs and data protection |

Source: Author’s analytical framework (Exhibit 03).

Matter is a smart home interoperability protocol developed by the Connectivity Standards Alliance (CSA). It defines common interactions for supported device types, enabling compatible controllers to read device capabilities and state and issue corresponding commands. CSA describes Matter as a local connectivity technology: remote access to Matter-only devices still requires appropriate infrastructure such as an internet-connected controller at home. Legacy devices using protocols such as Zigbee can expose supported functions to Matter via bridges. Consumers still need to verify the control platforms, device types, features and versions involved.[\[4\]](#user-content-ref-4)

**Exhibit 04    Main enhancements in Matter 1.6｜CSA specification published June 17, 2026**

| Capability | Main mechanism in the public specification | Business and verification relevance |
| --- | --- | --- |
| NFC commissioning | Bidirectional near-field communication allows commissioning exchange before a device is fully powered | Simplifies onboarding for installed switches, lights and similar products |
| Joint Fabric | Multiple user-authorized controllers jointly administer one Matter network | Verify permissions, revocation and consistent state across ecosystems |
| Thermostat suggestions | Controllers submit time-bound preset suggestions; device evaluates user preferences and state | Coordinates requests from multiple sources |
| Partitioned certificate revocation | Smaller revocation information partitions updated independently | Supports scalable updates as certified device counts rise |

Sources: [\[5\]](#user-content-ref-5) CSA Matter 1.6 release announcement.

Matter 1.6, released in June 2026, focused on device commissioning, multi-platform collaboration and communication of device capabilities and operational state, without adding new device categories. For example, authorized controllers can jointly administer a network, and thermostats can evaluate time-bound suggestions against current preferences and context. Common interfaces for device functions and state can simplify integration of the same product across home control platforms. Timing of new feature availability depends on each platform's software upgrades, validation and product development.

**Exhibit 05    Public evidence of cross-platform consumer device connectivity｜Certification records and manufacturer specifications**

| Product | Date and published version | Connectivity or integration |
| --- | --- | --- |
| SONOFF Smart Plug | 2026-09-15; Matter 1.5; CSA264UOMAT55696-24 | Wi-Fi, Bluetooth; certified end product |
| Morelinks H1MLH10 thermostat | 2026-12-15; Matter 1.5; CSA2667IMAT57454-24 | Thread, Bluetooth; certified end product, functions depend on connected HVAC equipment |
| Aqara Hub M3 | Manufacturer product specifications accessed at research cutoff | Supports up to 127 Thread/Zigbee devices and Matter bridging; some away-from-home notifications require internet |

Sources: [\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8) CSA certification records for two end devices and Aqara US official product information.

Although Matter 1.6 was released in June, public certification records for the SONOFF plug and Morelinks thermostat later in the year still show Matter 1.5. This illustrates the implementation timeline between publication of a new specification and actual product adoption. Aqara Hub M3 connects supported devices through a multi-protocol gateway; the manufacturer reports support for up to 127 Thread/Zigbee devices and local automations, while cloud push notifications still require internet access. Household performance depends on devices, networking, bridging and user configuration.

Manufacturers seeking sales across platforms can assess the same device's commissioning success rate, initial setup time, consistent state between control platforms, offline operation of basic functions and stability following firmware updates. Standardizing test scenarios allows them to determine whether improved compatibility reduces duplicated engineering, returns and technical support labor, and expands actual product sales.

## 03　Xiaomi: Device Coverage and Hardware Economics

Xiaomi integrates consumer devices, the Xiaomi Home app and AI Assistant into its consumer AIoT ecosystem. It reports IoT and lifestyle products as a revenue category in its smartphone × AIoT segment, including appliances, tablets, laptops, wearables, TVs and other consumer products. The category's financial results provide evidence on multi-category hardware demand and costs; particular smart home models require individual accounting.

**Exhibit 06    Xiaomi IoT and lifestyle products and internet services｜Public financial segment notes; Unit: RMB million, %**

| Metric | 2025Q3 | 2026Q3 | 2025 Jan–Sep | 2026 Jan–Sep |
| --- | ---: | ---: | ---: | ---: |
| IoT and lifestyle revenue | 27,552.155 | 27,153.274 | 98,603.542 | 83,112.434 |
| IoT and lifestyle cost of sales | 20,957.026 | 21,263.171 | 75,132.003 | 64,734.477 |
| IoT and lifestyle gross profit | 6,595.129 | 5,890.103 | 23,471.539 | 18,377.957 |
| IoT and lifestyle gross margin (calculated) | 23.94% | 21.69% | 23.80% | 22.11% |
| Internet services revenue | 9,380.464 | 9,450.235 | 27,554.308 | 27,962.244 |
| Internet services gross profit | 7,210.632 | 6,972.399 | 21,048.241 | 21,120.714 |

Sources: [\[3\]](#user-content-ref-3) Xiaomi Q3 2026 results announcement pp. 9–13 and financial segment notes pp. 37–39. Original RMB thousand amounts converted to RMB million; margins calculated from original amounts.

Xiaomi's Q3 IoT and lifestyle revenue fell by approximately RMB 399 million year on year, while cost of sales increased by approximately RMB 306 million. Gross profit declined by around RMB 705 million and gross margin fell from 23.94% to 21.69%. The company explained that lower revenue from some lifestyle products was partially offset by increases from laptops, smart large home appliances and overseas tablet sales; key component prices and changes in product mix affected margins. Revenue for the first nine months was approximately RMB 83.112 billion, down RMB 15.491 billion from the prior period, while gross profit fell from around RMB 23.472 billion to RMB 18.378 billion.

These operating developments differ in direction from growth in device connections and app activity. For ecosystem brands, connections and active interfaces can create more opportunities to reach consumers, while actual earnings depend on product sales, prices, costs and mix. Analysis of ecosystem expansion therefore requires sales and activation figures within comparable product categories, matched to customers' additional purchases and the gross profit of specific models.

In internet services, nine-month revenue increased from approximately RMB 27.554 billion to RMB 27.962 billion and gross profit reached approximately RMB 21.121 billion. In Q3, revenue rose slightly while gross profit edged down. The category includes advertising and several other internet services; the company attributed Q3 revenue growth primarily to performance-based advertising. Assessing the specific contribution of smart home remote access, storage and automation requires related service contracts, billing records and revenue and cost classifications. Overall internet services provide a broader commercial context.[\[3\]](#user-content-ref-3)

## 04　Tuya: Platform Revenue and Delivery Economics

Tuya provides cloud connectivity, device software, developer tools and other services to brands, OEMs and developers, and supplies finished smart devices. From 2026, it adopted the revenue category names AI application & others and Smart home & robot product, reflecting developments in its former SaaS and others and smart solution businesses, while retaining the PaaS (platform-as-a-service) category. The following comparative figures use the classifications in the same company announcement.[\[19\]](#user-content-ref-19)

**Exhibit 07    Revenue and margins of Tuya's three business categories｜2025Q3 vs. 2026Q3, company-reported rounded values; Unit: USD million, %**

![Tuya revenue and gross margin by business category](assets/tuya-business-mix.en.svg)

Sources: [\[9\]](#user-content-ref-9) Tuya Q3 2026 results, p. 5. Revenue and margins are published rounded values; sums of category revenues may differ from consolidated figures because of rounding.

In Q3, PaaS revenue increased 18.3% from USD 59.2 million to USD 70.1 million, while gross margin fell from 48.8% to 45.7%. AI application & others revenue rose from USD 11.5 million to USD 13.6 million and gross margin increased from 70.8% to 75.7%; the company primarily attributed the revenue increase to cloud services. Smart home & robot product revenue increased from USD 11.8 million to USD 15.0 million while its gross margin decreased from 23.8% to 19.3%. Multiplying the disclosed, rounded revenues and margins yields approximate quarterly gross profit increases of USD 3.1461 million for PaaS, USD 2.1532 million for AI application & others, and USD 86,600 for smart home & robot products. The last category added USD 3.2 million of revenue but only about USD 86,600 of gross profit: 2.7% is the ratio of those increments, not the current-period gross margin or operating profit. The rounded Exhibit 07 inputs need not reconcile to unrounded consolidated totals. See H2 in the supplementary workbook.

**Exhibit 08    Tuya consolidated revenue, profitability and operating cash flow｜Public consolidated financial statements; Unit: USD thousand, USD million, %**

| Metric | 2025Q3 | 2026Q3 |
| --- | ---: | ---: |
| Revenue (USD thousand) | 82,487 | 98,613 |
| Cost of revenue (USD thousand) | 42,685 | 53,415 |
| Gross profit (USD thousand) | 39,802 | 45,198 |
| Gross margin (reported) | 48.3% | 45.8% |
| R&D (USD thousand) | 22,775 | 24,975 |
| Selling and marketing (USD thousand) | 7,993 | 9,342 |
| General and administrative (USD thousand) | 8,474 | 5,258 |
| Other operating income, net (USD thousand) | 3,237 | 3,265 |
| Operating profit (USD thousand) | 3,797 | 8,888 |
| Net operating cash flow (USD million) | 30.0 | 12.7 |

Sources: [\[9\]](#user-content-ref-9) Tuya Q3 2026 announcement pp. 3–7 and 14, unaudited consolidated financial information.

Consolidated revenue increased by USD 16.126 million and gross profit increased by USD 5.396 million. R&D and selling and marketing costs increased by USD 2.200 million and USD 1.349 million, respectively, while general and administrative expenses decreased by USD 3.216 million and other net operating income increased by USD 0.028 million. Operating profit thus increased by USD 5.091 million. The company attributed lower general and administrative expenses largely to lower share-based compensation; its non-GAAP operating margin fell from 10.8% to 9.5%. These changes show how accounting expense composition and business gross profit jointly affect operating profitability. Net operating cash inflow declined from USD 30.0 million to USD 12.7 million, with management attributing the period's cash generation mainly to ordinary-course working capital changes. Customer collections, advances and procurement timing warrant separate verification.[\[9\]](#user-content-ref-9)

**Exhibit 09    Tuya customer mix and revenue expansion among existing customers｜Company disclosures; Unit: customers, %**

| Business metric | Earlier period | Later period |
| --- | ---: | ---: |
| Premium PaaS customers (trailing 12 months through 2025Q3/2026Q3) | 280 | 331 |
| Premium customer share of quarterly PaaS revenue | 88.0% | 89.6% |
| Trailing-12-month existing customer revenue expansion rate (year-end 2024/2025) | 122% | 102% |

Sources: [\[9\]](#user-content-ref-9)[\[10\]](#user-content-ref-10) Q3 2026 announcement p. 4; FY2025 Form 20-F p. 120. Premium customers are business customers contributing more than USD 100,000 in PaaS revenue over the preceding 12 months; the last row refers to different dates than the first two.

Premium customers increased from 280 to 331, and their share of quarterly PaaS revenue rose from approximately 88.0% to 89.6%. Meanwhile, Tuya's FY2025 annual report disclosed that its trailing-12-month dollar-based net expansion rate (DBNER) for PaaS fell from 122% at year-end 2024 to 102% at year-end 2025. This metric compares revenue in the following 12 months with revenue earned from the same group of business customers who placed orders in the preceding 12 months, incorporating expanded, reduced and discontinued purchases. A rate of 102% indicates total revenue from the existing group grew approximately 2%. It reflects business customers' purchasing activity; consumer device retention and usage require other data. The Q3 2026 announcement did not provide a newer DBNER value.

**Exhibit 10    Revenue recognition in Tuya's PaaS and other businesses｜FY2025 report Note 2(r); Unit: USD thousand**

| Metric | 2023 | 2024 | 2025 |
| --- | ---: | ---: | ---: |
| PaaS revenue | 167,694 | 217,069 | 231,209 |
| Of which revenue recognized from connectivity and basic IoT services | 1,237 | 968 | 1,119 |
| Former smart solution revenue | 26,517 | 41,965 | 45,702 |
| Former SaaS and others revenue | 35,779 | 39,583 | 44,880 |
| Total group revenue | 229,990 | 298,617 | 321,791 |

Sources: [\[10\]](#user-content-ref-10) Tuya FY2025 Form 20-F, Note 2(r), F-20–21. Categories use the annual report's original names; connectivity and basic services are part of PaaS.

Tuya identifies two distinct performance obligations within PaaS: products with edge capabilities, application development and device optimization solutions, and cloud connectivity and basic IoT services. Revenue relating to products is recognized when accepted by customers. Revenue allocated to connectivity and basic IoT services is recognized over time from end-user activation through the expected product lifecycle. PaaS revenue in 2025 reached USD 231.209 million, including USD 1.119 million recognized from connectivity and basic IoT services, approximately 0.48%. Tuya also recognizes industry SaaS, customized software development, cloud storage, object detection and other value-added services under their respective contracts. Platform revenue thus includes product-related orders, ongoing performance obligations and other services; an entirely subscription-based model for all PaaS revenue would obscure the actual business scope.

At year-end 2025 the company reported USD 10.084 million of transaction price allocated to remaining performance obligations, USD 9.732 million as current deferred revenue and USD 0.352 million as non-current deferred revenue. The latter was expected to be recognized over 18–60 months. This disclosure applies the practical expedient for contracts of one year or less. Platform firms therefore need to verify not only new orders and gross profit, but outstanding services related to collections, actual service costs and lifetime obligations.[\[10\]](#user-content-ref-10)

## 05　Service Value and Long-Term Security Responsibilities

Smart home commercialization involves both initial purchases and functions used throughout the device lifetime. Firms offering optional paid services can provide additional remote access, cloud backup and intelligent analytics on top of basic local functions. Home Assistant's core software is free and open source, enabling users to deploy and operate their own home automations. Optional Home Assistant Link has a published price of USD 6.50 per month or USD 65 per year, excluding taxes; it provides a 31-day free trial and remote access, selected voice services and backups. The provider states that local home systems continue to operate after cancellation. This is a published service offer, while actual revenue and profitability depend on paying-customer bills and service costs.[\[11\]](#user-content-ref-11)[\[12\]](#user-content-ref-12)

The value of connected-device services can also be evaluated through actual energy savings or other consumer outcomes. The US EPA's ENERGY STAR smart thermostat criteria require basic temperature control without a network connection, energy feedback and user override capability, alongside an assessment of reduced HVAC operating time using annual data from real households.

**Exhibit 11    Selected ENERGY STAR smart thermostat criteria｜US EPA public qualification criteria; Unit: W, minutes, %**

| Metric | Requirement |
| --- | ---: |
| Average network standby power | ≤3.0 W |
| Time to enter network standby after user interaction | ≤5.0 minutes |
| Annual heating runtime reduction, lower 95% confidence limit of weighted national average | ≥8% |
| Annual cooling runtime reduction, lower 95% confidence limit of weighted national average | ≥10% |
| Heating runtime reduction, nationally weighted average of regional 20th percentiles | ≥4% |
| Cooling runtime reduction, nationally weighted average of regional 20th percentiles | ≥5% |

Sources: [\[13\]](#user-content-ref-13)[\[14\]](#user-content-ref-14) ENERGY STAR product criteria, Tables 1 and 2, and FAQ.

Beyond individual device specifications, this certification approach requires service providers to analyze one year of data from hundreds of customer households and submit aggregated results for third-party certification. EPA generally estimates that certified smart thermostats save approximately 8% of heating and cooling bills, or around USD 50 annually, while actual savings vary with climate, user preferences, homes and HVAC equipment. Device brands can similarly use measurement under actual usage conditions to relate automation effectiveness to ongoing purchases. Runtime reduction criteria and estimated bill savings use distinct definitions and do not indicate that the Matter-certified thermostats cited earlier have obtained energy certification.

Long-term use also entails continuous software and security maintenance. Regulations governing connected products may cover vulnerability management and security updates following market placement.

**Exhibit 12    Selected security requirements for connected smart home products｜Official regulations and implementation guidance**

| Market and rule | Timing | Examples of applicable obligations |
| --- | --- | --- |
| UK PSTI consumer connected-product security | From 2024-04-29 | Restricts universal default and easily guessable passwords for covered consumer products; public vulnerability reporting and minimum update period information |
| EU CRA, Article 14 | From 2026-09-11 | Early warning within 24 hours and notification within 72 hours of awareness of actively exploited vulnerabilities or severe security incidents |
| EU CRA, main obligations | From 2027-12-11 | Vulnerability handling, updates and conformity obligations for covered products with digital elements; minimum support period generally 5 years, or expected use period for products expected to be used for less than 5 years |

Sources: [\[15\]](#user-content-ref-15)[\[16\]](#user-content-ref-16)[\[17\]](#user-content-ref-17)[\[18\]](#user-content-ref-18) EU Cyber Resilience Act Articles 13, 14 and 71 and Commission implementation guidance; UK government consumer connected-product security guidance.

The EU has begun implementing vulnerability and severe security incident reporting requirements for manufacturers of covered products. A final report on an actively exploited vulnerability is due within 14 days of a corrective or mitigating measure becoming available; for a severe incident, the final report is due within one month of submission of the 72-hour notification. Main obligations apply from December 11, 2027. Applicability and actual support period depend on product and regulatory conditions. Firms should include software personnel, dependency updates, version testing and customer support in development budgets and model initial production, sales and long-term maintenance costs together.

## 06　Lifecycle Economics of Shared Cross-Platform Products

Manufacturers serving multiple smart home ecosystems can develop, test and maintain ecosystem-specific versions or share hardware and core software while completing integration and validation for each control platform. Sharing can reduce duplicated fixed investment, but more capable hardware modules and additional software may increase unit costs. The following independent author scenarios hold functionality, quality, security and interoperability acceptance requirements constant. They compare prelaunch development, a single sales cohort and five years of subsequent support using undiscounted expected lifecycle costs and contribution in RMB.

**Exhibit 13    Product architecture cost assumptions across three ecosystems｜Independent author scenarios; Unit: RMB 10,000, RMB per retained sale, %**

| Item | Ecosystem-specific versions | Shared core version |
| --- | ---: | ---: |
| Core development (RMB 10,000) | 60 | 120 |
| Integration development per ecosystem (RMB 10,000) | 45 | 12 |
| Testing, certification and validation per ecosystem (RMB 10,000) | 15 | 10 |
| Annual core security and maintenance (RMB 10,000) | 15 | 26 |
| Annual maintenance per ecosystem (RMB 10,000) | 12 | 5.5 |
| Brand net settlement revenue per device (RMB) | 100 | 100 |
| Hardware components and manufacturing per device (RMB) | 58 | 62 |
| Fulfillment per device (RMB) | 8 | 8 |
| Net return and exchange loss per retained sale (RMB) | 4 | 3 |
| Setup support probability × net expense per contact | 12% × 20 | 8% × 20 |
| Expected 5-year warranty event probability × net event expense | 4% × 30 | 3% × 30 |
| Annual connectivity and service support per device (RMB) | 0.6 | 0.6 |

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 13.

Assume the full device cohort completes sales, meets the same acceptance criteria and is retained by purchasers. Net settlement revenue deducts refunds and channel discounts. Net return and exchange losses allocated to retained devices include only incremental handling and unrecovered product losses, avoiding duplicate treatment of customer refunds. Setup support and repair events are measured through assumed probabilities of at most one event for each category; both designs provide the same five-year support capability. Actual security support periods should be determined using expected product lifetimes and applicable regulation; expected warranty events over five years are a separate cost scenario from actual contractual warranty terms. All parameters are independent author assumptions, separate from brand-specific expenses, certification fees and actual failure rates.

Let K be the number of ecosystems and assume five support years. Fixed costs for ecosystem-specific versions are F₁ = 60+K×(45+15)+5×(15+12K), in RMB 10,000. For shared versions, F₂ = 120+K×(12+10)+5×(26+5.5K), in RMB 10,000. With K=3, the separate architecture requires RMB 2.40 million of prelaunch spending and RMB 2.55 million of fixed support spending over five years, totaling RMB 4.95 million. Shared architecture costs RMB 1.86 million upfront and RMB 2.125 million fixed support spending, totaling RMB 3.985 million and saving RMB 0.965 million. Variable cost per separate device is 58+8+4+12%×20+4%×30+5×0.6 = RMB 76.60; the shared version costs 62+8+3+8%×20+3%×30+5×0.6 = RMB 78.50. Despite hypothetical savings in setup support and returns, the higher component expense raises variable cost by RMB 1.90 per shared device.

**Exhibit 14    Lifecycle cost for shared and separate product architectures｜Author scenarios, common acceptance, three ecosystems and five years of support; Unit: thousand devices, RMB 10,000**

![Lifecycle costs of both architectures across sales volumes](assets/lifecycle-cost.en.svg)

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 14.

If N is the number of retained sales, the total lifecycle costs (RMB) of separate and shared versions are C₁ = 4,950,000+76.60N and C₂ = 3,985,000+78.50N respectively. Costs converge at N = 965,000÷1.90 ≈ 507,895 devices. In this scenario, additional variable costs per device gradually offset fixed savings from sharing. For very large markets, firms should also assess whether ecosystem-specific hardware provides a cost advantage.

**Exhibit 15    Effect of sales volumes on five-year operating contribution｜Author scenario, common acceptance across 3 ecosystems; Unit: devices, RMB 10,000, RMB/device**

| Retained sales | Separate total cost | Shared total cost | Separate contribution after full cost | Shared contribution after full cost |
| ---: | ---: | ---: | ---: | ---: |
| 100,000 | 1,261.00 | 1,183.50 | −261.00 | −183.50 |
| 250,000 | 2,410.00 | 2,361.00 | 90.00 | 139.00 |
| 500,000 | 4,325.00 | 4,323.50 | 675.00 | 676.50 |
| 750,000 | 6,240.00 | 6,286.00 | 1,260.00 | 1,214.00 |

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 15.

At 250,000 units, separate versions incur total costs of RMB 24.10 million, or RMB 96.40 per device. The shared version costs RMB 23.61 million, or RMB 94.44 per unit. At RMB 100 of net revenue per unit, their respective expected lifecycle contributions are RMB 0.90 million and RMB 1.39 million. With only 100,000 retained sales, neither covers assumed fixed development and five-year support costs. Dividing fixed costs by net revenue less unit variable cost, the separate architecture requires at least 211,539 retained sales and shared architecture requires at least 185,349 to cover all lifecycle costs under these assumptions. This contribution combines upfront development and expected subsequent five-year expenses; an independent cash receipt and payment schedule is needed to assess startup funding and actual payback.

**Exhibit 16    Effect of ecosystem count and incremental component cost on architecture selection｜Author scenario, 250,000 sales and five years; Unit: RMB 10,000, RMB/device, devices**

| Ecosystems covered | Separate fixed cost | Shared fixed cost | Shared savings vs. separate total cost |
| ---: | ---: | ---: | ---: |
| 1 | 255.0 | 299.5 | −92.0 |
| 2 | 375.0 | 349.0 | −21.5 |
| 3 | 495.0 | 398.5 | +49.0 |

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 16.

| Incremental shared component cost per device across three ecosystems | Net variable cost increase per device | Shared total cost savings | Cost crossover volume (approx.) |
| ---: | ---: | ---: | ---: |
| 2 | −0.10 | +99.0 | — |
| 4 | 1.90 | +49.0 | 507,895 |
| 6 | 3.90 | −1.0 | 247,436 |
| 8 | 5.90 | −51.0 | 163,559 |

When serving just one ecosystem, higher assumed core development costs for the shared version bring little benefit from reduced duplication. With two ecosystems, fixed savings of RMB 260,000 are offset by larger variable costs at 250,000 units, leaving total costs RMB 215,000 higher for sharing. At three ecosystems, fixed savings of RMB 965,000 provide a benefit at the same sales volume. Assuming all other service savings remain constant, total shared cost does not exceed separate versions when additional component cost per device is below or equal to RMB 5.96 (RMB 965,000÷250,000 devices + RMB 2.10). At an increment of RMB 6, shared costs are slightly higher. At identical sales of 250,000 devices, sharing across three ecosystems saves RMB 490,000 versus building three separate versions. That does not establish a business case for adding the third ecosystem. If the shared architecture is already chosen, moving from two to three ecosystems adds RMB 495,000 of fixed development and five-year support costs. Lifetime contribution per additional retained sale is RMB 21.50, requiring at least 23,024 genuinely incremental retained devices; orders merely transferred from an existing ecosystem do not count. Starting from scratch, two separate versions earn RMB 2.10 million at 250,000 units, versus RMB 1.39 million for three shared versions. Covering this RMB 710,000 difference requires at least 33,024 additional retained devices. The first comparison treats the two-ecosystem commitment as given; the second compares new projects without migration costs. Irreversible fixed investment and actual incremental demand still require project-specific assessment. See H1 in the supplementary workbook.

Manufacturers should therefore compare actual sales by ecosystem, costs of compatible modules, platform-specific testing time and service performance in the same model, with separate verification of basic functionality, data authorization and long-term maintenance.

## 07　From Connections to Sustainable Operations

Connecting home devices creates opportunities for repeated use, but operating results need verification at each stage. Customers purchasing and setting up lights, using coordinated lighting, then adding other household devices and continuing to pay for value-added services represent distinct business stages. Firms can use lawful, necessary customer or household identifiers and corresponding transaction records to measure performance of the same cohort, supplemented by hardware and service payments.

**Exhibit 17    Operating verification for smart home devices and platforms｜Author's operating framework**

| Metric | Recommended operating records | Business purpose |
| --- | --- | --- |
| Initial installation | Retained sales, commissioning success, installation and support time | Identify cost from purchasing to effective use |
| Multi-device automation | Active devices in authorized homes, successful actions, failures and reconnections | Validate ecosystem functions and stability |
| Repeat purchases | Subsequent completed orders, returns and individual product margins within a first-purchase cohort | Measure incremental purchases and actual contribution |
| Cross-platform development | Shared code and modules, platform-specific engineering hours and certification expenses | Compare common and separate-version fixed costs |
| Cloud and recurring services | Paid contracts, performance periods, usage, net settlement and direct costs | Assess sustainable service profit |
| Lifecycle maintenance | Products and versions covered, vulnerability handling and support personnel costs | Quantify security commitments and risks |

Source: Author’s analytical framework (Exhibit 17).

When developing smart home systems, firms should align functionality with customers' actual needs, including basic control in different ecosystems, local operation and additional services required by particular applications. Repeat purchases should be measured from a first-purchase cohort of consumers or households, separating device reconnections, overlapping activity across applications and actual incremental sales to avoid measurement distortions. New subscriptions should have clearly defined service coverage, with payments matched to service periods.

Brands and platform providers should include compatibility, networking, security and service in a shared lifecycle budget and define lowest acceptable performance criteria by product category. Cross-platform sharing still requires resources for each ecosystem's requirements, regression testing and version support. For products that can deliver automation or energy-saving outcomes, long-term field data and customer feedback can establish effectiveness, followed by capacity and investment decisions based on actual orders and gross profit.

## 08　Conclusions and Outlook

### Integrated assessment

Smart home products already support broad device connectivity and multi-device operations. In Q3 2026 Xiaomi reported approximately 1.204 billion connected devices, 25.6 million users with at least five connected devices, and 124.1 million monthly active users for Xiaomi Home; the 2026 device and multi-device-user measures no longer exclude laptops, so their year-on-year movements also reflect a change in reporting scope. Its IoT and lifestyle products generated approximately RMB 27.153 billion of revenue and RMB 5.890 billion of gross profit, with gross margin falling from 23.94% to 21.69%. Connected devices measure the installed base at period-end; app activity covers a month, and product revenue and gross profit reflect sales in the period. To assess incremental value from multi-device homes, compare repeat purchases, realized prices and service costs for similar first-purchase cohorts of single- and multi-device households.

For platform providers, Tuya's Q3 2026 PaaS revenue was approximately USD 70.1 million at a 45.7% gross margin; AI application & others generated USD 13.6 million at 75.7% gross margin, and smart home and robot products generated USD 15.0 million at 19.3%. Gross margins differ markedly across business categories. The FY2025 existing PaaS customer revenue expansion rate was 102%, and connectivity and basic IoT services revenue is recognized over actual estimated device lifecycles. Priority commercialization indicators include repeat procurement from brand customers, measurable service revenue and cost, and the ability to fulfill ongoing commitments.

Cross-ecosystem collaboration can reduce duplicated adaptation work, while requiring independent checks of protocol versions, device functionality, updating and security. In the report's independent five-year, three-ecosystem scenario at 250,000 sales, shared product total lifecycle cost was RMB 23.61 million, RMB 490,000 lower than separate versions. Above approximately 507,900 units, assumed incremental unit costs offset fixed savings; at only two ecosystems and 250,000 sales, the separate architecture was cheaper. Commercial benefits from expanding compatibility depend jointly on fixed development savings, unit delivery costs, genuinely increased sales and long-term support expenses.

### Outlook

**Near term (approximately one year): verify actual interoperability and willingness to pay.** Track Matter product certification versions and controller-platform adoption and observe whether users use cross-device automation after commissioning. Brands should track follow-on orders in first-purchase cohorts, setup failures and returns, and actual payments for remote or intelligent services. Build ongoing incident handling procedures aligned with security reporting obligations that took effect in 2026.

**Medium term (approximately one to three years): convert shared technology into operating efficiency.** As protocols evolve and ecosystem integration advances, firms can reduce duplicative development through shared hardware, core code and support tools, validating cost savings against platform-specific quality records and actual orders. The main EU CRA obligations will apply from December 2027; firms need to include expected product lives, third-party component support and version maintenance in cost planning. If energy management, lighting and other household activities produce independently verifiable outcomes, firms can assess continued demand for related devices and services.

**Long term (approximately three years or more): build lifecycle-oriented household system capabilities.** As competition shifts from individual smart devices toward cross-device services and long-term maintenance, household networks, device replacement, and continuity of connections and data permissions will influence repeat purchases. Firms can lower adoption barriers through compatibility and local functionality, support paid services through genuine usage benefits, and align security and update resources with product sales. Actual expansion will depend on consumer acceptance of total acquisition and ownership costs and on what platform and hardware providers deliver over device lifecycles.

## Research Scope and Notes

This report is based on public information through December 2026; device and user counting scopes, revenue categories, certification versions, service offers and regulatory application dates retain separate definitions. The lifecycle model uses independent RMB assumptions of common acceptance, one device sales cohort and five years of support, measured at undiscounted expected values. Financing, additional taxes and timing of cash receipts and payments are excluded. Actual certification fees, service-event probabilities and product support terms require verification against contracts and applicable law.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [National Bureau of Statistics of China: China Jan–Nov 2026 Total Retail Sales](https://www.stats.gov.cn/zwfwck/sjfb/202612/t20261215_1966080.html)  2026-12-15

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [Xiaomi: Q3 2026 Investor Results Presentation](https://ir.mi.com/static-files/c5e93e1b-97ce-4412-947b-6a8b988ce8b1#page=19)  2026-11-24

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Xiaomi: Q3 2026 Results Announcement](https://www.hkexnews.hk/listedco/listconews/sehk/2026/1124/2026112400538.pdf)  2026-11-24

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Connectivity Standards Alliance: Matter FAQ](https://csa-iot.org/all-solutions/matter/matter-faq/)  accessed 2026-12-24

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [Connectivity Standards Alliance: Matter 1.6 enables more intuitive setup, multi-ecosystem and context-driven control](https://csa-iot.org/newsroom/matter-1-6-enables-more-intuitive-setup-multi-ecosystem-experiences-and-context-driven-control/)  2026-06-17

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [Connectivity Standards Alliance: Sonoff Smart Plug (certified product entry)](https://csa-iot.org/csa_product/smart-plug-10/)  2026-09-15

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [Connectivity Standards Alliance: Morelinks Smart Thermostat H1MLH10 (certified entry)](https://csa-iot.org/csa_product/smart-thermostat-h1mlh10/)  2026-12-15

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [Aqara: Hub M3 official product page](https://us.aqara.com/products/hub-m3)  accessed 2026-12-24

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [Tuya: Third Quarter 2026 Unaudited Financial Results Form 6-K exhibit](https://www.sec.gov/Archives/edgar/data/1829118/000110465926131157/tm2630466d1_ex99-1.htm)  2026-11-23

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Tuya: FY2025 Form 20-F](https://www.sec.gov/Archives/edgar/data/1829118/000110465926046399/tuya-20251231x20f.htm)  2026-04-22

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Home Assistant: Home Assistant Link](https://www.home-assistant.io/link/)  accessed 2026-12-24

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Home Assistant: Is Home Assistant free?](https://www.home-assistant.io/faq/is-it-free)  accessed 2026-12-24

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [US EPA / ENERGY STAR: Smart Thermostats Key Product Criteria](https://www.energystar.gov/products/smart_thermostats/key_product_criteria)  accessed 2026-12-24

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [US EPA / ENERGY STAR: Smart Thermostats FAQs for EEPS](https://www.energystar.gov/products/heating_cooling/smart_thermostats/smart_thermostat_faq)  accessed 2026-12-24

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [European Union: Regulation (EU) 2024/2847 Cyber Resilience Act](https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng)  2024-11-20 published

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [European Commission: Cyber Resilience Act - Reporting obligations](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)  2026-11-23 updated

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [UK Government: Regulations: consumer connectable product security](https://www.gov.uk/guidance/regulations-consumer-connectable-product-security)  accessed 2026-12-24

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [European Commission: Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act)  accessed 2026-12-24

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [Tuya: 2026 interim report](https://www.sec.gov/Archives/edgar/data/1829118/000110465926109767/tm2625922d1_ex99-1.pdf#page=6)  2026-09-23

## Related Regulatory and Exchange Filings

[Xiaomi Q3 2026 Results Announcement](https://www.hkexnews.hk/listedco/listconews/sehk/2026/1124/2026112400538.pdf)

[Tuya Q3 2026 Results Announcement](https://www.sec.gov/Archives/edgar/data/1829118/000110465926131157/tm2630466d1_ex99-1.htm)

[EU Regulation 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng)

## Image credit

[TP-Link-Kasa-Amazon-Alexa-Zubehör-Smart-Home-WLAN-Steckdose-HS110.4](https://commons.wikimedia.org/wiki/File:TP-Link-Kasa-Amazon-Alexa-Zubeh%C3%B6r-Smart-Home-WLAN-Steckdose-HS110.4.jpg) · <a href="https://www.digitalpush.net/">Digitalpush</a> [ · CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped and resized. Photograph of a TP-Link HS110 Wi-Fi smart plug installed in a wall outlet in 2020, illustrating connected-home hardware.

