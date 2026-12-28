# Consumer AI Smart Glasses: Commercialization and Everyday Utility

By Weltin Shao　｜　Data as of December 2026

Keywords: AI smart glasses, optical fitting, audio glasses, near-eye displays, user retention, unit economics

[中文](README.md) · [Download PDF](output/ai-smart-glasses-report-en.pdf) · [Main model Excel](output/ai_smart_glasses_evidence.xlsx) · [Supplemental calculations (sheet “G1 and G2 眼镜”): orders, paid months and returns](../../output/Batch5-R2-decision-calculations.xlsx) · [Source log](source_log.csv)

## 01　Market Structure and the Basis for Growth

Smart glasses are bringing some interactions that used to take place on phones, earphones and cameras into the wearer's field of view and acoustic environment. Unlike most electronic devices, they are also optical products. Consumers therefore consider not only AI features, but how long the glasses can be worn, whether they accommodate their vision needs, whether functions work in their region and whether those functions offer a compelling alternative to devices they already own.

Public shipment statistics show both growth and differentiation. Counterpoint Research reports that worldwide AI glasses shipments, including both display-less AI glasses and AR and AI glasses, rose 263 percent year over year in the first half of 2026. Display-less devices represented 96 percent of shipments within that definition. A broader market that also includes headsets and other lightweight glasses responds to a different mix of product cycles and demand. [\[1\]](#user-content-ref-1)

**Exhibit 01    Smart eyewear trackers cover different product populations｜Actual shipments in 2026; Unit: million units, %**

| Tracker and population | Reported shipments or growth | Scope |
| --- | --- | --- |
| Counterpoint: all AI glasses, H1 | +263% year over year | Display-less AI glasses and AR and AI glasses |
| Counterpoint: display-less AI glasses | 96% of this market; +258% year over year | AI functions delivered primarily through audio and voice |
| Counterpoint: AR and AI glasses | +449% year over year | Growth from a comparatively small base |
| IDC: broader smart eyewear, Q3 | 4.085 million units; −7.9% year over year | Lightweight glasses and headsets |
| IDC: lightweight glasses / headsets within that total | 3.578 / 0.507 million units | Components of the same quarterly total |

Sources: [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2). Counterpoint Intelligent Eyewear Market Tracker, H1 2026 public release; IDC’s December 22, 2026 release covering the third quarter.

IDC's third-quarter total of 4.085 million comprises 3.578 million lightweight glasses and 507,000 headsets. Counterpoint's first-half growth rate covers a different population and period. Businesses assessing a sales opportunity should identify the product they plan to offer, then track shipments, retail sales and inventory within a consistent category. Shipments reflect the flow of products into distribution channels. Consumer use can be assessed further through completed fittings, activation, continued wear and successful tasks.

Potential buyers broadly include people who want audio and interaction capabilities in glasses they would otherwise wear, and people willing to add an electronic device for hands-free capture, visual assistance or a particular AI application. The former group expects the comfort and optical utility of ordinary eyewear. The latter needs enough incremental value to justify owning another device alongside a phone and earphones. These motivations affect product configuration, retail delivery and after-sales support.

## 02　Product Types and Hardware Trade-offs

Current products differ mainly in how they obtain information and communicate it to users. Display-less glasses can interact through sound, with some models adding a camera for capture or visual assistance. Other products incorporate a near-eye display: a small optical display system that presents information in the wearer's view. Such a system must provide usable clarity and viewing geometry without undermining comfort during ordinary wear.

**Exhibit 02    Distinct combinations of features define multiple product lines｜Meta’s US launch specifications; Unit: US$/pair or set, hours, grams**

| Product and launch date | Camera and display | Launch starting price | Manufacturer-rated battery life per charge |
| --- | --- | ---: | ---: |
| Ray-Ban Meta Audio, September 23, 2026 | Camera-free audio and voice AI; stated weight 43 g | 349 | Up to 12 hours |
| Ray-Ban Meta Gen 2, September 17, 2025 | Hands-free capture, 3K video; no display | 379 | Up to 8 hours of typical use |
| Ray-Ban Meta Gen 3, September 23, 2026 | 12 MP camera, 3K video; no display | 449 | Up to 9 hours |
| Meta Ray-Ban Display, US retail launch September 30, 2025 | In-lens display and camera; includes Neural Band | 799 | Up to 6 hours of mixed use |

Sources: [\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6)[\[21\]](#user-content-ref-21). Meta's announcements and official product information. Prices are historical US launch starting prices; battery ratings reflect the manufacturers' respective usage and testing definitions.

Meta's 2026 Audio product removes the camera and provides music, calls and voice AI through open-ear speakers and microphones. The published battery rating is up to 12 hours per charge. Gen 3 retains capture and raises the stated battery life to nine hours, serving users who value spontaneous capture and visual questions. Display adds color information in the right lens. Its launch bundle also includes a wrist-worn input device; the additional purchase price therefore reflects more than the display itself.

These products address different combinations of needs. Where calls, listening and voice responses are the main tasks, a camera or display does not automatically provide additional consumer value. Where a user frequently needs a preview, short text or directions, an in-lens display can reduce the need to retrieve a phone. Product teams should identify functions that deliver repeatable benefits in actual tasks, then allocate weight, power and manufacturing cost to those functions.

**Exhibit 03    Product examples from Chinese brands and binocular display designs｜Manufacturer specifications; Unit: RMB/pair, grams, hours**

| Product | Published configuration | Pricing or wear considerations |
| --- | --- | --- |
| First-generation Xiaomi AI Glasses | Launched in mainland China in June 2025; open-ear audio and AI, stated weight 40 g and battery life 8.6 hours | Launch starting price RMB 1,999 |
| Huawei AI Glasses | Specific titanium semi-rimless frame: 35.5 ± 1 g without demo lenses, 40.5 ± 1 g with them; 12 MP ultra-wide camera | Manufacturer's 12-hour mixed-use rating; prescription lens weight can vary |
| RayNeo X3 Pro | Binocular full-color MicroLED displays; stated weight approximately 76 g | Visibility depends on lighting, fit and individual eyesight |
| Meta Ray-Ban Display | Monocular 600 × 600 pixel color display in the right lens | Suitability of the monocular image and prescription configuration should be checked |

Sources: [\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9)[\[10\]](#user-content-ref-10). Xiaomi Q2 2025 earnings presentation, PDF p. 19; official product and specification pages from Huawei, RayNeo and Meta.

A near-eye display requires space and power for optics, processing and image generation while maintaining readability. Monocular and binocular approaches have different fitting and viewing implications; display count or resolution alone cannot establish suitability. For an optical supplier, competitiveness ultimately rests on readability within specified prescription and lighting conditions, assembly consistency and delivered cost. For a device brand, display, capture and voice functions must also operate within battery and thermal constraints.

**Exhibit 04    Battery claims should be tied to actual tasks｜Huawei AI Glasses mixed battery test; Unit: hours, minutes, events**

| Activity | Volume in the manufacturer's mixed-use test |
| --- | ---: |
| Continuous music playback | 3 hours |
| Continuous voice calls | 30 minutes |
| Photos | 8 |
| Continuous video recording | 9 minutes |
| Continuous video call / livestream | 4 minutes |
| Voice queries / image queries | 4 each |
| Published mixed-use battery life | 12 hours |

Sources: [\[9\]](#user-content-ref-9). Huawei AI Glasses product page, footnote 5. Test conditions include a full charge, 25°C ambient temperature, indoor lighting, 50% volume and factory default settings.

Huawei's published test gives specific workloads for calls, music, capture and AI interactions. The 12-hour rating describes this combination and its remaining light-use or idle intervals. Continuous capture or AI queries should be measured separately against the same workload. Other manufacturers may choose different workloads and conditions. A commuter test could fix volume, connection and number of queries. For a consumer who depends on displayed prompts, the test should also include display time and readability. Comparisons using the same tasks, charging frequency and wear conditions are more informative about the benefit delivered by incremental hardware cost.

## 03　Optical Fitting and Retail Delivery

Smart glasses must be marketed and supported as both electronic products and eyewear. For consumers who need correction for myopia or astigmatism, frame size, lens weight and prescription suitability can determine whether the product remains wearable. Optical brands can use their existing fitting expertise and lens supply networks to reduce the friction between initial selection and regular use.

**Exhibit 05    Fitting and purchase conditions｜Official retail policies and product limits; Unit: diopters, US$, working days**

| Product or service | Published delivery conditions | Business implication |
| --- | --- | --- |
| Meta Ray-Ban Display US prescription option | Single-vision lenses, total power (SPH + CYL) from −4.00 to +4.00; additional US$200, total US$999 | Prescription eligibility must be checked; lens and bundled wrist device affect transaction value and delivery |
| Meta Ray-Ban Display purchasing and demonstration | Available online or through authorized retailers; an in-person display and fit check is recommended, not mandatory for every purchase | Retail personnel and demonstration resources provide fitting, experience and support |
| Huawei AI Glasses custom lenses | Paid online service requires a prescription; fitting also available through supported stores or third parties. Custom lenses are expected to ship in 2–10 working days and do not qualify for seven-day no-reason returns for non-quality issues | Prescription accuracy, lens completion time and responsibility for custom-product support must be clear |

Sources: [\[6\]](#user-content-ref-6)[\[12\]](#user-content-ref-12)[\[20\]](#user-content-ref-20). Meta product FAQ and prescription pages; Huawei's AI Glasses fitting guide. The exact service scope depends on product, sales channel and region.

Fitting matters particularly for near-eye displays: customers need to see both their physical surroundings and the displayed information clearly. An incompatible prescription, unsuitable temple fit or uncomfortable monocular image can cause a purchaser to stop using the device or seek a return. Brands should track trials, prescription confirmation, delivery and support separately, then expand stores or staffing as actual orders justify it.

As of the research cutoff, Meta's help page lists the United States, Canada, United Kingdom, France, Germany and Italy as supported markets for Display and its accompanying band. Other models and features have separate geographic conditions. Availability of a device in one country does not establish equivalent availability of all languages, AI functions or communication features. A regional rollout should check retail availability, fitting services, connectivity and software functionality together. [\[11\]](#user-content-ref-11)

**Exhibit 06    Consumer subsidies can reduce the initial purchase barrier｜China’s 2026 policy, illustrative eligible transactions; Unit: RMB, %**

| Eligible final price after other discounts | 15% calculation | Subsidy capped at RMB 500 | Illustrative consumer payment |
| ---: | ---: | ---: | ---: |
| 1,999 | 299.85 | 299.85 | 1,699.15 |
| 3,000 | 450.00 | 450.00 | 2,550.00 |
| 4,000 | 600.00 | 500.00 | 3,500.00 |
| 6,000 | 900.00 | 500.00 | 5,500.00 |

Sources: [\[13\]](#user-content-ref-13). Notice of December 31, 2025 issued by the Ministry of Commerce and four other departments, Section I. The calculations assume that the product, transaction and consumer satisfy applicable eligibility requirements.

Under the national policy effective in 2026, eligible smart glasses and other designated devices with a final selling price no greater than RMB 6,000 receive a 15-percent subsidy, capped at RMB 500 per item and one subsidized item per consumer per category. For an eligible transaction, the cap is reached at a final price of about RMB 3,333.33. At an assumed final price of RMB 1,999, the subsidy equals RMB 299.85, reducing the initial outlay. This policy applies to eligible individual transactions. Retailers should distinguish subsidized orders, ordinary sales, payments and returns when determining whether buyers continue to use the product after a price incentive.

## 04　Company Performance and Revenue Structure

Public operating evidence comes from companies with different business models. An eyewear retailer can report product-category and channel performance, while a platform company may also sell virtual reality equipment and related content. Understanding what each disclosed figure covers allows investors to examine whether new devices have begun producing revenue and what they contribute to their respective businesses.

**Exhibit 07    Wearables are generating a distinct revenue stream｜EssilorLuxottica Wearables; Unit: € million**

![EssilorLuxottica quarterly wearables revenue from Q1 2025 to Q3 2026](assets/el-wearables-revenue.en.svg)

Sources: [\[14\]](#user-content-ref-14). EssilorLuxottica Q3 2026 revenue release, PDF p. 6. Wearables includes AI glasses and Nuance Audio.

EssilorLuxottica separately reports wearables revenue in its third-quarter 2026 release. Category revenue increased from €402 million in the third quarter of 2025 to €486 million in the third quarter of 2026. The displayed euro amounts imply growth of about 20.90 percent; the company reported 20 percent at constant exchange rates. The category produced €1,091 million in the fourth quarter of 2025. In the first three quarters of 2026, it generated €405 million, €370 million and €486 million, respectively; the release gives a cumulative €1,261 million for those three quarters. Adding the displayed quarters for the first nine months of 2025 gives €704 million. The published 2025 full-year amount is €1,796 million, with a €1 million rounding difference relative to the sum of the displayed quarterly amounts.

The €486 million quarterly figure combines revenue from AI glasses and Nuance Audio hearing-assistance glasses. Isolating AI-glasses revenue, retail unit sales or margin requires separate product disclosures. Quarterly results can reflect consumer demand, holiday sales, launch timing, product mix and supply. Brands and retailers should combine them with end-customer transaction and after-sales data to assess the durability of growth.

**Exhibit 08    Wearables revenue and the broader optical retail network｜EssilorLuxottica; Unit: € million, %, stores**

| Measure | Q3 2025 | Q3 2026 |
| --- | ---: | ---: |
| Group revenue | 6,867 | 7,486 |
| Wearables revenue | 402 | 486 |
| Wearables as share of group revenue (calculated) | 5.85% | 6.49% |
| Direct to Consumer revenue | 3,644 | 4,093 |
| Q3 2026 constant-currency DTC growth / comparable-store growth | — | +10.6% / +6.8% |
| Group stores (year-end 2025 / September 2026) | 17,750 | 19,709 |

Sources: [\[14\]](#user-content-ref-14). Revenue release, PDF pp. 1–2, 4 and 6. Store counts refer to the two stated dates and include corporate, franchise and licensed stores.

Wearables increased from approximately 5.85 percent to 6.49 percent of EssilorLuxottica's third-quarter group revenue. Its Direct to Consumer revenue also rose from €3,644 million to €4,093 million, up 10.6 percent at constant exchange rates. These retail results span conventional optical eyewear, sunglasses and other products and services. The total number of stores is not a count of outlets that demonstrate or fit AI glasses. The financial and distribution figures show that an established optical network can provide trial, fitting and retail infrastructure. Asia-Pacific store count increased from 1,682 to 3,632; the release notes that consolidating Top Charoen, an optical network of almost 2,000 stores in Thailand, supported the results. Network size should be considered alongside acquisition effects and comparable-store sales. The efficiency of a new product rollout then depends on how many completed transactions and deliveries equipped, trained and supported stores generate.

**Exhibit 09    Platform revenues must be read at their disclosed segment scope｜Meta Reality Labs; Unit: US$ million**

| Measure | Q3 2025 | Q3 2026 | First 9 months 2025 | First 9 months 2026 |
| --- | ---: | ---: | ---: | ---: |
| RL revenue | 470 | 443 | 1,252 | 1,276 |
| RL operating income / (loss) | −4,432 | −4,129 | −13,171 | −12,775 |

Sources: [\[15\]](#user-content-ref-15). Meta Q3 2026 Form 10-Q, segment information on printed p. 32 and management discussion on printed p. 45.

Meta states that third-quarter 2026 Reality Labs revenue fell approximately 6 percent year over year because lower Quest sales were partly offset by higher AI glasses sales. Revenue for the first nine months increased approximately 2 percent, as higher AI glasses sales were partly offset by lower Quest sales. Reality Labs encompasses multiple hardware, software and content businesses, and the losses in the table refer to the entire segment. Evaluating AI glasses individually would require revenues and manufacturing, distribution and software costs for those products, together with the investments allocated to longer-term development and other products.

Both companies report growth in eyewear-related sales within their respective business scopes. The optical company reflects a combination of products and retail channels, and the platform company reflects equipment, services and system investments. Their revenues involve different currencies, recognition boundaries and potentially different stages of the same supply chain. Each company's disclosed measures should therefore serve its own operating analysis.

## 05　Use Value, Retention and Privacy

Whether consumers keep wearing smart glasses depends on the recurring value of actual tasks. Display-less products can deliver voice and open-ear audio without requiring additional hand movements. Cameras can support capture and visual questions from the wearer's point of view, while near-eye displays can present text, directions and other brief information. The utility of each function also depends on battery life, network connections, supported software and surrounding conditions.

**Exhibit 10    Evaluating recurring value through actual consumer tasks**

| Common, lawful consumer task | Outcome to record | Commercialization relevance |
| --- | --- | --- |
| Listening, answering calls, voice requests | Completion rate, sustained use, false activations and recognition amid background noise | Determine whether glasses can replace some earphone or phone interactions |
| Personal capture and permitted visual questions | Proportion of usable photos or answers, response time, whether users deliberately return to the feature | Verify that camera and AI services deliver repeated value |
| Directions, text and brief prompts | Readability in safe settings, number of checks, power consumed and continued need to retrieve a phone | Assess whether a display makes the task meaningfully easier |
| Everyday extended wear | Actual wear time, charging habits, fitting satisfaction and discontinuation due to discomfort | Identify causes of retention and returns |

Source: Author’s user-research framework.

A new product should track the original retail purchase, completed pairing, first-week or first-month activation, successful tasks and sustained use separately. Logins and device starts are indicators of onboarding, but successful recurring tasks provide more evidence of utility. This report defines an “effectively active” user as someone completing at least one intended, permitted and successful task within the defined month. Ongoing retention should follow the same cohort and definition. Paid adoption should correspond to the period for which a user actually purchases a service.

Smart glasses and AI assistants may also process capture data, voice and information about people nearby. Meta's privacy page describes the visible Capture LED for photos and videos captured to the user's gallery. Meta's AI Glasses Voice Privacy Notice, effective December 16, 2026, explains that applicable Meta AI or Muse voice services process interaction recordings and transcripts and may use trained human reviewers to improve products. Ordinary voice interactions and related data may be stored for up to one year; interactions detected as false wakes are deleted within 90 days after detection. Users can delete applicable interaction records through the relevant app. Ray-Ban Stories has separate voice-recording storage terms. [\[16\]](#user-content-ref-16)[\[17\]](#user-content-ref-17)

**Exhibit 11    Privacy controls extend across devices, services and support｜Published rules and author's control framework**

| Stage | Relevant published condition or principle | Outcome to verify |
| --- | --- | --- |
| Gallery capture and bystanders | Visible capture indicators; respect others' reasonable expectations of privacy | Indicators function, users know when recording is underway and can stop |
| Voice and image processing | Communicate purpose, data types, server processing, retention and permissions | Users can understand processing and have applicable data management and deletion options |
| Accounts, fitting and support | Prescription, identity and account details collected for necessary purposes with access and retention rules | Privacy controls align with support processes, compliance review and deletion |
| Particular workplaces and public settings | Understand site rules, applicable law and relevant requirements for permission | Users and operators can determine when use is permitted and when capture should stop |

Sources: [\[16\]](#user-content-ref-16)[\[17\]](#user-content-ref-17)[\[18\]](#user-content-ref-18)[\[19\]](#user-content-ref-19). Meta privacy page and AI Glasses Voice Privacy Notice effective December 16, 2026; China's Personal Information Protection Law, Articles 4, 6, 7, 13, 17, 28–29; EU GDPR, Articles 5, 6, 9 and 13. This is a design and compliance framework; specific requirements depend on the jurisdiction and setting.

China's Personal Information Protection Law and the EU GDPR establish principles for lawful, necessary and transparent processing of personal information. For smart glasses, commercialization must address these issues across both the device and backend services. Where prescriptions or other records constitute sensitive health information, companies should verify the necessary purpose, safeguards, consent or other legally applicable processing grounds under the specific requirements of the relevant law. China's PIPL and the EU GDPR set out dedicated rules for such data. Consumers can choose camera-free audio devices or use capture functions in lawful settings with the necessary permission. Clear capture indications, understandable account controls and purpose-specific data practices reduce ambiguity and support adoption in different consumer settings. Actual processing, notices and cross-border obligations must be assessed under the applicable law and business conditions.

## 06　Hardware Sales and Service Unit Economics

Smart glasses operating costs include hardware and retail delivery as well as cloud services, updates and customer support after purchase. To illustrate how pricing, returns, continued activity and payments affect the operating outcome, this section uses a hypothetical integrated brand and retail operator and one customer cohort. It sets an assumed pretax price of US$379 using the September 17, 2025 Ray-Ban Meta Gen 2 launch starting price as a numerical benchmark. All hardware costs, returns, activity, fitting and service payment rates are author assumptions. [\[3\]](#user-content-ref-3)

**Exhibit 12    Hardware and retail assumptions for the initial cohort｜Unit: US$, orders, %**

| Item | Base assumption |
| --- | ---: |
| Initial orders / pretax price per pair | 1,000 / $379 |
| Return rate | 8% |
| Hardware cost for every initially shipped unit | $190 |
| Channel, payment and fulfillment cost per kept order | $54 |
| Warranty-related cost per kept order | $18 |
| Recoverable amount per returned unit / reverse-processing expense | $90 / $12 |
| Optical add-on share among kept orders | 30% |
| Incremental fitting revenue / cost per fitting | $100 / $85 |
| Project fixed expenditure assigned to cohort | $100,000 |

Source: Author’s scenario inputs for initial orders, returns and fitting.

The model assumes that a returned purchase receives a full hardware-price refund, while every initially shipped unit incurs its entire manufacturing cost. Recoverable value is assumed to be realized during the study horizon and the reverse-processing charge is paid separately. For retained purchases that include a fitting add-on, the modeled operator receives the incremental fee and pays its associated cost. Thus, 1,000 orders yield 920 kept orders, 80 returns and approximately 276 optical add-ons. The modeled fitting charge is an independent assumption, distinct from the actual Display prescription increment.

**Exhibit 13    Activity and service payment assumptions｜Unit: %, US$/user-month**

| Item | Base case | Higher activity alternative |
| --- | ---: | ---: |
| First-month activation among kept orders | 80% | 90% |
| Conditional continuation each subsequent month | 88% | 94% |
| Cloud cost per effective active user-month | 3 | 3 |
| Subscription revenue / incremental cost per paid month | 8 / 1 | 8 / 1 |
| Paid share of effective active user-months | 10% | 10% |

Source: Author’s 12-month cohort assumptions for activity and paid use.

An effective active user-month is the monthly count of users completing an intended successful task under the specified definition. With a constant conditional continuation rate and no reactivation or new users, let K denote kept orders, a first-month activation and s monthly continuation. Effective active users in month m are A_m = K × a × s^(m−1), where the exponent m−1 applies only to the continuation rate s. Adding months 1 through 12 gives total expected effective active user-months.

**Exhibit 14    Higher retention generates more effective service use｜Same 1,000 orders and 8% return rate; Unit: expected users**

![Expected effective active users under base and higher-activity scenarios across twelve months](assets/cohort-active.en.svg)

Source: Author’s monthly cohort calculations using the order, activation and retention inputs in Exhibits 12–13.

In the base case, 920 kept orders yield 736 expected effective users in month one, and approximately 180.38 in month twelve, totaling approximately 4,810.55 effective active user-months. Raising first-month activation to 90 percent and conditional continuation to 94 percent yields 828 in month one, about 419.21 in month twelve and approximately 7,232.30 effective active user-months. These expected values illustrate the link between retention and demand for service resources; observed consumer use may follow a different path.

**Exhibit 15    Hardware and service contribution in the base case｜1,000 initial orders, twelve months; Unit: US$**

| Item | Calculated amount |
| --- | ---: |
| Hardware revenue from kept orders (920 × 379) | 348,680.00 |
| Hardware cost for all initially shipped units | −190,000.00 |
| Channel and warranty expense (920 × 72) | −66,240.00 |
| Return recovery less reverse-processing cost | +6,240.00 |
| Incremental fitting contribution (276 × 15) | +4,140.00 |
| Hardware and fitting contribution | 102,820.00 |
| Subscription revenue from active user-months | +3,848.44 |
| Incremental paid-month expense | −481.06 |
| Cloud service expense | −14,431.65 |
| Service contribution | −11,064.27 |
| Contribution before fixed expenditure | 91,755.73 |
| After project fixed expenditure | −8,244.27 |

Source: Author’s calculations from the hardware and service assumptions in Exhibits 12–14.

The hardware and fitting contribution is $102,820. Ten percent of effective active user-months generate subscription revenue. After deducting the incremental $1 per paid month and the cloud expense for every active month, the service contribution per active month is 7 × 10% − 3, or −$2.30. Using the unrounded expected active user-months, contribution before fixed expenditure is approximately $91.76 per initial order. With project fixed expenditure of $100,000 and the same unit economics, the model requires about 1,090 initial orders for static break-even.

**Exhibit 16    Pricing, retention and service costs change order contribution｜Unit: US$/initial order**

![Contribution per initial order before fixed expenditure for five scenarios, with a US$100 break-even reference](assets/cohort-profit.en.svg)

Source: Author’s order-level scenario model; inputs and break-even volumes for each case are in Exhibit 17.

With 1,000 initial orders and $100,000 of fixed expenditure, the project breaks even at $100 of contribution per initial order before fixed costs. Initial orders form the denominator; returns, activation and paid usage affect the numerator. Among the five illustrated cases, only the higher-activity and higher-paid-share scenario exceeds that reference line. The assumptions and corresponding order thresholds are set out below.

**Exhibit 17    Sensitivity of cohort economics｜1,000 initial orders, twelve months; Unit: US$, %, orders**

| Scenario | Price / return rate | First-month activation / monthly continuation | Cloud cost / paid active-month share | Before-fixed contribution per initial order | Static break-even initial orders |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 379 / 8% | 80% / 88% | 3 / 10% | 91.76 | 1,090 |
| Discount and higher returns | 329 / 15% | 70% / 78% | 3 / 5% | 37.17 | 2,691 |
| Higher activity, same paid share | 379 / 8% | 90% / 94% | 3 / 10% | 86.19 | 1,161 |
| Higher activity and paid share | 379 / 8% | 90% / 94% | 3 / 50% | 106.44 | 940 |
| Higher cloud cost | 379 / 8% | 80% / 88% | 5 / 10% | 82.13 | 1,218 |

Source: Author’s scenario analysis; baseline inputs appear in Exhibits 12–13 and each row changes the indicated conditions.

In the discount and higher-return scenario, retained hardware revenue declines while the cost of initially shipped devices remains. Contribution per initial order before fixed costs falls to approximately $37.17. Higher activity with a 10-percent paid-month share also increases net service expenditure as cloud usage grows. In contrast, raising the paid share to 50 percent in the higher-activity scenario turns service contribution positive and increases overall before-fixed contribution to approximately $106.44 per initial order. Greater usage helps demonstrate product value; sustainable operations also require lower service delivery costs, appropriate service revenue or other realized business benefits to support repeated use.

**Exhibit 18    Conditions for base-case break-even｜1,000 initial orders, other parameters unchanged; Unit: US$, %, orders**

| Adjustment | Calculated target |
| --- | ---: |
| Initial transaction price | Mathematical threshold about $387.96 per pair; round upward to $387.97 if priced to the cent |
| Paid share of effective active user-months | About 34.48% |
| Initial orders at base price and operating conditions | At least 1,090 |

Source: Author’s break-even calculations using the baseline in Exhibits 12–15.

With the initial cohort fixed, a $1 increase in price adds $920 to retained-order revenue, implying a mathematical pretax break-even threshold of approximately $387.96. If the transaction price is set to the nearest cent, the upward-rounded threshold is $387.97. Holding price constant instead requires paid service revenue net of the incremental expense and cloud costs to cover the remaining fixed expenditure; the calculated paid-month share is approximately 34.48 percent. In the discount and higher-return case, increased paid adoption alone is insufficient under the modeled assumptions because the implied threshold exceeds 100 percent. Promotions, fitting, returns and software delivery should therefore be evaluated using a consistent customer cohort, alongside shipments, actual activation and sustained use.

**Project break-even versus marginal service break-even.** The 34.48% paid-month share breaks even for the original purchase cohort as a whole. Hardware and fitting contribution can subsidize software service. For paid-month share p, each additional active user-month contributes 7p−3 dollars. It adds positive contribution only above 42.86%. At the whole-project threshold of 34.48%, one more active month still reduces contribution by about $0.59. If improving usage requires additional development or operating investment, subtract incremental service and fixed costs from the expected benefits of the additional active months, changes in paid adoption and any other measurable gains.

## 07　Product Rollout and Operating Decisions

Consumer smart glasses need demonstrated use cases that connect the first purchase to continued use. Hardware companies can reduce support costs by addressing comfort, fitting compatibility and operating reliability early. For software companies, voice recognition, successful task completion and connectivity are important measures of service value. When adding functionality, teams can use actual consumer behavior to determine whether the additional device and cloud resources are justified.

**Fitting investment ceiling.** With the assumptions of Exhibits 12–15 otherwise unchanged, reducing returns from 8% to 7% retains ten more of 1,000 initial orders. Moving one order from return to retention adds $379 of sales, deducts $72 of distribution and warranty expense, adds 30%×$15 of fitting contribution, forfeits $78 of net return recovery, and incurs additional net service cost of (3−7×10%)×80%×Σ0.88^k (k=0…11). The resulting increment is about $221.47 per order, or $2,214.74 in total. This is the spending ceiling supported solely by avoided returns, not enough to close the base project loss of $8,244.27. Use comparable stores, customers and products to identify which returns fitting actually prevents; account separately for additional purchases and costs. This is an author scenario rather than an observed return on channel investment.

**Exhibit 19    From the first trial to a sustainable customer relationship**

| Stage | Core measures | Advancement condition |
| --- | --- | --- |
| Need assessment and trial | Success on the same lawful task, fit, willingness to buy | Clear user benefit compared with a phone, earphones or other existing solution |
| Fitting and first purchase | Trial-to-purchase conversion, prescription suitability, delivery time and return reasons | Stable delivery and appropriate fitting before expanding regional sales |
| First-month use | Activation among kept orders, useful tasks per week, support and charging burden | Initial trials lead to sustained repeat use |
| Sustained retention and payment | Effective active user-months for the same cohort, paid active-month share, cost per active month | Adjust features and pricing based on actual cloud cost and realized service revenue |
| New products and channels | Returns for new models, incremental channel expense, locally eligible fitting and service coverage | Expand configurations and geographic reach after user and operating measures meet targets |

Source: Author’s staged commercial validation framework.

When establishing in-person retail capacity, companies can separately validate staffing and inventory needs for standard frames, prescription glasses and display devices. Direct retail can shorten delivery where complex fitting is unnecessary. New software functions should be tested in lawful, permission-based situations against the same task standard, combining invocation counts with successful completion, repeated use and operating cost. Linking observed transactions, support costs and service load provides the evidence needed to judge whether a product can be operated sustainably.

## 08　Conclusions and Outlook

### Overall assessment

The opportunity for consumer AI glasses lies at the intersection of existing optical products, consumer electronics and AI services. The shipment evidence, company disclosures and illustrative unit economics support three commercial conclusions.

**First, market growth depends on products with useful consumer applications, and different product forms serve different needs.** Counterpoint reports that display-less AI glasses accounted for 96 percent of AI glasses shipments within its H1 2026 definition. Meta launched a camera-free Audio product and a third-generation camera-equipped model in 2026; Display adds in-lens information and companion wrist interaction. Huawei's published mixed battery test and prescription considerations also demonstrate the importance of specific activities and wear conditions. Companies should determine the intended daily task and fit requirements before allocating investment to capture or display systems. [\[1\]](#user-content-ref-1)[\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5)[\[9\]](#user-content-ref-9)

**Second, established optical distribution and actual product revenues provide a commercial foundation, but expansion must translate into completed fittings and sustained purchases.** EssilorLuxottica generated €486 million in third-quarter 2026 wearables revenue, approximately 6.49 percent of group revenue; this category includes both AI glasses and Nuance Audio. Its broader Direct to Consumer business grew 10.6 percent at constant exchange rates. Meta also reported higher AI glasses sales in the quarter, while lower Quest sales affected total Reality Labs revenue. Operating data across distribution stages should be combined with end-customer purchases, prescription suitability, returns and subsequent use to assess the commercial quality of new products. [\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15)

**Third, software use value and device sales should translate into sustainable economics for the same customer cohort.** In the author's base case, before-fixed contribution of $91.76 per initial order corresponds to a static break-even threshold of about 1,090 orders for $100,000 in project fixed expenditure. Higher activity without corresponding revenues can increase cloud expense; more activity accompanied by appropriate paid services can improve contribution. Companies should therefore assess device prices, real user tasks, ongoing service expense and optical delivery using consistent cohort measures and incorporate privacy and user control over capture and voice services into product design.

In the base case, the paid-month thresholds for the whole project and for incremental activity are 34.48% and 42.86%, respectively. Preventing one percentage point of returns supports roughly $2,215 in incremental fitting expense. Evaluate usage initiatives and channel investment separately against their own incremental contributions.

### Outlook

**Near term (approximately the next year): product differentiation and validation of real consumer needs.** Audio, capture and near-eye display products now offer distinct choices. Companies can use intended customers' fitting experiences, successful repeat tasks and reasons for returns to identify the right feature combinations. Eligible smart glasses purchases in China may also receive public consumer subsidies. As sales expand, companies should track non-promotional purchases, fitting and support expenses to understand whether adoption persists when incentives end.

**Medium term (approximately one to three years): optical services and efficient AI delivery.** If smart glasses deliver stable use across a wider range of prescriptions and everyday conditions, existing optical distribution and software platforms can become more complementary. For display products, companies should monitor readability, comfort, optical assembly efficiency and prescription delivery. For display-less products, the recurring value of audio, voice and capture relative to existing devices is important. Reusable software and support processes may reduce the cost of bringing in new customers, while product configuration and regional rollout should reflect actual specifications and use conditions.

**Longer term (beyond three years): integrated hardware, AI services and trusted use.** If more users consistently complete tasks in lawful, safe and permission-based situations through their glasses, AI services may establish clearer consumer value. Companies must also maintain operating reliability, transparent data handling and user control, funding continued operations through sustainable service revenues or lower unit delivery costs. Slow progress in wearable utility, service costs or privacy design could leave shipment growth and retention moving differently. These periods are observation windows for updating decisions using realized operating evidence.

### Decision and monitoring indicators

**Exhibit 20    What evidence would change the commercial plan?**

| Question | Measures to update | Action |
| --- | --- | --- |
| Do the features provide everyday value? | Successful lawful tasks, repeat use and replacement of existing device interactions | Select capture, audio and display features based on effective tasks |
| Can the optical channel deliver successfully? | Prescription suitability, trial conversion, delivery lead time and returns | Replicate channels with demonstrated service capabilities |
| Does continued use support operations? | Effective active user-months for the same cohort, paid share and unit cloud cost | Tie feature development and service investment to customer value and delivery costs |
| Are conditions in a new region met? | Supported products and functions, site rules, optical support and data-processing arrangements | Verify requirements and roll out and test region by region |

Source: Author’s commercial monitoring framework.

Long-term commercialization begins with genuine daily consumer tasks, relies on dependable optical fitting and retail delivery to complete the purchase, and improves through continued useful activity and manageable service expense. Companies that connect these stages have a stronger basis for converting device sales into sustained customer and service value.

## Research Scope and Notes

This report uses public tracker data, company disclosures, product and service documentation and policies available by December 2026. Distinct tracker and business-category definitions remain separate. The cited IDC release contains inconsistent China figures, so only the reconcilable global totals and components from that release are used. Prices and battery life follow public launch or product specifications; fitting, actual outcomes and regional support require checking against the applicable conditions.

The illustrative twelve-month cohort uses expected activity and assumed operating costs. Before-fixed contribution is not reported company profit. Taxes, financing, additional capital expenditure and changes in fixed costs as volumes scale are excluded; payment shares refer to active user-months.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [Counterpoint Research: Global AI Glasses Shipments Surge 263% YoY in H1 2026](https://counterpointresearch.com/en/insights/global-ai-glasses-shipments-surge-263-percent-yoy-with-display-less-ai-glasses)  2026-09-21

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [IDC: Q3 2026 smart eyewear shipment tracker and market commentary (Chinese)](https://www.idc.com/resource-center/blog/%E5%85%A8%E7%90%83%E6%99%BA%E8%83%BD%E7%9C%BC%E9%95%9C%E5%87%BA%E8%B4%A7%E7%9F%AD%E6%9C%9F%E5%9B%9E%E8%B0%837-9%EF%BC%8C%E4%B8%AD%E5%9B%BD%E4%B8%8B%E6%BB%918-0-%E9%87%8F%E5%87%8F/)  2026-12-22

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Meta: Ray-Ban Meta (Gen 2) Available Now With Up to 2x the Battery Life and Better Video Capture](https://www.meta.com/blog/ray-ban-meta-gen-2-now-available-ai-glasses-extended-battery-life-3k-video/)  2025-09-17

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Meta: Introducing Ray-Ban Meta Audio and Our Deepest Lineup of AI Glasses Yet](https://www.meta.com/blog/ray-ban-meta-audio-and-deepest-ai-glasses-lineup/)  2026-09-23

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [Meta: Meta Ray-Ban Display: Breakthrough AI Glasses Available Now](https://www.meta.com/blog/meta-ray-ban-display-ai-glasses-connect-2025/)  2025-09-30 (updated)

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [Meta: Meta Ray-Ban Display product and prescription FAQ](https://www.meta.com/ai-glasses/meta-ray-ban-display/)  Product page accessed Dec 24, 2026

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [RayNeo: X3 Pro AI-Powered Smart Glasses](https://www.rayneo.com/products/x3-pro-ai-display-glasses)  Product page accessed Dec 24, 2026

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [Xiaomi Corporation: Q2 2025 Earnings Presentation (Chinese), p. 19](https://ir.mi.com/static-files/738d0ea2-81ec-4339-9ee2-f5f0eb33904c#page=19)  2025-08-19

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [Huawei: Huawei AI Glasses product page](https://consumer.huawei.com/cn/audio/ai-glasses/)  Product page accessed Dec 24, 2026

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Huawei: Huawei AI Glasses specifications](https://consumer.huawei.com/cn/audio/ai-glasses/specs/)  Product page accessed Dec 24, 2026

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Meta: AI Glasses Supported Countries](https://www.meta.com/help/ai-glasses/4961066940605960/)  Help page accessed Dec 24, 2026

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Huawei: AI Glasses Prescription Fitting Guide](https://consumer.huawei.com/cn/support/content/zh-cn16094327/)  Help page accessed Dec 24, 2026

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [Ministry of Commerce and four other departments: Notice on 2026 subsidies for selected home appliances and digital and smart products](https://www.mofcom.gov.cn/zwgk/zcfb/art/2025/art_fca1a108eea64d0a858c6d6136455d45.html)  2025-12-31

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [EssilorLuxottica: Q3 2026 Revenue Press Release](https://www.essilorluxottica.com/cap/content/307248/?_iframe=true)  2026-10-20

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [Meta Platforms: Form 10-Q for the quarter ended September 30, 2026](https://www.sec.gov/Archives/edgar/data/1326801/000162828026066773/meta-20260930.htm)  2026-10-22 (SEC filing index)

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [Meta: Privacy Settings for Meta AI Glasses](https://www.meta.com/ai-glasses/privacy/)  Product page accessed Dec 24, 2026

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [Meta: AI Glasses Voice Privacy Notice](https://www.meta.com/legal/ai-glasses/voice-controls-privacy-notice/)  2026-12-16 (effective)

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [People’s Republic of China: Personal Information Protection Law](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)  2021-08-20 (effective Nov 1, 2021)

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [European Union: Regulation (EU) 2016/679 (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/)  2016-04-27

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [Meta: Prescription AI Glasses](https://www.meta.com/ai-glasses/prescription/)  Product page accessed Dec 24, 2026

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [Meta: Ray-Ban Meta Audio product listing](https://www.meta.com/ai-glasses/ray-ban-meta-audio/)  Product page accessed Dec 24, 2026

## Related Regulatory and Company Disclosures

- [Ministry of Commerce and other departments: 2026 digital and smart product purchase subsidy notice](https://www.mofcom.gov.cn/zwgk/zcfb/art/2025/art_fca1a108eea64d0a858c6d6136455d45.html)
- [People's Republic of China: Personal Information Protection Law](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)
- [EUR-Lex: GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/)
- [SEC: Meta Q3 2026 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1326801/000162828026066773/meta-20260930.htm)
- [EssilorLuxottica: Q3 2026 revenue release (original)](https://www.essilorluxottica.com/cap/content/307248/?_iframe=true)

## Image credit

[Ray-Ban Meta Gen 1 smart glasses with charging case](https://commons.wikimedia.org/wiki/File:Ray-Ban_Meta_Gen_1_smart_glasses_with_charging_case.jpg)[ · CCadio](https://commons.wikimedia.org/wiki/User:CCadio)[ · CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped and resized. Photograph of first-generation Ray-Ban Meta smart glasses and charging case, illustrating the physical product and charging arrangement.

