# Functional Differentiation and Brand Premiums in Wireless Earbuds

By Weltin Shao　｜　Data as of December 2026

Keywords: Personal audio, True wireless stereo, Open wearable stereo, Active noise cancellation, Audio chips, Brand premium

[中文](README.md) · [Download PDF](output/wireless-earbuds-brand-premium-report-en.pdf) · [Main model Excel](output/wireless_earbuds_brand_premium_evidence.xlsx) · [Supplemental calculations (sheet “E2 耳机联动”): discounts and own-model substitution](../../output/Batch5-R2-decision-calculations.xlsx) · [Source log](source_log.csv)

## 01　Market Structure and Replacement Demand

The shipment mix in global personal audio is changing. For a brand launching upgraded earbuds, the key distinction is whether an order comes from a new buyer, a replacement purchase or someone who would otherwise have bought another model from the same brand. Omdia reported that worldwide smart personal audio shipments fell 3.5% year over year in the third quarter of 2026, while wireless headphone shipments grew 17.1% and true wireless stereo (TWS) shipments decreased 5.3%. Growth and contraction coexist within the market, making form factors, practical features and price tiers important indicators of demand.

**Exhibit 01    Global smart personal audio and TWS shipment growth｜Year over year in Q3 2026; Unit: %**

![Growth in smart personal audio and true wireless stereo categories](assets/market-yoy.en.svg)

