# A Study of Game Consoles and Handhelds: Hardware Sales, Content Ecosystems and Platform Economics

Weltin Shao　｜　Data as of December 2026

Keywords: Game consoles, gaming handhelds, hardware distribution, content distribution, platform revenue, user lifecycle

[中文](README.md) · [Download PDF](output/gaming-consoles-platform-economics-report-en.pdf) · [Main model Excel](output/gaming_consoles_platform_economics_evidence.xlsx) · [Supplemental calculations: hardware and content mix scenarios](../../output/gaming_consoles_platform_economics_review_supplement.xlsx) · [Source log](source_log.csv)

## 01　Industry Structure and Platform Competition

The console industry encompasses consumer electronics hardware, games and digital services. Manufacturers provide the device experience through processors, storage, displays and controllers, and extend the user lifecycle through first-party content, third-party games, online services and accessories. In recent years, dedicated game systems and handheld gaming PCs have increasingly addressed similar playing scenarios, enabling more flexible transitions between television, desktop and portable play. Consumers choosing devices also consider their existing game libraries, online services and game compatibility.

From April to September 2026, Nintendo reported sell-in of 6.49 million Switch 2 hardware units, down 37.4% year on year, while software unit sales increased by 18.8% to 24.49 million; software sales for the previous-generation Switch still reached 65.73 million units. In July–September 2026, Sony reported PS5 hardware sell-in of 2.6 million units, down from 4.0 million in the same period of 2025, while full game software sales across both PlayStation generations increased from 80.3 million to 88.2 million units. [\[1\]](#user-content-ref-1)[\[5\]](#user-content-ref-5) Both companies shipped fewer new devices while selling more software units. To assess software purchases per device, use the installed base able to run the titles, not just hardware shipped during the period.

**Exhibit 01    Hardware and software unit sales of the two platforms｜Published company metrics; Unit: million hardware units, million software units**

| Metric | Earlier period | Corresponding 2026 period |
| --- | ---: | ---: |
| Nintendo Switch 2 hardware, Apr–Sep | 10.36 | 6.49 |
| Nintendo Switch hardware, Apr–Sep | 1.89 | 1.27 |
| Nintendo Switch 2 software, Apr–Sep | 20.62 | 24.49 |
| Nintendo Switch software, Apr–Sep | 61.56 | 65.73 |
| Sony PS5 hardware, Jul–Sep | 4.0 | 2.6 |
| Sony PS4/PS5 full game software, Jul–Sep | 80.3 | 88.2 |

Sources: [\[1\]](#user-content-ref-1)[\[5\]](#user-content-ref-5) Nintendo results presentation, PDF page 5, and Sony supplemental information, PDF page 11. Earlier periods correspond to 2025; Sony hardware figures use the latest corrected prior-period figures.

Nintendo reports sell-in, namely sales by the group to external parties, including retail and other business partners as well as direct consumer transactions through its websites or applicable downloadable software. Sony likewise reports PS5 hardware on a sell-in basis. Actual consumer purchases (sell-through), accounts using installed devices, period-active accounts and paying users represent different market stages. As the companies' measurement periods, software generations and transaction scope differ, an assessment of platform economics should first use each company's consistent historical data, then compare users, sales and profit using aligned definitions.

## 02　Product Form Factors and User Value

Dedicated game consoles balance hardware price, performance, ease of use and content supply. Portable devices introduce additional constraints of battery life, weight, control reliability and heat dissipation. A hybrid TV-compatible design supports shared household and mobile use; handheld gaming PCs bring existing PC game libraries to portable devices but require appropriate compatibility testing.

**Exhibit 02    Published specifications of selected gaming devices｜U.S. official product sites; Unit: inches, GB, Hz, hours**

| Product | Form factor and display | Storage and portable-use features |
| --- | --- | --- |
| Nintendo Switch 2 | TV/tabletop/handheld; 7.9-inch LCD, 1920×1080, up to 120 Hz variable refresh rate | 256 GB; manufacturer estimates approx. 2–6.5 hours of battery life |
| Steam Deck OLED | Handheld gaming PC; 7.4-inch OLED, 1280×800, up to 90 Hz | 512 GB or 1 TB; 50 Wh battery; manufacturer estimates approx. 3–12 hours |
| PS5 Pro | Home console for a TV or monitor; compatible games can achieve 60 or up to 120 frames/s and 4K presentation in supported modes | Built-in 2 TB SSD; all-digital by default with no built-in disc drive |

Sources: [\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9) Official technical specifications from Nintendo, Valve and PlayStation in the United States. Displays, runtime and graphics capabilities are conditional manufacturer specifications.

The hybrid Switch 2 supports switching between a connected television and portable play; the Steam Deck OLED's display, runtime and compatibility framework mainly support mobile access to a PC software library. The PS5 Pro emphasizes graphics and performance in compatible games on a fixed display. Actual usable storage depends on the space reserved for the system, while battery life varies with game load, graphics settings and wireless connectivity. To compare product experience, testing should measure visual quality against a target, frame-time variation, sustained power, loading, control input and stability over longer sessions within comparable software or tasks, then consider actual user preferences.

**Exhibit 03    Gaming devices, software ecosystems and operating verification｜Author's product framework**

| Main factor | User value | Actual operating data |
| --- | --- | --- |
| Controller, screen and output | Comfort, portability or shared household play | Target-software test records, return and failure reasons |
| Processor and storage | Performance, installation and loading speed | Unit manufacturing cost, operating stability and usable storage |
| Content library and compatibility | Continued use of purchased games and choice of new titles | Compatible target software, launch and subsequent purchases |
| Accounts and digital services | Online play, saves, household or cross-device use | Activation, actual activity, payments and service costs |
| Repair and upgrades | Extending the useful device life | Warranty, parts, update cycle and repair expenses |

Source: Author’s analytical framework (Exhibit 03).

Valve's Steam Deck Verified system assesses game input, display, operating interface and system compatibility, presenting results as Verified, Playable, Unsupported or Unknown. Software that relies on the Proton compatibility layer also requires verification of its relevant components. [\[10\]](#user-content-ref-10) Handheld manufacturers may reduce the burden of rebuilding an entire game library by supporting existing PC content, while continuing investment in control interfaces, system updates and compatibility testing. For users, compatibility should be checked against the status of the target game. This study uses public Steam Deck product and ecosystem materials and does not estimate undisclosed device sales, platform profits or actual market penetration.

## 03　Nintendo: Generational Transition, Content and Profit Mix

Nintendo launched the Switch 2 in 2025, and the sales balance between the new and preceding systems has since changed. The following financial comparison uses the same calendar periods: Nintendo names fiscal years by their ending year, so April–September 2026 is H1 FY27 and the same period in 2025 is H1 FY26.

**Exhibit 04    Nintendo first-half operating results｜Consolidated financial statements; Unit: JPY million, %**

| Metric | Apr–Sep 2025 | Apr–Sep 2026 |
| --- | ---: | ---: |
| Net sales | 1,099,565 | 966,041 |
| Cost of sales | 701,099 | 479,581 |
| Gross profit | 398,466 | 486,459 |
| Selling, general and administrative expenses | 253,284 | 269,959 |
| Operating profit | 145,181 | 216,500 |
| Operating profit margin (calculated) | 13.20% | 22.41% |
| Profit attributable to owners of the parent | 198,936 | 220,917 |

Sources: [\[2\]](#user-content-ref-2) Nintendo half-year results announcement dated November 5, 2026, consolidated income statement on PDF page 5. Figures are as reported; amounts below JPY 1 million are rounded down.

Revenue decreased by 12.1% year on year but operating profit increased by 49.1%. Using the reported amounts, gross profit grew by approximately JPY 87.993 billion, selling, general and administrative expenses increased by JPY 16.675 billion, and operating profit therefore rose by approximately JPY 71.319 billion. The rounding-down of amounts below one million yen produces minor displayed differences. Nintendo attributed the revenue decline to lower hardware unit sales, while stable software sales, a higher software share of revenue and refunds of U.S. IEEPA tariffs improved gross margin. Approximately USD 300 million of tariff refunds was recognized as a reduction in first-quarter cost of sales. The related tariffs had mainly been borne by Nintendo rather than fully passed on to consumers. [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2) The refund relates to a specific period's cost recognition; sustainable software sales and actual product costs are necessary to evaluate subsequent profitability.

**Exhibit 05    Change in Nintendo platform business mix｜Share of dedicated video game platform revenue, as reported; Unit: %**

![Dedicated video game platform hardware and software revenue mix](assets/nintendo-sales-mix.en.svg)

Sources: [\[1\]](#user-content-ref-1) Nintendo half-year results presentation, PDF page 7. Software percentage is calculated as 100% less the reported hardware share.

Revenue from Nintendo's dedicated video game platform decreased from about JPY 1,066.1 billion to JPY 903.3 billion, primarily due to lower hardware unit sales. Hardware (including related accessories) declined from 73.2% to 54.5% of platform revenue, corresponding to an increase in software from 26.8% to 45.5%. In addition, first-party software (titles published by Nintendo) rose from 67.2% to 76.6% of dedicated platform software revenue, while digital sales increased from 54.5% to 60.7%. These movements provide evidence of the changing profit mix; development, maintenance and selling costs need to be assessed by specific software category.

**Exhibit 06    Nintendo digital sales and platform mix｜Company disclosures; Unit: JPY billion, %**

| Metric | Apr–Sep 2025 | Apr–Sep 2026 |
| --- | ---: | ---: |
| Dedicated video game platform revenue | 1,066.1 | 903.3 |
| IP-related and other revenue | 33.3 | 62.7 |
| Digital software and related services revenue | 155.5 | 249.6 |
| Digital share of dedicated platform software revenue | 54.5% | 60.7% |
| First-party share of dedicated platform software revenue | 67.2% | 76.6% |
| Gross profit margin (as reported) | 36.2% | 50.4% |

Sources: [\[1\]](#user-content-ref-1) Nintendo results presentation, PDF pages 4, 6 and 7. IP-related revenue includes film and video, smart-device content, royalties and official-store merchandise, among other items. Digital sales include downloads, add-on content and Switch Online.

Digital sales grew from JPY 155.5 billion to JPY 249.6 billion, up 60.5% year on year. Nintendo explains that first-party digital software is recognized at gross sales, while third-party software is recognized at the net sales commissions payable to Nintendo under contracts. Software bundled with hardware may be included in software unit sales, but all corresponding revenue is recorded within hardware sales. [\[1\]](#user-content-ref-1) Software unit sales, digital sales revenue and actual aggregate third-party content transaction value accordingly represent distinct metrics. For new-generation hardware, bundles can allow users to start playing quickly; assessing the economics of such offerings also requires the actual bundle price, subsequent independent game purchases and sustained user engagement.

### Installed base and price revisions

At the November 6, 2026 management Q&A, Nintendo stated that the Switch 2 installed base exceeded 25 million units. The two Switch generations' combined annual playing users were estimated at approximately 129 million accounts from October 2025 to September 2026. This covers registered accounts that used relevant game software at least once in the preceding 12 months, excluding accounts that only accessed certain services such as Nintendo eShop; historical counts are revised when usage data is collected from devices connecting to the internet. [\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4) These measures relate to end devices and content use and cover a different period and scope from first-half sell-in. As software for both generations continues to sell, access to existing game libraries and cross-generation content will affect adoption by new platform users and further purchases on the older platform.

**Exhibit 07    Recent announced Nintendo price revisions｜May 8, 2026 announcement; Unit: local currency**

| Product and region | Previous recommended price | Revised price | Effective date |
| --- | ---: | ---: | --- |
| Switch 2 Japanese-language Japan-only system | ¥49,980 | ¥59,980 | 2026-05-25 |
| Switch 2 United States | $449.99 | $499.99 | 2026-09-01 |
| Switch 2 Canada | C$629.99 | C$679.99 | 2026-09-01 |
| Switch 2 Europe, My Nintendo Store | €469.99 | €499.99 | 2026-09-01 |
| Switch Online Japan individual 12 months | ¥2,400 | ¥3,000 | 2026-07-01 |
| Switch Online + Expansion Pack Japan individual 12 months | ¥4,900 | ¥5,900 | 2026-07-01 |

Sources: [\[6\]](#user-content-ref-6) Nintendo official price revision notice. U.S. and Canadian prices exclude tax; the European prices shown include tax. The Japanese-language Japan-only and multi-language models have separate pricing.

The U.S. recommended Switch 2 retail price increased by USD 50 from USD 449.99, and the Japanese-language Japan-only model increased by JPY 10,000. In November, Nintendo management explained that advance demand before the Japanese price increase led to softer sell-through afterward. Outside Japan, a longer announcement period and bundles contributed to less pronounced changes around the revision. [\[3\]](#user-content-ref-3)[\[6\]](#user-content-ref-6) Pricing therefore needs to address hardware costs and consumers' purchase timing. The extent to which a recommended-price revision translates into net brand settlement also depends on channel discounts and actual transactions. Annual subscription price revisions must be assessed with subsequent purchase, renewal and service cost data rather than extrapolate actual revenue growth directly from the change in list price.

## 04　Sony: Hardware Unit Sales and the Contributions of Software and Services

Sony's Game & Network Services (G&NS) segment includes consoles, game software, network services and other related products. Sony names fiscal years by their starting year, so its Q2 FY26 and Nintendo's Q2 FY27 both refer to July–September 2026. The analysis below examines segment revenue mix and operating income using corresponding periods.

**Exhibit 08    Key operating results of Sony G&NS｜Before intersegment elimination, periods ended September 2025 and 2026; Unit: JPY million, %**

| Metric | Jul–Sep 2025 | Jul–Sep 2026 | Apr–Sep 2025 | Apr–Sep 2026 |
| --- | ---: | ---: | ---: | ---: |
| Sales to external customers | 1,070,432 | 1,188,055 | 1,983,242 | 2,103,901 |
| Intersegment sales | 42,739 | 20,405 | 66,462 | 41,682 |
| Total segment sales | 1,113,171 | 1,208,460 | 2,049,704 | 2,145,583 |
| Segment operating income | 120,354 | 220,060 | 268,311 | 422,074 |
| Operating income margin (calculated) | 10.81% | 18.21% | 13.09% | 19.67% |

Sources: [\[11\]](#user-content-ref-11) Sony consolidated financial summary for the half-year ended September 2026, PDF pages 14–17. Segment sales and operating income are stated before intersegment elimination, and operating income includes the share of profit or loss of equity-method investments.

Sony G&NS segment sales increased approximately 8.56% year on year in July–September 2026, while operating income rose by JPY 99.706 billion and operating margin rose from 10.81% to 18.21%. Management attributed the results to higher network services and first- and third-party software sales, positive foreign exchange effects on sales and income, and lower hardware revenue due to fewer units sold. Comparisons of operating income also need to account for the JPY 31.5 billion impairment of certain Bungie assets and JPY 18.3 billion expense from a correction of previously capitalized development costs in the prior-year quarter, which did not recur. [\[12\]](#user-content-ref-12) Those two non-repeated prior-period expenses total JPY 49.8 billion, equivalent to about 49.95% of the JPY 99.706 billion year-on-year increase in operating income. The arithmetic remainder, about JPY 49.906 billion, still reflects content, network services, exchange rates and other costs; it is neither the software profit contribution, recurring earnings nor cash. This calculation uses management’s rounded expense disclosures (supplementary workbook G1).

**Exhibit 09    Sony G&NS revenue mix｜Jul–Sep 2025 and 2026, before elimination, rounded company disclosures; Unit: JPY billion**

| Metric | Jul–Sep 2025 | Jul–Sep 2026 |
| --- | ---: | ---: |
| Hardware | 230.9 | 219.7 |
| Total game software | 629.3 | 708.5 |
| 　Physical software | 35.4 | 43.1 |
| 　Digital full games | 268.3 | 330.8 |
| 　Add-on content | 299.8 | 313.1 |
| 　Other software | 25.8 | 21.5 |
| Network services | 182.7 | 218.3 |
| Others | 70.2 | 61.9 |
| G&NS total segment sales | 1,113.2 | 1,208.5 |

Sources: [\[5\]](#user-content-ref-5) Sony supplemental information, PDF page 11. The four indented lines form part of total game software; original figures are rounded.

**Exhibit 10    Sources of segment revenue growth｜Jul–Sep 2026 versus prior-year quarter, differences of published rounded amounts; Unit: JPY billion**

![Sony G&NS revenue changes by business category](assets/sony-segment-revenue-change.en.svg)

Sources: [\[5\]](#user-content-ref-5) Sony supplemental information, PDF page 11; changes calculated from published figures in billions of yen.

Game software revenue grew by JPY 79.2 billion and network services revenue by JPY 35.6 billion; hardware revenue fell by JPY 11.2 billion and other revenue by JPY 8.3 billion. Together the four categories contributed JPY 95.3 billion of incremental sales, with software and network services the main growth drivers. Within software, digital full game revenue rose by JPY 62.5 billion, add-on content by JPY 13.3 billion and physical software by JPY 7.7 billion. Network services include PlayStation Plus and advertising, among other revenue. Since service costs, content development spending and publisher payments differ, operating decisions also require the relevant cost data behind each revenue change.

**Exhibit 11    PS5 sell-in and PlayStation software activity｜Company disclosures, Jul–Sep 2025 and 2026; Unit: million hardware units, million software units, million accounts, %**

| Metric | Jul–Sep 2025 | Jul–Sep 2026 |
| --- | ---: | ---: |
| PS5 hardware sell-in | 4.0 | 2.6 |
| PS4/PS5 full game software units | 80.3 | 88.2 |
| Of which first-party game units | 6.3 | 8.2 |
| Digital download share of full game units | 72% | 78% |
| Online active accounts in quarter-end month | 119 | 127 |

Sources: [\[5\]](#user-content-ref-5) Sony supplemental information, PDF page 11. Hardware uses sell-in, with the prior-year figure revised in the latest source. Full game software includes games bundled with devices. Monthly active users are the estimated number of unique accounts playing online or using services in the last month of the quarter.

Sony's digital download share of full game software unit sales rose from 72% to 78%, alongside increases in software sales and online active accounts in the quarter-end month. As of March 2026, Sony disclosed cumulative PS5 sell-in of 93.7 million units, with a further 4.2 million sold in April–September; adding the periods gives approximately 97.9 million cumulative sell-in units by September 2026. [\[5\]](#user-content-ref-5) These figures help assess historical device distribution and software ecosystem scale. Cumulative sell-in includes purchases across previous years, replacement devices and stock potentially remaining in channels; active accounts cover different PlayStation devices and services. Monthly activity measures online use, while the actual paying-user ratio requires a consistent account measurement period and subscription definition.

### Retail pricing, inventory and content investment

On March 27, 2026, Sony announced new console recommended retail prices effective April 2. The U.S. prices were USD 649.99 for PS5, USD 599.99 for PS5 Digital Edition and USD 899.99 for PS5 Pro. The PS5 Pro's storage configuration and display performance support specific high-quality graphics and frame-rate requirements; digital-edition sales are also connected to the platform's software distribution. [\[9\]](#user-content-ref-9)[\[15\]](#user-content-ref-15) Console, disc-drive and accessory prices and volumes need to be assessed alongside local channel settlements, consumer choices and merchandise costs. As device sales mature, companies must also coordinate investment in new content and online services with hardware inventory.

**Exhibit 12    Closing inventory movements at two companies｜Respective consolidated or segment reporting scope; Unit: JPY billion**

| Metric | March-end 2026 | September-end 2026 | Increase (calculated) |
| --- | ---: | ---: | ---: |
| Nintendo consolidated inventory | 539.804 | 814.570 | 274.766 |
| Sony G&NS segment inventory | 249.7 | 308.2 | 58.5 |

Sources: [\[2\]](#user-content-ref-2)[\[5\]](#user-content-ref-5) Nintendo consolidated balance sheet, PDF page 4, and Sony supplemental segment inventories, PDF page 6; scopes differ.

Nintendo's group inventory increased by approximately JPY 274.766 billion in six months and trade notes and accounts payable increased by approximately JPY 134.572 billion. Sony G&NS inventory grew by approximately JPY 58.5 billion over the same period. Inventory movements show the resources tied up in devices and other merchandise ahead of future sales, and the stock and supply risks to manage. Content-related development expenditure and its accounting recognition may also span several periods; Sony's prior-year development expense correction and content-related impairment illustrate this risk. Group and segment inventory amounts are period-end balances. Sell-through and actual funding tied up in individual models require order, channel inventory, release schedule and payment contract data.

## 05　Digital Distribution, Content Transactions and Continuing Services

Gaming platforms typically generate income through hardware, direct content sales, third-party game distribution and subscriptions. First-party games involve content investment by platform-related development or publishing teams, while sales channels affect pricing, production and fulfillment expense. In third-party games, independent publishers bear their corresponding content development and publishing risks; platforms earn contractual revenue shares or royalties and operate the sales systems, payments, services and compliance processes.

**Exhibit 13    Published revenue recognition scopes of the two platforms｜Based on each company's definitions**

| Transaction type | Nintendo | Sony G&NS |
| --- | --- | --- |
| First-party digital full games | Gross sales recognition | Gross recognition at retail transaction price |
| Third-party digital full games | Net recognition of contractual sales commission | Gross recognition at retail transaction price |
| Digital add-on content | Within definition of digital sales, under corresponding accounting rules | Gross recognition at retail transaction price |
| Physical games and hardware bundles | Actual software units include bundles; bundled game revenue recorded as hardware | Physical software includes first-party disc sales, third-party disc royalties and relevant bundle revenue |
| Network subscriptions and services | Switch Online and similar services included in digital sales | Network services include PS Plus and advertising; game software reported separately |

Sources: [\[1\]](#user-content-ref-1)[\[5\]](#user-content-ref-5) Nintendo presentation, PDF page 6 footnotes, and Sony supplemental information, PDF page 11 definitions.

Differences in revenue recognition directly affect reported scale. When a platform recognizes a third-party digital transaction at the consumer transaction value, the revenue share paid to the publisher may appear in associated expenses. When the transaction is presented at net commission, reported revenue reflects the amount attributable to the platform itself. Actual operating returns require the relevant contracts and costs. The two companies also report digital shares using different denominators: revenue and full game units, respectively. These shares are not like-for-like market share measures.

Valve's official Steamworks payment documentation provides another example of third-party transactions. Real-time sales information in developer reports represents gross sales. The monthly sales report deducts adjustments including returns, chargebacks and taxes to calculate net revenue, then applies the contractual share to determine the amount payable to the developer. [\[13\]](#user-content-ref-13) This mechanism further illustrates the need to measure consumer transaction value, platform revenue and payments to developers separately, using the applicable contractual revenue-sharing rate.

For ongoing services, PlayStation Plus offers Essential, Extra and Premium options, whose benefits vary and include online multiplayer, game catalogs, selected cloud functionality and other features. [\[14\]](#user-content-ref-14) Switch Online also offers paid services with different durations and expanded content. Prices and sustained customer use underpin service revenue, while content licensing, server, payment, support and update expenses influence each paid user's contribution. Platforms need to track usage, subscriptions, renewal and contractual costs for each service.

## 06　Economics of a Hardware Batch and the Content Lifecycle

Console operating value comes from hardware transactions, game purchases and services. To examine the relationship between hardware pricing and subsequent content and services, this section models an independent launch cohort for a hypothetical manufacturer with a game distribution platform. The company completes 100,000 retained hardware sales at the outset, after which some users activate and continue playing. The model covers 24 months. All pricing, costs, revenue shares, purchase frequencies and retention rates are independent author assumptions, not actual contractual terms or operating metrics of Nintendo, Sony, Valve or other companies.

### Initial hardware sale and investment

**Exhibit 14    Hardware sales and investment parameters｜Author scenario, 100,000 retained sales; Unit: USD, USD/device, devices, %**

| Item | Base parameter |
| --- | ---: |
| Retained device sales | 100,000 units |
| Pre-tax consumer transaction price | USD 400/device |
| Company's net settlement as a share of consumer transaction value | 85% |
| Core component and manufacturing cost per unit | 350 |
| Delivery and logistics per unit | 12 |
| Estimated warranty per unit | 8 |
| Initial account and device support per unit | 5 |
| Fixed hardware-platform development and launch investment | USD 2,000,000 |
| First-party content and ecosystem fixed investment allocated to this batch | USD 2,500,000 |

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 14.

For each retained hardware sale, the manufacturer receives net settlement of USD 340, or 85% of the USD 400 consumer transaction price. Manufacturing, logistics, warranty and initial support total USD 375, resulting in a direct negative contribution of USD 35 per device. At 100,000 units, direct contribution is negative USD 3.5 million. Deducting USD 4.5 million in fixed hardware and content-platform costs allocated to this cohort gives initial cumulative contribution of negative USD 8 million. Warranty and initial support are included as upfront expected costs for the entire batch; the model does not calculate actual payment dates. A platform that seeks to offset the initial hardware deficit through subsequent software and services needs to establish achievable active user numbers, transactions, revenue shares and service costs.

### Content purchases and continuing services over 24 months

**Exhibit 15    Independent assumptions for active users and transaction types｜First device cohort, M1–M24; Unit: %, transactions/active account-month, USD/transaction or month**

| Item | Base parameter |
| --- | ---: |
| M1 activated and active accounts as a share of retained devices sold | 90% |
| Monthly retention of active accounts (subsequent months) | 97% |
| M1 paid subscription accounts as a share of M1 active accounts | 30% |
| Monthly paid subscription renewal rate | 95% |
| First-party digital full game purchases per active account-month | 0.06 |
| First-party physical game purchases per active account-month | 0.03 |
| Third-party digital full game purchases per active account-month | 0.09 |
| Third-party physical game purchases per active account-month | 0.03 |
| First-party digital game: brand revenue / direct delivery cost | 50 / 5 |
| First-party physical game: brand wholesale revenue / production and fulfillment cost | 38 / 12 |
| Third-party digital game: net consumer price / assumed platform economic share / platform processing cost | 50 / 25% / 2.5 |
| Third-party physical game: platform royalty / direct processing cost | 6 / 1 |
| Monthly net subscription revenue / monthly service and content cost | 8 / 4.5 |

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 15.

The model assumes that there is one distinct active account per active device, starting at 90,000 in M1. Paid subscriptions initially number 27,000 and form a subset of these accounts. Active account retention and subscription renewal are applied to the previous month's accounts; there are no new activations, new subscriptions, duplicate multi-device accounts or restarted subscriptions. Each month's accounts are expectation values and may be non-integer. The four game categories represent independent retained sales, excluding games bundled with hardware or obtained through subscriptions. Add-on content, advertising and publishing on external platforms are not separately modeled. Direct costs of first-party digital games include delivery and payment expenses; physical titles include replication and fulfillment. Fixed costs of shared content development and platform operations allocated to the batch are already included in initial investment.

For month m (1–24), first-month active accounts A₁ = 90,000 and Aₘ = 90,000 × 0.97^(m−1); paid subscription accounts Sₘ = 27,000 × 0.95^(m−1). Monthly purchase quantities in each game category equal Aₘ multiplied by the corresponding monthly purchase frequency, then by transaction contribution: USD 45 for first-party digital, USD 26 for first-party physical, USD 10 for third-party digital (50 × 25% − 2.5) and USD 5 for third-party physical. Subscription contribution is Sₘ × USD 3.5. The assumed economic share of third-party digital sales is independent of any company's actual accounting presentation of revenue and costs, which depends on its contracts and applicable accounting principles.

**Exhibit 16    Content and service contribution over 24 months｜Author base case; Unit: transactions, account-months, USD**

| Transaction or service | Expected period quantity | Contribution per transaction or month | Contribution over 24 months |
| --- | ---: | ---: | ---: |
| First-party digital games | 93,345 | 45 | 4,200,521 |
| First-party physical games | 46,672 | 26 | 1,213,484 |
| Third-party digital games | 140,017 | 10 | 1,400,174 |
| Third-party physical games | 46,672 | 5 | 233,362 |
| Paid subscription account-months | 382,326 | 3.5 | 1,338,141 |
| Total subsequent content and service contribution | — | — | 8,385,681 |
| Cumulative project contribution after initial hardware and fixed costs | — | — | 385,681 |

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 16.

The model calculates using unrounded expected accounts and transactions; displayed volumes and contributions are rounded to whole units. Across 24 months, cumulative active account-months total approximately 1.5557 million and paid subscription account-months approximately 382,300. Total content and service contribution is approximately USD 8.3857 million, including approximately USD 5.414 million from first-party digital and physical games, USD 1.6335 million from the two third-party game categories and USD 1.3381 million from subscriptions. After the initial negative USD 8 million contribution, the cohort generates cumulative positive contribution of approximately USD 385,700. A higher first-party content contribution also comes with fixed investment, continued supply and business risk inherent in development or publishing rights. The USD 2.5 million fixed content-related investment assumed here is an allocation to this cohort alone.

### Sensitivity of lifecycle economics and break-even

**Exhibit 17    Cumulative contribution from hardware launch to content and services｜Independent author scenarios; Unit: USD million**

![Cumulative contribution over 24 months: base, higher manufacturing cost and combined stress](assets/console-cohort-contribution.en.svg)

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 17.

In the base case, initial hardware and fixed costs are accounted for in M0 and subsequently offset by monthly content and service contribution, with cumulative contribution first becoming positive in month 23. At M24, active and paying subscription accounts are estimated at approximately 44,668 and 8,299 respectively. If per-unit manufacturing cost increases by USD 30 with price and other parameters unchanged, initial negative contribution rises to USD 11 million and cumulative 24-month contribution falls to negative approximately USD 2.6143 million. The combined stress path in the chart further assumes lower activation and retention, content purchases and third-party digital economic share, compounding the reduction in subsequent contribution.

**Exhibit 18    Cumulative contribution and key sensitivities over 24 months｜Independent author scenarios; Unit: USD, USD million, months, %**

| Scenario | Manufacturing / selling price (USD per device) | Monthly account and transaction changes | 24-month project contribution (USD million) | First non-negative cumulative month |
| --- | --- | --- | ---: | ---: |
| Base case | 350 / 400 | Base parameters | +0.386 | 23 |
| Higher manufacturing cost | 380 / 400 | Base parameters | −2.614 | — |
| Higher cost and selling price together | 380 / 450 | Base parameters, fixed sales volume | +1.636 | 18 |
| Lower activity and purchases | 350 / 400 | M1 activation 80%, monthly retention 94%, paid share 20%, monthly renewal 92%, all four purchase rates at 75% of base | −3.891 | — |
| Lower third-party digital economic share | 350 / 400 | Economic share 20%; other base parameters | +0.036 | 24 |
| Combined stress | 380 / 400 | Lower activity and purchases plus 20% digital economic share | −7.065 | — |

Source: Author’s scenario model. The accompanying workbook contains the assumptions and calculations for Exhibit 18.

With the base account and transaction inputs unchanged, a USD 50 selling price increase alone raises net device settlement by USD 42.50 per unit. The scenario combining a higher selling price and higher manufacturing costs includes an additional USD 30 manufacturing cost per unit, so cumulative project contribution improves by approximately USD 1.25 million. This sensitivity holds sales volume and user behavior fixed; the effect of actual price increases on sales, activation and software spending would require further verification. When the assumed third-party digital economic share falls from 25% to 20%, the corresponding contribution per transaction declines from USD 10 to USD 7.50, reducing subsequent project contribution. In the lower activity and purchase case, the same initial hardware costs are incurred, but fewer accounts and transactions generate continuing returns, reducing cumulative 24-month contribution.

If production adjusts one-for-one to retained sales with no unsold inventory, fixed costs remain USD 4.5 million and the base account and transaction inputs are unchanged, pricing at USD 450 with manufacturing cost of USD 380 yields negative USD 22.50 of hardware contribution and USD 83.856807 of 24-month content and service contribution per retained device. At least 73,342 retained units are required for break-even. This permits a decline of at most about 26.66% from the original 100,000 units in this scenario, not a prediction of price elasticity. The threshold cannot be applied directly if 100,000 units have already been produced. See G2 in the supplementary workbook.

Holding other base parameters fixed and allowing initial paying accounts to change proportionally with initial active accounts, the mathematical threshold to cover the initial USD 8 million is about 85,860.65 active accounts in the first month. The integer planning threshold is therefore at least 85,861 accounts, or approximately 85.86% of retained device sales. Varying only the device price, the base-case mathematical break-even price is approximately USD 395.4626 per device, requiring at least USD 395.47 in whole-cent pricing. These thresholds relate respectively to initial user acquisition and hardware pricing. Actual platform expansion must account for other shared expenditure, payment dates and available funding before increasing production.

## 07　Operating Decisions for Hardware and Content Ecosystems

Long-term platform operations require coordinated device distribution, content development and publishing, and gaming services. For consumer electronics manufacturers, launch hardware, independent software sales, active play, content purchases and paid subscriptions occur at different times. Tracking data and budgets for the same device cohort allows product and platform configuration to improve based on actual terminal use.

**Exhibit 19    Verification metrics at each stage of gaming platform operations｜Author's analytical framework**

| Stage | Actual evidence needed | Decision |
| --- | --- | --- |
| Device shipments and purchases | Channel orders, inventory, end-user sales, refunds and device gross profit | Manage stocking, pricing and supply timing |
| Activation and use | Lawfully measured activation, compatibility, activity and failures | Prioritize actual game experience and reliability |
| Content development and distribution | First-party development investment, contractual net settlements, retained software units and variable costs | Allocate development and third-party partnerships based on actual content returns |
| Digital services | Paying users, renewals, service periods, contractual costs and support expenses | Evaluate long-term service contribution |
| Integrated operating budget | Batch-level hardware and content contribution, stocks, cash receipts and payments, future content investment | Expand only after validating total operating economics and liquidity capacity |

Source: Author’s analytical framework (Exhibit 19).

Console brands should determine hardware performance, storage, battery life and input capability based on particular software and actual playing tasks, then optimize pricing and related products based on observed consumer purchases. Third-party publishing and service arrangements require clear licensing, settlement, support cost and software quality responsibilities. For investors, an installed device base creates opportunities to distribute content, while economic returns need to be assessed through spending, renewal, contractual costs and fixed platform expenses for each user cohort.

## 08　Conclusions and Outlook

### Overall assessment

The console industry has developed a commercial model in which hardware, games and services reinforce one another. Recent public results for Nintendo and Sony illustrate how content and user activity can continue to affect operating returns during generational transition and more mature hardware sales.

First, device distribution and content purchases occur at different stages. Nintendo's Switch 2 sell-in reached 6.49 million units in April–September 2026, down 37.4%, while software units rose 18.8% and prior-generation software purchases also increased; in November, management reported an installed base exceeding 25 million units for Switch 2. Sony's PS5 sell-in in July–September 2026 fell to 2.6 million units from 4.0 million a year earlier, while full game software sales across both generations increased from 80.3 million to 88.2 million, and online active accounts in the last month of the quarter reached 127 million. Both businesses have established substantial existing user bases. Their platform value now needs to be assessed through continued purchases, game activity and paid services by actual end users. [\[1\]](#user-content-ref-1)[\[3\]](#user-content-ref-3)[\[5\]](#user-content-ref-5)

Second, shifts in software and service mix can improve operating economics, while specific period cost items also affect overall profitability. Nintendo's share of hardware in platform sales fell from 73.2% to 54.5% and consolidated gross margin increased from 36.2% to 50.4%. The approximately USD 300 million first-quarter tariff refund also affected costs. In July–September 2026, Sony G&NS game software revenue increased by JPY 79.2 billion and network service revenue by JPY 35.6 billion, while hardware revenue fell by JPY 11.2 billion; segment operating income increased by approximately JPY 99.706 billion, influenced in part by the absence of prior-year impairments and a capitalized development cost correction. In view of the two companies' accounting differences, particularly the treatment of first- and third-party software, analysis should extend beyond reported revenue to actual content costs, service expenditure and net platform contribution. [\[1\]](#user-content-ref-1)[\[5\]](#user-content-ref-5)[\[11\]](#user-content-ref-11)[\[12\]](#user-content-ref-12)

Third, user lifecycle economics determine whether a low hardware margin can be sustainable. In the author scenario, an initial cohort of 100,000 retained devices creates negative initial contribution of USD 8 million after hardware and fixed expenses. With sustained user activity, game purchases and subscription renewal, cumulative contribution reaches approximately positive USD 385,700 over 24 months, first turning positive in M23. A combined scenario of higher manufacturing costs, weaker engagement and a lower third-party digital economic share instead generates approximately negative USD 7.0647 million. Device price, end-user purchase and actual activation therefore need to be considered alongside content purchases, subscription renewal and fulfillment costs. Actual products further require periodic assessment of content development expenditures, cash receipts and payments, and inventory.

### Outlook

Near term (approximately the next year), console brands may focus simultaneously on hardware cost changes, consumer response to higher prices and sales of existing games. On new-generation devices, the priority is to track actual retail sell-through, user activity and cross-generation purchases, then revise product allocation using retail stock and orders. On handheld gaming PCs, important games require performance and compatibility verification under actual workloads. Devices that remain in use provide the opportunity for continued content purchases.

Medium term (approximately one to three years), playing scenarios on handhelds, consoles and PCs may increasingly converge. Hardware manufacturers can create value within particular settings through balanced performance and portability, while reducing device-switching barriers through compatibility, controls, save services and technical support. If platforms can continue to provide content that meets consumer needs through compatibility, licensing and publishing arrangements, they may expand effective sales and services; decisions on new content and third-party cooperation should be grounded in actual game sales and ongoing maintenance costs.

Long term (beyond approximately three years), console industry competition may increasingly depend on sustained interaction between devices and game ecosystems. As development costs, consumer entertainment choices, digital distribution and device technologies evolve, device shipment growth must translate into user returns across multiple periods. Device and platform companies should retain a reasonable hardware cost structure and plan future investment using actual terminal use and transactions. If user activity fails to generate stable purchases and service contribution, they need to reassess pricing, development scale and publishing methods. These horizons provide windows for monitoring operations and evaluating investment. Outcomes should be evaluated using verifiable commercial evidence from each stage.

## Scope and Methodology

This report draws on company financial statements, official product and operating materials available through December 2026. Sell-in, sell-through, installed base, annual game-playing accounts and monthly active accounts have different scopes; software revenue and volumes use the respective companies' definitions. The independent author model uses one retained hardware cohort, 24 months of undiscounted contribution and assumed pricing, economic shares, activity and costs. Financing, income taxes, other shared expenditure and actual individual payment dates are excluded. It does not represent actual company profit or contractual revenue shares.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [Nintendo — Financial Results Explanatory Material, 2nd Quarter FY Ending March 2027](https://www.nintendo.co.jp/ir/pdf/2026/261105_3e.pdf#page=5), 2026-11-05.

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [Nintendo — Consolidated Results for the Six Months Ended September 30, 2025 and 2026](https://www.nintendo.co.jp/ir/pdf/2026/261105e.pdf#page=5), 2026-11-05.

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Nintendo — Six Months Financial Results / Corporate Management Policy Briefing Q&A](https://www.nintendo.co.jp/ir/pdf/2026/261106_2e.pdf#page=2), 2026-11-06.

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Nintendo — Corporate Management Policy Briefing](https://www.nintendo.co.jp/ir/pdf/2026/261106e.pdf#page=23), 2026-11-06.

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [Sony Group — Supplemental Information for Q2 Ended September 30, 2026](https://www.sony.com/en/SonyInfo/IR/library/er/pdf/26q2_supplement.pdf#page=11), 2026-11-05.

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [Nintendo — Notice Regarding Price Revisions for Nintendo Products and Services](https://www.nintendo.co.jp/corporate/release/en/2026/260508.html), 2026-05-08.

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [Nintendo — Nintendo Switch 2 Technical Specs, U.S.](https://www.nintendo.com/us/gaming-systems/switch-2/tech-specs/), accessed 2026-12-24.

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [Valve — Steam Deck OLED Technical Specs](https://www.steamdeck.com/en/tech/oled), accessed 2026-12-24.

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [Sony Interactive Entertainment — PlayStation 5 Pro Console, U.S.](https://www.playstation.com/en-us/ps5/ps5-pro/), accessed 2026-12-24.

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Valve — Steam Deck Verified](https://www.steamdeck.com/en/verified), accessed 2026-12-24.

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Sony Group — Consolidated Financial Summary for the Second Quarter (Semi-annual) Ended September 30, 2026](https://www.sony.com/en/SonyInfo/IR/library/er/pdf/26q2_sony.pdf#page=15), 2026-11-05.

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Sony Group — Q2 FY2026 Consolidated Financial Results](https://www.sony.com/en/SonyInfo/IR/library/er/pdf/26q2_sonypre.pdf#page=8), 2026-11-05.

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [Valve — Steamworks Reporting and Payments FAQ](https://partner.steamgames.com/doc/finance/payments_salesreporting/faq?language=english), accessed 2026-12-24.

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [Sony Interactive Entertainment — PlayStation Plus Membership Plans](https://www.playstation.com/en-us/ps-plus/), accessed 2026-12-24.

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [Sony Interactive Entertainment — New Price Changes for PS5, PS5 Pro and PlayStation Portal](https://blog.playstation.com/2026/03/27/new-price-changes-for-ps5-ps5-pro-and-playstation-portal-remote-player/), 2026-03-27.

## Related Company and Platform Disclosures

- [Nintendo — Financial Results Explanatory Material, 2nd Quarter FY Ending March 2027](https://www.nintendo.co.jp/ir/pdf/2026/261105_3e.pdf#page=5)
- [Nintendo — Consolidated Results for the Six Months Ended September 30, 2025 and 2026](https://www.nintendo.co.jp/ir/pdf/2026/261105e.pdf#page=5)
- [Nintendo — Six Months Financial Results / Corporate Management Policy Briefing Q&A](https://www.nintendo.co.jp/ir/pdf/2026/261106_2e.pdf#page=2)
- [Nintendo — Corporate Management Policy Briefing](https://www.nintendo.co.jp/ir/pdf/2026/261106e.pdf#page=23)
- [Sony Group — Supplemental Information for Q2 Ended September 30, 2026](https://www.sony.com/en/SonyInfo/IR/library/er/pdf/26q2_supplement.pdf#page=11)
- [Nintendo — Notice Regarding Price Revisions for Nintendo Products and Services](https://www.nintendo.co.jp/corporate/release/en/2026/260508.html)
- [Sony Group — Consolidated Financial Summary for the Second Quarter (Semi-annual) Ended September 30, 2026](https://www.sony.com/en/SonyInfo/IR/library/er/pdf/26q2_sony.pdf#page=15)
- [Sony Group — Q2 FY2026 Consolidated Financial Results](https://www.sony.com/en/SonyInfo/IR/library/er/pdf/26q2_sonypre.pdf#page=8)
- [Valve — Steamworks Reporting and Payments FAQ](https://partner.steamgames.com/doc/finance/payments_salesreporting/faq?language=english)
- [Sony Interactive Entertainment — New Price Changes for PS5, PS5 Pro and PlayStation Portal](https://blog.playstation.com/2026/03/27/new-price-changes-for-ps5-ps5-pro-and-playstation-portal-remote-player/)

## Image credit

[Nintendo Switch 2-Spieleequipment 20250605](https://commons.wikimedia.org/wiki/File:Nintendo_Switch_2_20250605_HOF4954_RAW-Export.png)[ · PantheraLeo1359531](https://commons.wikimedia.org/wiki/User:PantheraLeo1359531)[ · CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped and resized. Photograph of the Nintendo Switch 2 dock and Joy-Con 2 grip, illustrating home-console hardware.