Sources: [\[1\]](#user-content-ref-1) Omdia, December 9, 2026. TWS subcategories and price tiers can overlap; growth rates refer to each designated category.

Global smart personal audio shipments reached 118 million units in Q3 2026, including 18.8 million wireless headphones. Within TWS, entry-level products below $50 were under pressure, while shipments in the $100–149 range rose 23.2%, adding approximately 2.4 million units; the $50–99 price tier grew 1.3%. Open wearable stereo and semi-in-ear shipments increased 16.9% and 8.5%, respectively. Price band and wearing form are separate dimensions: one product can appear in both. To identify replacement demand, collect new-versus-replacement status, previous model and realized discount at retail checkout, then compare the features chosen by each group.

Open wearable stereo (OWS) is a TWS subcategory in Omdia's statistics, including designs worn as clips or ear hooks that leave the ear canal open. Semi-in-ear products are usually supported by the outer ear, while in-ear products mainly use tips to create a seal at the ear canal. The market analysis follows the research provider's category definitions and examines the actual product wearing designs separately.

**Exhibit 02    OWS market structure and medium- to long-term forecasts｜Omdia historical quarterly estimates and September 2026 forecasts; Unit: million units, %**

| Indicator | Public data |
| --- | ---: |
| Global TWS shipments, Q2 2026 | 82.1 |
| Global TWS YoY | −0.7% |
| Mainland China TWS YoY | −9.5% |
| Conventional in-ear and semi-in-ear TWS combined YoY | −2.0% |
| OWS shipments and YoY | 11.1 / +12.0% |
| OWS share of global TWS, Q2 2025 / Q2 2026 | 12.0% / 13.5% |
| Clip-on / ear-hook share of OWS, Q2 2026 | 61% / 39% |
| Forecast full-year OWS shipments, 2026 / 2030 | 43.9 / 90.5 |

Sources: [\[2\]](#user-content-ref-2) Omdia, September 17, 2026, OWS form factors, price bands and forecasts. The 2026 and 2030 figures are forecasts issued at that time.

In Q2 2026, OWS accounted for 13.5% of TWS shipments, up from 12.0% in the corresponding period of 2025. Using the rounded figures published in the report, conventional TWS shipments were approximately 71 million (82.1−11.1 million). Clip-on and ear-hook products made up 61% and 39% of OWS shipments, reflecting different preferences concerning size, wearing stability and an open ear canal. OWS shipments in the sub-$50 tier grew 323%, while shipments in the $100–199 tier rose 253%. Both growth rates refer to the respective OWS price bands and show demand developing at entry and higher price points. Absolute shipments in each price band would provide further context.

Omdia's September 2026 forecast anticipates OWS shipments of 43.9 million in 2026 and 90.5 million in 2030. Future developments will depend on acoustic performance, comfort, brand competition and distribution, among other factors. For brands, expanding product ranges as overall TWS shipments weaken can increase inventory and marketing commitments. A more economically valuable direction is to identify usage occasions that sustain replacement demand and generate additional gross profit.

## 02　Form Factors, Features and Pricing

An earbud's wearing structure determines how sound enters the ear canal, how external noise is transmitted, and where the device contacts the skin. In-ear designs use the seal of the tip to reduce some external sound. Semi-in-ear devices typically have less contact with the ear canal. Clip-on and ear-hook products generally leave the canal open. Manufacturers combine drivers, microphones, acoustic cavities, frequency compensation and algorithms within these structures to deliver different listening and calling experiences.

Active noise cancellation (ANC) detects environmental noise and produces a corresponding acoustic signal to reduce some unwanted sound reaching the user. Noise reduction for calls mainly improves the speech signal transmitted to the listener on the other end of the call. Advances in acoustic structure and computational audio have extended ANC from traditional in-ear products into semi-in-ear models. Omdia reported that ANC penetration within the semi-in-ear subcategory rose from 30% in Q2 2026 to 59% in Q3, coinciding with the launch of Apple's AirPods 5. [\[1\]](#user-content-ref-1)

**Exhibit 03    Examples of price and feature tiers in personal audio｜Published US launch or regular reference prices; Unit: USD**

| Product | Launch or regular reference price | Form and features |
| --- | ---: | --- |
| AirPods 5 | 129 | Semi-in-ear, ANC, USB-C charging case |
| AirPods 5 with Wireless Charging Case | 149 | Semi-in-ear, ANC, wireless charging, swipe volume control |
| AirPods Pro 3 | 249 | In-ear tips, ANC, workout heart-rate sensing and hearing features where available |
| Shokz OpenFit 2+ | 199.95 | Open-ear hooks, air-conduction drivers, wireless charging |

Sources: [\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5)[\[8\]](#user-content-ref-8) Apple's US releases dated September 9, 2026 and September 9, 2025, and official specifications; Shokz's US website shows the regular reference price at the cutoff, separately from promotional pricing.

Apple announced AirPods 5 on September 9, 2026, with in-store availability beginning September 18. Both the $129 model and the $149 model with a wireless charging case include ANC. Their $20 price difference mainly reflects battery life, charging methods and volume control improvements. AirPods Pro 3 launched at $249, uses an in-ear design with multiple sizes of tips, and incorporates workout heart-rate sensing and hearing functions under specific regional conditions. A brand can therefore broaden demand by extending basic features to more affordable products, while maintaining price differentiation through more advanced experiences.

This $20 is a launch-price difference between two feature bundles from the same brand, not a measure of brand value or a difference in realized net transaction prices.

Shokz OpenFit 2+ uses an open-ear hook design, wireless charging, directional sound and connections to two devices to address sport and everyday use. In the context of Omdia's OWS shipment mix, growth opportunities for ear-hook and clip-on products originate in different wearing requirements and usage occasions. During product definition, brands should identify priorities relating to comfort, perception of surrounding sound, sound leakage and call quality, and assess their value through fit trials and practical tasks.

**Exhibit 04    Published battery-life examples under different feature conditions｜Manufacturer test conditions, single charge / with case; Unit: hours**

| Product and source market | Feature state | One charge | With case |
| --- | --- | ---: | ---: |
| AirPods 5, US | ANC on / noise control off | 4 / 6 | 20 (ANC) |
| AirPods 5 with Wireless Charging Case, US | ANC on / noise control off | 5 / 7 | 22 (ANC) |
| AirPods Pro 3, US | ANC on | 8 | 24 (ANC) |
| AirPods Pro 3, US | ANC with spatial audio and head tracking / workout heart-rate sensing | 7.5 / 6.5 | — |
| AirPods Pro 3, US | Hearing Aid in Transparency mode | 10 | — |
| HUAWEI FreeClip 2, Singapore | Playback / call | 9 / 6 | 38 / 25 |
| Shokz OpenFit 2+, US | Manufacturer playback rating | 11 | 48 |

Sources: [\[4\]](#user-content-ref-4)[\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8) Public specifications and battery information. Values are rated or maximum times, and each manufacturer defines the modes and test conditions.

The published single-charge battery life of the two AirPods 5 versions is 6 and 7 hours with noise control off, and 4 and 5 hours with ANC on, illustrating the battery allocation required for continuous noise cancellation. The eight-hour ANC and 6.5-hour workout heart-rate sensing figures for Pro 3 likewise represent different workloads. Huawei FreeClip 2's playback trial used AAC encoding, 50% volume and otherwise default settings. Its call test used 50% volume in a low-noise environment. Shokz states that enabling Dolby Audio reduces OpenFit 2+ battery life by approximately two hours.

Battery comparisons should consequently distinguish playback, calls, exercise, voice assistants and noise cancellation, and separate continuous use on a single charge from cumulative use with a charging case. Practical endurance, acoustics and noise reduction across brands should be measured under matched audio input, volume, fitting and environmental conditions.

## 03　Acoustics, Connectivity and Product Quality

Wireless earbuds combine acoustic design, sensors, chips and assembly. Drivers convert electrical signals into sound, while miniature microphones convert user speech and environmental noise into electrical signals, the digital signal processing unit in the main chip performs encoding, equalization and noise reduction, and batteries and cases determine continuous operation and replenishment. As designs become more open and features proliferate, coordination among these components becomes more demanding.

**Exhibit 05    Product development validation by wearing form and customer task**

| Target use | Core experience | Proposed verification indicators |
| --- | --- | --- |
| Commuting and office use | Less distraction, reliable calls | Noise attenuation by frequency, speech intelligibility, disconnection and latency |
| Extended wear | Comfort, suitable volume, endurance | Pressure and movement across ear shapes, prolonged wear feedback, effective endurance |
| Exercise | Secure fit and convenient controls | Detachment during defined movements, accidental touch, function after sweat and contamination |
| Open offices or walking | Awareness of surroundings, sound containment | Leakage at standardized positions, task completion in different noise backgrounds |
| Multi-device use | Pairing, calls and switching | Initial pairing success, switching time, reconnection, audio-video latency |

Source: Author’s product-validation framework by wearing form and user task.

Fit variation affects low frequencies, noise reduction and leakage for both in-ear and semi-in-ear products. Open-ear devices must also balance sound pressure, directivity, size and distance from the ear. Independent testers can undertake practical tasks in predefined environments and ear-shape groups at matched volumes. Their assessments should be combined with repeatable acoustic measurements, longer-term wear experience, return reasons and warranty records.

IEC 60268-24:2023 addresses the measurement of active acoustic noise-cancelling characteristics in headphones and earphones. IEC 60268-7:2025 covers general rated performance and measurements for headphones and earphones. The public abstract of the first standard explicitly excludes equipment intended for hearing protection. Apple disclosed tests of AirPods 5 and Pro 3 in accordance with IEC 60268-24, under differing dates, software versions and comparator sets. ANC measurements can therefore be evaluated with standardized methods, while practical use, subjective audio experience and health-related protection features require evidence within their respective scopes. [\[9\]](#user-content-ref-9)[\[10\]](#user-content-ref-10)[\[3\]](#user-content-ref-3)[\[5\]](#user-content-ref-5)

**Exhibit 06    Validation of audio transmission and computational features｜Public technical material and author's testing framework**

| Technology or feature | Public technical basis | End-device verification |
| --- | --- | --- |
| Bluetooth LE Audio / LC3 | Bluetooth SIG low-energy audio architecture and low-complexity codec | Support at both ends, power at matched volume, disruption and latency |
| Multi-Stream Audio | Multiple synchronized independent audio streams | Left-right synchronization, single-ear operation and switching |
| Adaptive ANC and EQ | Chip and end-device supplier descriptions of noise cancellation and sound compensation | Performance across noise frequencies and ear shapes |
| Speech recognition and live translation | Apple disclosures of compatible phone and earbud features | Supported languages and regions, task completion, latency, ongoing power use |

Sources: [\[11\]](#user-content-ref-11)[\[13\]](#user-content-ref-13)[\[20\]](#user-content-ref-20) Bluetooth SIG LE Audio information, Bestechnic interim report pp16–18 and Apple support. Verification indicators are the author's analytical framework.

The LC3 codec and multiple synchronized streams in Bluetooth LE Audio create additional options for transmission and power optimization on compatible devices. Chip-level support is one element of a complete product; protocols and software versions at both ends, the radio environment and application software also need to align. Manufacturers can record disruptions, latency and reconnection at specified distances and interference conditions, and test across phone operating systems to reduce unexplained connection issues after sale.

The commercial value of AI features similarly depends on the entire task chain. Apple's Live Translation requires appropriate AirPods firmware, an Apple Intelligence-enabled iPhone and supported languages, while its published Siri AI information describes a staged rollout of certain features. Development spending for voice features should be evaluated in relation to the compatible user base, task completion, usage frequency and operating costs. [\[3\]](#user-content-ref-3)[\[20\]](#user-content-ref-20)

## 04　Operating Value in Audio Chips and the Supply Chain

Wireless earbuds require radio connectivity, acoustic signal processing, sensing and power. Their supply chains include chips, miniature drivers, microphones, batteries, charging cases, precision structural parts, assembly and testing. Component suppliers can increase the value of chips in devices through technological improvements, while device makers need to verify software integration, functional stability and complete production costs.

**Exhibit 07    Bestechnic's Bluetooth and other chip categories｜FY2025 reported principal business data; Unit: RMB million, million chips, %, RMB/chip**

| Product category | Revenue | Gross margin | Units sold | Revenue YoY | Units YoY | Revenue/units |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ordinary Bluetooth | 428.74 | 32.14% | 101.77 | −17.98% | −14.08% | 4.21 |
| Smart Bluetooth | 1,443.51 | 35.37% | 87.46 | −3.56% | +2.29% | 16.51 |
| Other | 1,651.64 | 43.28% | 75.43 | +32.82% | +22.19% | 21.90 |

Sources: [\[12\]](#user-content-ref-12) Bestechnic FY2025 annual report, p31. Average revenue uses originally reported revenue and volume disclosed in 10,000-chip units. Other products mainly include smartwatch, smart hardware and Type-C audio chips.

Bestechnic reported revenue of approximately RMB 1.444 billion from smart Bluetooth products in 2025, with a 35.37% gross margin, 3.23 percentage points above ordinary Bluetooth products. Smart Bluetooth chip unit sales grew 2.29%, while revenue declined 3.56%. Average revenue per chip, calculated from product category revenue and sold units, was approximately RMB 4.21 for ordinary Bluetooth and RMB 16.51 for smart Bluetooth. The categories cover multiple models, configurations and customer prices, so these average amounts describe the product mix; specific earbud chip purchase costs depend on models and contracts.

**Exhibit 08    Bestechnic's audio chip progress in H1 2026｜Company-disclosed development and production milestones**

| Product or solution | Disclosed milestone | Further commercial verification |
| --- | --- | --- |
| BES2810 Bluetooth audio SoC | Multiple version optimizations and batch customer deployment | Customer models, actual units, repeat orders and integration effort |
| BES2720 dual-mode Wi-Fi/Bluetooth audio SoC | TWS products using Wi-Fi audio have entered volume production | Shipments, connections, power consumption, delivered cost and volume |
| Adaptive ANC, EQ and three-microphone call algorithm | Related development and implementations described | Performance under varied wearing and environmental conditions |

Sources: [\[13\]](#user-content-ref-13) Bestechnic 2026 interim report, pp16–18.

Bestechnic's disclosures show that some additional audio functions have advanced from development into batch applications. After introducing a new chip, suppliers need to track actual volumes, prices, development effort and follow-on orders by customer model. Brands should relate chip prices to software engineering, board space, battery life and the conversion of new features into purchases. Higher integration can then be assessed in terms of the economics of the complete device.

## 05　Brand Economics and Gross Profit Structure

Price differences can reflect features, quality, design, warranty, distribution and brand. Only the residual price difference between comparable products is a starting point for investigating a brand premium. Public company disclosures of category revenue, cost of sales and gross profit provide a basis for observing operating performance. Edifier, which offers multiple forms of headphones and speaker products, provides an example of revenue, costs and working capital during a slowdown in demand.

**Exhibit 09    Edifier product and consolidated gross profit｜H1 2025 and H1 2026; Unit: RMB million**

![Edifier headphones, speakers and group gross profit](assets/edifier-gp.en.svg)

Sources: [\[15\]](#user-content-ref-15)[\[16\]](#user-content-ref-16) Edifier H1 2025 report PDF pp16–17, 103; H1 2026 report PDF pp13, 102. Gross profit equals revenue less cost of sales. Headphones cover multiple forms; the group also includes automotive audio and other businesses.

Edifier's headphone category generated RMB 790.25 million in revenue and RMB 479.04 million in cost of sales in H1 2025, producing gross profit of RMB 311.21 million. Revenue decreased to RMB 647.42 million in H1 2026 and cost to RMB 391.61 million, resulting in approximately RMB 255.82 million of gross profit. Although the category margin improved slightly from 39.38% to 39.51%, gross profit declined by RMB 55.39 million, reflecting the impact of revenue scale on realized gross profit.

Meanwhile, speaker gross profit rose from RMB 211.58 million to RMB 254.12 million, an increase of RMB 42.54 million that partially offset the decline in headphones. Total consolidated gross profit decreased from RMB 545.90 million to RMB 537.28 million, down RMB 8.63 million. Consolidated gross margin increased to approximately 42.37%, reflecting both changes within individual categories and the sales mix. Evaluating a higher selling price or margin therefore calls for comparing the corresponding sales volumes and total gross profit.

**Exhibit 10    Composition of Edifier headphone cost of sales｜FY2024 and FY2025 disclosures; Unit: RMB million, %**

| Indicator | FY2024 | FY2025 |
| --- | ---: | ---: |
| Headphone revenue | 1,840.98 | 1,503.27 |
| Headphone cost of sales | 1,111.83 | 916.44 |
| Headphone gross profit (calculated) | 729.15 | 586.83 |
| Materials and manufacturing consumption | 1,003.65 | 820.12 |
| Materials share of headphone cost | 90.27% | 89.49% |
| Labour including manufacturing labour | 88.50 | 79.64 |
| Depreciation | 11.90 | 10.26 |
| Energy and other | 7.78 | 6.42 |

Sources: [\[14\]](#user-content-ref-14) Edifier FY2025 annual report PDF pp16–17, 136. Category revenue and cost structure; converted from original RMB figures.

Edifier's 2025 headphone revenue fell 18.34% year over year and category gross profit decreased from RMB 729.15 million to approximately RMB 586.83 million. Raw material and manufacturing consumption accounted for nearly 90% of headphone cost of sales, including 89.49% in 2025. This aggregated material consumption covers different headphone models and serves as a useful indicator of product cost management. For individual new products, brands need to verify chip, driver, structural, battery, assembly and testing, rework and scrap costs; additional component and processing costs from feature upgrades should be assessed with realized price and sales volume.

**Exhibit 11    Edifier consolidated cash receipts, payments and spending｜Half-year actual operating cash flows and disclosed period expenses; Unit: RMB million**

| Indicator | H1 2025 | H1 2026 |
| --- | ---: | ---: |
| Cash received from sales of goods and services | 1,424.06 | 1,284.35 |
| Cash paid for goods and services | 860.16 | 708.67 |
| Total operating cash inflow | 1,460.40 | 1,327.46 |
| Total operating cash outflow | 1,372.67 | 1,209.47 |
| Net operating cash flow | 87.73 | 117.99 |
| Selling expenses | 166.59 | 164.98 |
| Of which advertising and market development | 98.24 | 98.55 |
| R&D expenses | 94.78 | 80.92 |

Sources: [\[16\]](#user-content-ref-16) Edifier 2026 interim report PDF pp11–12, 39–40, 103. Consolidated scope; period expenses are accounting amounts.

Net consolidated operating cash flow increased RMB 30.25 million year over year. Cash received from sales of goods and services fell approximately RMB 139.71 million, while cash paid for purchases of goods and services decreased about RMB 151.49 million. Together these two changes increased net cash flow by approximately RMB 11.79 million, with the remaining operating cash flows adding about RMB 18.47 million. In its interim report, the company attributed the year-on-year improvement in net operating cash flow and the increase in other operating cash receipts primarily to greater recoveries of time deposits with maturities longer than three months. The cash available for earbud projects therefore requires separate verification of sales receipts and purchasing plans. Selling expenses amounted to approximately RMB 164.98 million over the same period, including RMB 98.55 million in advertising and market development. Procurement, working capital and ongoing market development therefore influence the operating funds generated by sales.

At June 30, 2026, the carrying amount of consolidated accounts receivable was RMB 253.45 million, up from RMB 192.76 million at the end of the preceding year. Inventory also increased from RMB 440.73 million to RMB 461.55 million. Such closing balances indicate capital tied up at a specific date and should be examined together with procurement payments, sales settlements and subsequent collections. Channel replenishment and inventory turnover are particularly important for new earbud products. Consumer purchases, actual refunds and subsequent replenishment following the initial shipment help verify brand pricing and channel quality. [\[16\]](#user-content-ref-16)

**Exhibit 12    Apple's broad product category and Edifier's distribution reporting｜Each company's annual disclosures; Unit: USD million, RMB million, %**

| Company-reported item | FY2024 | FY2025 | FY2026 |
| --- | ---: | ---: | ---: |
| Apple Wearables, Home and Accessories net sales (USD million) | 37,005 | 35,686 | 35,577 |
| Edifier consolidated distributor sales (RMB million) | 1,830.06 | 1,745.36 | — |
| Edifier consolidated direct sales (RMB million) | 1,050.94 | 981.76 | — |
| Edifier FY2025 consolidated distributor / direct gross margin | — | 37.26% / 45.63% | — |

Sources: [\[17\]](#user-content-ref-17)[\[14\]](#user-content-ref-14) Apple FY2026 10-K pp26, 39 and Edifier FY2025 annual report PDF p16. Apple's FY2026 ended September 26; company scope and currencies are shown separately.

Apple's broad category generated $35.577 billion in net sales in FY2026, relatively flat against $35.686 billion in FY2025. It includes earbuds, smartwatches, home products and accessories; the category table does not provide model-specific revenue and gross profit. Edifier's FY2025 consolidated direct-sales gross margin of 45.63% exceeded its distributor margin of 37.26%. Actual operating contribution also depends on promotion, fulfillment, returns and service responsibilities. Category and consolidated channel gross margins are not realized gross profit per pair. To investigate brand-related price differences, match realized net transaction prices for competing products in the same market and period, with similar wearing form, features, warranty, distribution and promotional conditions. Unobserved quality may still account for the residual gap, so it is not a measured brand value. Model- and channel-specific net prices and costs instead establish the realized contribution.

## 06　Service, Health Features and User Experience

Wireless earbuds are small products with variations in fit and ear shape. Consumer experience after launch is closely linked to manufacturers' service responsibilities. Higher prices place greater importance on stable functionality, reliable charging and connectivity, and adequate after-sales support. For new designs, trials, exchanges and refund handling affect both brand trust and profit. Shokz's US direct website offers a 45-day trial and returns, subject to the published channel terms. Brands can classify consumer feedback by unmet functional expectations, fit discomfort, connectivity and quality failures. [\[8\]](#user-content-ref-8)

Health-related features are extending possible applications. On September 12, 2024, the US Food and Drug Administration (FDA) authorized Apple's over-the-counter Hearing Aid Feature software for compatible AirPods Pro, intended for people aged 18 or older with perceived mild to moderate hearing impairment. The FDA's published clinical evaluation involved 118 participants and compared self-fitting and professional fitting using the same hardware, primarily evaluating subjective hearing aid benefits; the device in the original De Novo review was AirPods Pro 2. Apple's current availability list identifies requirements for compatible Pro 2 and Pro 3 models and specific regions. [\[18\]](#user-content-ref-18)[\[21\]](#user-content-ref-21)[\[19\]](#user-content-ref-19)

**Exhibit 13    Additional earbud features and their applicable scope｜Public product, standards and regulatory information**

| Feature | Verifiable basis | Commercial verification |
| --- | --- | --- |
| Call noise reduction and ANC | Manufacturer specifications and IEC noise-cancellation measurement scope | Performance and user selection across fit and environment |
| Live translation | Compatible earbuds, phone, system and supported-language requirements | Task completion, latency, power use and regional availability |
| Hearing aid | FDA 2024 authorization, intended population and compatible hardware | Jurisdiction-specific requirements, services and health-data protection |
| After-sales and returns | Example of Shokz US website's 45-day return policy | Refund rates, return inspection, recovery amounts, responsibility for defects |

Sources: [\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9)[\[18\]](#user-content-ref-18)[\[19\]](#user-content-ref-19)[\[20\]](#user-content-ref-20)[\[21\]](#user-content-ref-21) Manufacturer, standards and regulatory materials; commercial indicators are the author's framework.

Businesses developing health and intelligent voice features should establish clearly defined intended uses, compatibility testing and software support, determine feature availability by jurisdiction, and handle hearing, voice and other personal data lawfully. When assessing brand premiums, actual uptake, willingness to pay and ongoing maintenance costs should all enter the project evaluation.

## 07　Incremental Economics of a Brand's New Product

A higher-priced earbud launch usually generates two types of orders: customers who would otherwise not purchase the brand, and customers who would have ordered one of its existing products. The former adds brand-wide orders and the latter changes the internal sales mix. This author scenario uses a generic brand in a single market to evaluate pricing, costs and substitution between its own products. All orders are assumed ultimately settled, with recovery from returned devices realized later and expected warranty expenses included for retained orders.

**Exhibit 14    Legacy and upgraded earbud inputs｜same market, per initial order; Unit: USD/order, %**

| Item | Legacy model | Upgraded model (base) |
| --- | ---: | ---: |
| List price | 69 | 129 |
| Actual sales discount | 15% | 15% |
| Channel deduction on retained sale | 12% | 12% |
| Full-refund return rate | 6% | 9% |
| Manufacturing and packaging cost | 24 | 49 |
| Outbound fulfillment per initial order | 3 | 4 |
| Compliant recovery proceeds per returned unit | 10 | 25 |
| Handling per returned unit | 4 | 5 |
| Expected warranty probability on retained order | 3% | 4% |
| Net cost per warranty case | 15 | 35 |

Source: Author’s scenario inputs for legacy and upgraded models in one market.

All parameters are author assumptions. Price, costs, returns and warranty levels are independent inputs; although the $129 price coincides with a publicly launched model, no actual brand-level sales or costs are used. New fixed spending of $1.2 million comprises additional design, engineering validation and launch activities attributable to the upgraded product. Legacy model spending already incurred and common fixed operations that remain unchanged are excluded from incremental spending. The model excludes settlement timing, inventory turnover, taxes and the cost of capital.

On an initial order basis, let P be the list price, d the discount, f the channel deduction, r the return rate, C manufacturing cost, L fulfillment, G returned-device recovery proceeds, H handling cost, w the warranty probability for retained orders and K the net cost per warranty case. Then:

Contribution per order = (1−r)×P×(1−d)×(1−f)+r×(G−H)−C−L−(1−r)×w×K.

Assume that the percentage channel charge is refunded in full on a refunded transaction, and returned-device recovery is eventually realized from compliant disposal or resale after associated costs. Every initial order incurs manufacturing and fulfillment. Expected warranty costs apply only to retained orders. These rules provide a consistent expected-contribution calculation for both products.

**Exhibit 15    Base upgrade unit contribution and incremental orders｜Unit: USD/initial order, orders, USD**

| Indicator | Legacy model | Upgraded model |
| --- | ---: | ---: |
| Expected net retained sales receipt/order | 48.52 | 87.81 |
| Expected net returned-device recovery/order | 0.36 | 1.80 |
| Manufacturing, packaging and fulfillment/order | 27.00 | 53.00 |
| Expected warranty allowance/order | 0.42 | 1.27 |
| Expected contribution/order | 21.45 | 35.33 |
| Initial upgraded-model orders | — | 60,000 |
| Expected retained upgraded orders | — | 54,600 |
| Displaced brand legacy-model initial orders | — | 36,000 |
| Net additional brand initial orders | — | 24,000 |

Source: Author’s calculations using the price, cost and substitution inputs in Exhibit 14.

In the base case, expected contribution per initial order is $35.33372 for the upgraded product and $21.45228 for the legacy model. With 60,000 initial upgrade orders, assuming 60% displace counterfactual orders for the brand's own legacy product, the brand gains 24,000 net initial orders. The upgraded model generates approximately $2.1200 million of contribution and displaces approximately $772,300 of legacy contribution. Incremental portfolio contribution per initial upgrade order is 35.33372−60%×21.45228, approximately $22.46. After $1.2 million of additional fixed spending, incremental contribution is $147,741.12.

Break-even for the upgrade therefore uses incremental portfolio contribution per upgrade order as the denominator. Under the base parameters, at least 53,423 initial upgrade orders are needed (rounded up), or approximately 89.04% of the planned 60,000. Incremental portfolio contribution accounts for earnings displaced from the legacy product, making it the relevant denominator for the new product’s break-even volume.

**Exhibit 16    Incremental contribution of upgraded earbuds under sales and cost scenarios｜After USD 1.2 million additional fixed spending; Unit: USD 10,000**

![Incremental portfolio contribution across upgrade scenarios](assets/premium-scenarios.en.svg)

Source: Author’s scenarios varying volume, discount, substitution and cost from Exhibits 14–15, after incremental fixed expenditure.

The chart compares portfolio contribution after fixed spending. Deeper discounts, higher return and warranty pressure, greater substitution for the brand's legacy model and lower demand each produce negative incremental contribution under the specified inputs. The improved-execution case combines improvements in price realization, quality, cost and independently acquired demand.

**Exhibit 17    Sensitivity of key assumptions and break-even initial upgrade orders｜Unit: %, USD/order, orders, USD 10,000**

| Scenario | Upgrade orders | Discount / returns | Own-model substitution | Upgraded contribution/order | Break-even orders | Incremental contribution |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base | 60,000 | 15% / 9% | 60% | 35.33 | 53,423 | +14.77 |
| Deeper discount | 60,000 | 25% / 9% | 60% | 25.00 | 98,912 | −47.21 |
| Return and warranty stress | 60,000 | 15% / 18% | 60% | 27.71 | 80,846 | −30.94 |
| More own-model substitution | 60,000 | 15% / 9% | 85% | 35.33 | 70,179 | −17.40 |
| Improved execution | 60,000 | 10% / 6% | 45% | 46.25 | 32,790 | +99.58 |
| Lower demand | 40,000 | 15% / 9% | 60% | 35.33 | 53,423 | −30.15 |

Source: Author’s break-even order calculations using the inputs in Exhibits 14–16.

Return and warranty stress also increases assumed warranty probability among retained units from 4% to 7%; improved execution assumes manufacturing and packaging cost of $46 per unit and a 3% warranty probability. Other parameters remain at base values. Contributions are calculated using unrounded inputs.

If discounts deepen from 15% to 25%, the same 60,000 initial orders generate approximately $25.00 of upgraded-product contribution per order. Portfolio break-even requires 98,912 orders and incremental contribution falls to negative $472,100. At an 18% return rate and 7% warranty probability, incremental contribution falls to negative $309,400. Even with an unchanged $35.33 contribution per upgraded order, 85% substitution for legacy orders results in negative $174,000 of incremental contribution. Conversely, stronger price realization, lower production cost, quality and additional independent demand can jointly improve the return on a new product.

At the planned 60,000 initial upgrade orders, with other base inputs held constant, break-even allows a maximum own-model substitution rate of approximately 71.48% or average discount of approximately 17.38%, calculated separately holding the other parameter fixed. Product teams should establish targets for realized price, returns and warranty before launch, and estimate independent demand through matched customer groups, stores, or phased marketing tests. Actual portfolio contribution and inventory funding should then guide production and advertising investment.

**Joint discount and substitution threshold.** The separate limits of 17.38% discount and 71.48% own-model substitution cannot both be treated as acceptable targets. With a 17% discount and 70% substitution, both independently below their respective limits, each upgrade order contributes $33.267656. Across 60,000 orders, after subtracting displaced legacy contribution and $1.2 million fixed spending, incremental contribution is −$104,936.40. At the 17% discount, break-even requires substitution of no more than about 61.85%. Pilot sales should establish realized discounts and customers’ counterfactual purchase choices rather than treating all buyers as new customers. The joint condition is upgrade contribution per order ≥ $20 + substitution rate × $21.45228.

## 08　Conclusions and Outlook

From a market perspective, overall TWS shipments declined in Q3 2026, while open-ear, semi-in-ear and the $100–149 price band grew strongly. The same Omdia data indicate new wearing arrangements and broader access to features can create structural demand opportunities. Strengthening those usage occasions requires ongoing investment in product definition, acoustics, accessories and services.

From a supply-chain and operating perspective, Bestechnic's smart Bluetooth category has higher average revenue per chip than ordinary Bluetooth, and its new audio chips have entered different stages of batch customer application. Edifier's headphone gross margin rose slightly in H1 2026, while absolute gross profit fell. In a maturing market, businesses increasingly need to assess whether price and effective sales volume can sustain operating gains together. Competition may center on high-quality essential functions, specific users' needs, post-shipment usage and software compatibility.

The author scenario further illustrates how brand-wide demand and price realization shape the return. At 60,000 initial upgrade orders and 60% substitution for existing own-brand products, incremental portfolio contribution is approximately $22.46 per order, or $147,700 after additional fixed spending, with break-even at 53,423 orders. At a 25% transaction discount, incremental contribution drops to negative $472,100; at 85% own-model substitution, it falls to negative $174,000. A higher price therefore needs actual independent demand, realized selling prices, quality and sustainable service costs to create economic value.

The hypothetical list-price gap between $69 and $129 belongs to two configurations of the same brand: $60 is an input to feature-upgrade and portfolio economics, not an estimate of brand premium. Recalculate break-even jointly if discount and substitution change.

**Exhibit 18    Commercial verification from product approval through scaled production**

| Phase | Verification focus | Decision basis |
| --- | --- | --- |
| Demand validation | Usage occasions and purchase motives within a price tier | Independent new demand, fit feedback, price sensitivity |
| Technical definition | Wearing, ANC, calls, connectivity and battery | Comparable tests, feature applicability and quality |
| Small-batch sales | Realized transactions, refunds and warranty | Net receipts per order, return reasons, expected warranty cost |
| Scale production | Channel sell-through and subsequent replenishment | SKU contribution, incremental portfolio gross profit and inventory |
| Generational upgrades | Compatibility, spare parts and ongoing service | Repeat purchase, legacy product substitution and cash collection |

Source: Author’s proposed development and commercial checks.

In the near term (approximately one year), businesses should prioritize concrete consumer needs, using semi-in-ear ANC, open-ear exercise and extended office use as validation cases. As ANC reaches more wearing forms, actual comfort, calling and endurance become important factors in replacement decisions. Marketing materials should align with test conditions, and device compatibility and regional feature availability should be verified before launch.

In the medium term (approximately 1–3 years), cost improvements should cover the full product chain. For chip suppliers, R&D investment, volume shipments of customer models and reuse across future generations can support greater operating scale. For brands, acoustic and structural design, procurement, process quality, returns and after-sales service affect sustainable profit. Tracking sales, costs, refunds, repeat purchases and inventories by model and channel can create a continuous feedback loop between design and cash collection.

In the long term (more than 3 years), frequently worn earbuds may increasingly support voice interaction, real-time language assistance and specific health functions. Sustained use of more complex functions requires attention to power consumption, data protection, regulatory requirements and maintenance. For investors and enterprises, a meaningful brand premium should be evident not only in launch prices but also in consumers' willingness to keep using the product, reasonable incremental portfolio contribution and the quality of operating funds generated by sales.

## Research Scope and Notes

The report uses public market research, manufacturer, listed-company, standards and regulatory materials available by December 2026. Shipments follow source definitions; forecasts and historical estimates are separated. Financial categories and consolidation scopes follow disclosures. Battery and ANC conditions differ by manufacturer; product prices are specific-market launch or regular reference prices. The generic brand scenario measures expected contribution per initial order after returns, recovery, warranty and legacy substitution on eventual settlement, rather than statutory profit, cash flow or a forecast of a specific company. Source tables and formulas accompany the report.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [Omdia: Global smart personal audio shipments fall in 3Q26](https://omdia.tech.informa.com/pr/2026/dec/global-smart-personal-audio-shipments-fall-in-3q26-as-wireless-headphones-surge-17point1percent), 2026-12-09, Opening; TWS price tiers and form factors.

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [Omdia: OWS shipments grow 12% as TWS market remains broadly flat in 2Q26](https://omdia.tech.informa.com/pr/2026/sep/ows-shipments-grow-12percent-as-tws-market-remains-broadly-flat-in-2q26), 2026-09-17, Market opening; OWS form factor and forecast.

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Apple: AirPods 5 introduction](https://www.apple.com/newsroom/2026/09/apple-introduces-airpods-5-with-best-in-class-open-ear-active-noise-cancellation/), 2026-09-09, Prices, ANC, wireless charging case, footnotes 1–5.

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Apple: AirPods 5 technical specifications](https://www.apple.com/airpods-5/specs/), 2026 (accessed 2026-12-24), Audio, Controls, Weight, Battery, tests and connectivity.

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [Apple: AirPods Pro 3 introduction](https://www.apple.com/newsroom/2025/09/introducing-airpods-pro-3-the-ultimate-audio-experience/), 2025-09-09, Pricing, ANC, hearing and workout functionality; footnote 1.

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [Apple: AirPods Pro 3 technical specifications](https://www.apple.com/airpods-pro/specs/), accessed 2026-12-24, Audio, Charging Case, Battery, Accessibility.

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [Huawei: HUAWEI FreeClip 2 specifications (Singapore)](https://consumer.huawei.com/sg/headphones/freeclip2/specs/), accessed 2026-12-24, Weight, battery life and test notes, audio technology, ingress protection.

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [Shokz: OpenFit 2+ US official product page](https://shokz.com/products/openfit2plus), accessed 2026-12-24, Product comparison, FAQs, prices and 45-day return policy.

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [IEC: IEC 60268-24:2023 active acoustic noise cancelling characteristics](https://webstore.iec.ch/en/publication/67683), 2023, Public standards abstract.

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [IEC: IEC 60268-7:2025 headphones and earphones](https://webstore.iec.ch/en/publication/86573), 2025, Public standards abstract.

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Bluetooth SIG: LE Audio](https://www.bluetooth.com/learn-about-bluetooth/feature-enhancements/le-audio/), accessed 2026-12-24, LC3; Multi-Stream; Broadcast Audio.

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Bestechnic: 2025 annual report](https://static.cninfo.com.cn/finalpage/2026-03-27/1225037702.PDF#page=31), 2026-03-27, PDF p31 product sales and cost; production/sales/inventory.

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [Bestechnic: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-20/1225482811.PDF#page=16), 2026-08-20, PDF pp16–18, technical progress.

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [Edifier: 2025 annual report](https://disc.static.szse.cn/disc/disk03/finalpage/2026-03-28/a461baa6-7621-4841-acae-66eb4975f643.PDF#page=16), 2026-03-28, PDF pp16–17,136 (printed pp15–16,135).

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [Edifier: 2025 interim report](https://static.cninfo.com.cn/finalpage/2025-08-29/1224604284.PDF#page=17), 2025-08-29, PDF pp16–17,103 (printed pp15–16,102).

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [Edifier: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-20/1225483399.PDF#page=13), 2026-08-20, PDF pp7,11–14,39–40,102–104 (printed pp6,10–13,38–39,101–103).

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [Apple: FY2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm), 2026-11-03, pp26,39; Business: Products.

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [US FDA: Authorization of first OTC hearing aid software](https://www.fda.gov/news-events/press-announcements/fda-authorizes-first-over-counter-hearing-aid-software), 2024-09-12, Authorization scope; clinical study.

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [Apple: AirPods Pro hearing health feature availability](https://www.apple.com/airpods-pro/feature-availability/), accessed 2026-12-24, Feature-specific country/region lists and compatibility.

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [Apple Support: Get started with next generation of Apple Intelligence](https://support.apple.com/en-us/121115), 2026 (accessed 2026-12-24), Live Translation; feature and device support.

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [US FDA: De Novo Classification Request for Hearing Aid Feature DEN230081](https://www.accessdata.fda.gov/cdrh_docs/reviews/DEN230081.pdf#page=9), 2024 (authorization 2024-09-12), PDF pp1,9–14.

## Related Regulatory and Exchange Filings

- [Bestechnic: 2025 annual report](https://static.cninfo.com.cn/finalpage/2026-03-27/1225037702.PDF#page=31)
- [Bestechnic: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-20/1225482811.PDF#page=16)
- [Edifier: 2025 annual report](https://disc.static.szse.cn/disc/disk03/finalpage/2026-03-28/a461baa6-7621-4841-acae-66eb4975f643.PDF#page=16)
- [Edifier: 2025 interim report](https://static.cninfo.com.cn/finalpage/2025-08-29/1224604284.PDF#page=17)
- [Edifier: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-20/1225483399.PDF#page=13)
- [Apple: FY2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm)
- [US FDA: Authorization of first OTC hearing aid software](https://www.fda.gov/news-events/press-announcements/fda-authorizes-first-over-counter-hearing-aid-software)
- [US FDA: De Novo Classification Request for Hearing Aid Feature DEN230081](https://www.accessdata.fda.gov/cdrh_docs/reviews/DEN230081.pdf#page=9)

## Image credit

[Second generation AirPods](https://commons.wikimedia.org/wiki/File:Second_generation_AirPods.jpg)[ · Gameplay010unused](https://commons.wikimedia.org/wiki/User:Gameplay010unused)[ · CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped and resized. Photograph of second-generation AirPods in their charging case, illustrating the true-wireless earbud form factor.

