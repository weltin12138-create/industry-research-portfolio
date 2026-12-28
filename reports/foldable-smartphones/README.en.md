# Technology Upgrades and Scalable Profitability in Foldable Smartphones

Weltin Shao　｜　Data as of December 2026

Keywords: foldable smartphones, flexible OLED, ultra-thin glass, precision hinges, manufacturing yield, repair reliability

[中文](README.md) · [Download PDF](output/foldable-smartphones-report-en.pdf) · [Main model Excel](output/foldable_smartphones_evidence.xlsx) · [Supplemental calculations: shipment scenario and cash-recovery threshold](../../output/foldable-smartphones-decision-supplement.xlsx) · [Source log](source_log.csv)

## 01　Demand Structure of the Foldable Smartphone Market

Advances in flexible displays, folding hinges, and mobile software have enabled smartphones to offer larger displays within relatively compact bodies. In 2026, Samsung introduced its next-generation Galaxy Z foldables, which went on sale in August. Apple introduced its first foldable smartphone, iPhone Duo, in September and made it available in retail stores on October 23. Meanwhile, foldable smartphone shipments in China remain under year-on-year pressure. Further market expansion will depend on consumers' assessment of large-screen usability, device prices and long-term reliability, and on manufacturers' ability to deliver products and after-sales services consistently.[\[2\]](#user-content-ref-2)[\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6)[\[9\]](#user-content-ref-9)[\[10\]](#user-content-ref-10)

### Global shipments and form factors

**Exhibit 01    Global foldable smartphone shipments｜Omdia historical estimate and August 2026 forecasts; Unit: million devices**

![Global foldable smartphone shipments and forecasts](assets/foldable-market.en.svg)

Sources: [\[1\]](#user-content-ref-1) Omdia, August 20, 2026. The 2025 figure is a historical shipment estimate; 2026 is the forecast lower bound (more than 22 million units); 2028 and 2030 are forecasts.

Omdia estimates that global foldable smartphone shipments reached 18.2 million in 2025, up 6% year on year. Shipments in H1 2026 declined 21.6% to 5.1 million devices. Clamshell foldable shipments declined 47%, while sideways-opening book-style devices remained roughly flat. Book-style devices represented 69% of global foldable shipments in H1, with Huawei and Samsung together accounting for 75% of that category. Book-style volumes were roughly flat while clamshell shipments contracted markedly, leaving book-style devices with a high share in a declining market. Track absolute shipments, realized prices and sustained usage to see whether that relative position creates additional volume.[\[1\]](#user-content-ref-1)

In August, Omdia projected that wider foldables and new product launches could lift full-year 2026 foldable shipments above 22 million, reaching 36 million in 2028 and 45 million in 2030. Using the same provider’s rounded historical figures, exceeding 22 million for the year requires H2 shipments above 16.9 million, more than 3.31 times H1. The approximate H2 2025 base is 18.2−5.1/(1−21.6%) = 11.69 million devices. The implied H2 threshold is therefore about 45% above the prior-year period. This checks the August forecast’s lower bound; it is not a realized sales figure. Final 2026 shipment estimates were not yet available at the research cutoff. Counterpoint Research's publicly available Q3 research summary, published in December, reported that global foldable smartphone shipments more than doubled from Q2, primarily driven by Samsung's new products. The public summary did not provide specific quarterly shipment volumes. Sequential growth alone cannot establish that the H2 threshold was reached; track comparable device shipments.[\[1\]](#user-content-ref-1)[\[4\]](#user-content-ref-4)

Panel shipments reflect upstream production and deliveries, which follow a different schedule from device shipments and sales. Counterpoint Research reports that global foldable smartphone panel shipments declined 13% year on year in H1 2026. In October, Omdia forecast 29 million AMOLED panels for foldable smartphones in 2026, up 44%. Panels may be stocked in advance, retained as replacements or used in different products, so the panel and device shipment forecasts use distinct measures.[\[3\]](#user-content-ref-3)[\[27\]](#user-content-ref-27)

### Actual shipments in China

**Exhibit 02    China's foldable smartphone market｜IDC Q3 2026 estimates; Unit: million devices, %**

| Metric | Volume or share | YoY change |
| --- | ---: | ---: |
| Total smartphone shipments | 58.06 | −15.2% |
| Foldable smartphone shipments | 1.77 | −32.7% |
| Foldables as a share of smartphone shipments (calculated) | 3.05% | — |
| Huawei share of China's foldable market | >70% | — |
| Samsung share of China's foldable market | 8.0% | — |
| Xiaomi share of China's foldable market | 6.4% | — |

Sources: [\[2\]](#user-content-ref-2) IDC, October 29, 2026, China quarterly smartphone and foldable research.

Foldable shipments reached just 1.77 million in Q3, around 3.05% of China's smartphone shipments during the same quarter (1.77 ÷ 58.06 million). IDC reports that the segment had recorded four consecutive quarters of year-on-year shipment declines. Huawei held more than 70% of domestic foldable shipments, followed by Samsung at 8.0% and Xiaomi at 6.4%. Apple introduced iPhone Duo to retail in Q4; its sales and impact on brand shares can be assessed through subsequent comparable shipment data.

Foldable devices remain a relatively small product category, while panels, hinges and device structures require considerable development and manufacturing investment. For brands and component suppliers, the central business questions are whether they can expand actual sales, lower the cost of qualified units as process yields improve, and offer consumers acceptable long-term ownership and repair costs. This report examines all three dimensions.

## 02　Device Design and User Experience

Foldable smartphones include vertically folding clamshell, sideways-opening book-style and multi-fold designs. Vertical folding makes a device shorter when closed, while book-style folding expands its display area when opened. Emerging wide-fold designs use a wider outer display when closed, opening to a shape closer to a small tablet. This format is suited to document reading, side-by-side applications and video viewing. Device width, thickness, weight and interface layouts also influence how consistently consumers use those capabilities.

**Exhibit 03    Major foldable smartphone designs in 2026｜US launch starting prices and manufacturer specifications; Unit: USD, inches, grams, millimeters**

| Product | Starting price | Inner / outer display | Weight | Open / closed thickness | IP rating |
| --- | ---: | ---: | ---: | ---: | --- |
| iPhone Duo | 1,999 | 7.6 / 5.4 | 254 | 5.2 / 11.3 | IP68 |
| Galaxy Z Fold8 Ultra | 2,099.99 | 8.0 / 6.5 | 215 | 4.1 / 8.9 | IP48 |
| Galaxy Z Fold8 | 1,899.99 | 7.6 / 5.5 | 201 | 4.5 / 9.7 | IP48 |
| Galaxy Z Flip8 | 1,199.99 | 6.9 / 4.1 | 180 | 6.1 / 13.1 | IP48 |

Sources: [\[5\]](#user-content-ref-5)[\[7\]](#user-content-ref-7)[\[9\]](#user-content-ref-9) Apple US announcement and technical specifications; Samsung US announcement, specifications table and footnote 5. Samsung's open thickness excludes the inner display frame. Screen dimensions are approximate manufacturer-reported diagonals; configurations, rounded corners and measurement boundaries vary.

Apple's iPhone Duo starts at $1,999 in the US, with a 7.6-inch inner display, a 5.4-inch outer display and a weight of 254 grams. Samsung's Fold8 Ultra offers an 8-inch inner display, while the Fold8 combines a 7.6-inch wide inner display with a lighter 201-gram body. The 180-gram Flip8 offers portability through a vertical folding design. Device dimensions, volume and functions reflect different structural designs, and manufacturers may measure thickness differently. Users can evaluate these formats against their own handling preferences, content layouts and actual battery performance.

**Exhibit 04    Examples of wide-fold devices in China｜Public manufacturer information; Unit: inches, RMB**

| Product | Inner display | Outer display | Product information |
| --- | ---: | ---: | --- |
| HUAWEI Pura X Max | 7.7 | 5.4 | Huawei official specifications |
| Xiaomi 18 Fold | 7.58 | 5.38 | Introduced in September 2026; launch price 10,999 RMB |

Sources: [\[11\]](#user-content-ref-11)[\[12\]](#user-content-ref-12) Huawei official product page; Xiaomi quarterly results through September 30, 2026, p. 4. Display dimensions are the published approximate values; the actual visible area is smaller around rounded corners.

Wider screens can increase usable horizontal space and provide more suitable multitasking layouts. Xiaomi launched the 18 Fold in Q3 and Huawei has also developed wide foldables. Device manufacturers should evaluate whether users open their devices to read or edit longer documents and use applications side by side, whether they still rely heavily on the closed display, and whether these additional uses translate into purchases and repeat demand. Application developers also need to maintain data, state and interaction continuity as window dimensions change.

## 03　Coordinating Flexible Displays and Hinge Manufacturing

Foldable display upgrades involve flexible OLED panels, protective surfaces, ultra-thin glass (UTG), bonding layers and mechanical supports. The flexible OLED produces the image, cover layers reduce external damage, and support layers protect the display during opening and closing. Hinges, device frames and the flexible circuits running between device sections must be designed together with the display stack to maintain reliable mechanical motion and electrical connections.

**Exhibit 05    Key foldable manufacturing processes and quality measures**

| Stage | Key components or processes | Production and customer acceptance criteria |
| --- | --- | --- |
| Flexible display | Flexible substrate, OLED, thin-film encapsulation | Display defects, luminance and color uniformity, display and touch functions |
| Protective layers and UTG | Ultra-thin glass production, cutting, edge finishing, strengthening and protective film | Bending behavior, edge defects, light transmission, dimensional and surface quality |
| Module bonding and support | Transparent adhesives, multilayer bonding, lightweight support | Bubbles and contamination, crease, alignment and delamination under stress |
| Hinge and frame | Precision metal parts, machining, surface finishing and assembly | Opening and closing torque, angle, clearance and changes after repeated operation |
| Device assembly and final inspection | Cables, battery, connections and device sealing | Communication, charging, touch and folding functions, ingress protection and reliability |

Source: Author's industry framework

The flexibility of ultra-thin glass depends on its material, thickness, edge defects and strengthening treatment. German glassmaker SCHOTT states that its aluminosilicate UTG substrate is manufactured by down-draw processing and suitable for further strengthening, with bend radii below 2 mm after processing. Triumph Science & Technology reports a thickness of 30 micrometers for its ultra-thin flexible glass and covers high-strength glass, ultra-thinning and subsequent processing. Published bend radii and thicknesses refer to each supplier's sample and processing conditions. In a complete device, multiple display layers fold together, and their reliability depends on testing with the hinge and support structure.[\[14\]](#user-content-ref-14)[\[21\]](#user-content-ref-21)

Apple states that the iPhone Duo's precision hinge contains more than 100 components, supports the center of the display and controls opening and closing. High-strength glass is used above and below the folding display, special adhesives allow the layers to move relative to each other and relieve bending stress, and a titanium plate underpins the structure. Samsung's new Fold8 series improves slimness through changes to its display support, hinges and other structures. Both disclosures illustrate the need to advance display materials and mechanical designs together to improve the device profile and folding behavior.[\[5\]](#user-content-ref-5)[\[9\]](#user-content-ref-9)[\[13\]](#user-content-ref-13)

### Panel lifetime and device validation

**Exhibit 06    Examples of publicly disclosed foldable OLED tests｜Supplier-reported test conditions; Unit: cycles, °C, days, millimeters**

| Object | Published test or specification | Conditions and evidence scope |
| --- | --- | --- |
| Galaxy Z Fold7 OLED panel | Functional after 500,000 folds | Samsung Display, July 2025; tested by Bureau Veritas at 25°C for 13 days |
| Dual inward-folding TriFold OLED panel | 0.44 mm module, 500,000 folds | Samsung Display, April 2026; internal room-temperature panel test found no display degradation |
| Samsung Galaxy Z8 device series | More than 100 reliability tests | Samsung engineering interview; drop, repeated folding, pressure, moisture and foreign-object tests; field failure rate not disclosed |

Sources: [\[13\]](#user-content-ref-13)[\[15\]](#user-content-ref-15)[\[16\]](#user-content-ref-16) Samsung Electronics and Samsung Display public disclosures.

Panel folding tests evaluate display function and mechanical durability under specified conditions. Actual use also subjects the device to off-axis impacts, temperature and humidity variation, dust ingress, accumulated fatigue and interactions among its components. The Fold7 panel completed 500,000 folds over 13 days at 25°C, providing verifiable evidence of advanced panel capabilities under specified mechanical conditions. The TriFold panel's 500,000 room-temperature folds refer to a different panel and a separate test. Panel suppliers and device manufacturers should record the test object, sample size, environment and failure criteria and use field warranty records to assess the durability of complete devices.

**Exhibit 07    Flexible display and device reliability tests｜Official standard catalogs and regulation; Unit: cycles, meters, %, years**

| Reference | Test scope |
| --- | --- |
| IEC 62715-6-1:2018 | Mechanical stability test methods for flexible modules under bending, rolling, twisting and stretching |
| IEC 62715-6-23:2024 | Mechanical durability measurement accounting for misaligned folding during use |
| IEC 62715-6-22:2026 | Measuring creases and waviness of foldable displays; multi-fold arrangements with parallel folding axes |
| EU 2023/1670 Annex II B and III | Qualifying foldable smartphones with the specified protective foil must retain functionality after 35 closed and 15 open drops from 1 meter; smartphone battery capacity of 80% after at least 800 cycles |

Sources: [\[17\]](#user-content-ref-17)[\[18\]](#user-content-ref-18)[\[19\]](#user-content-ref-19)[\[20\]](#user-content-ref-20) IEC public standard catalogs; consolidated EU Regulation 2023/1670 applicable from June 20, 2025 (Annexes II B and III).

Consistent tests help manufacturers establish purchasing and acceptance standards. Product-specific reports and field records are needed to evaluate long-term performance. The Fold8 series carries a manufacturer-reported IP48 rating and the iPhone Duo an IP68 rating, reflecting performance under respective controlled test conditions. Apple specifies up to 6 meters of water for 30 minutes; Samsung specifies up to 1.5 meters of fresh water for 30 minutes. Ingress protection can change with wear and repairs. After launch, brands should continue to record repairs, recalls and safety-related problems by failure mode, so they can identify process deviations and update manufacturing or service procedures.[\[7\]](#user-content-ref-7)[\[9\]](#user-content-ref-9)

## 04　Supply Chain Expansion and Operating Quality

Foldable components require specialized manufacturing, with development, equipment commissioning, customer qualification and production ramp-up occurring before stable large-scale deliveries. The process from winning a project through prototype validation to batch delivery affects the pace of investment recovery, yields and actual earnings. Public disclosures by companies with foldable-related businesses offer evidence of these operational and financial developments.

### Triumph Science & Technology: UTG capacity and earmarked funds

**Exhibit 08    Triumph Science & Technology Phase II ultra-thin flexible glass project｜Company fundraising and project disclosure; Unit: RMB million, %, million pieces/year**

| Metric | Year-end / FY 2025 | End-June / H1 2026 |
| --- | ---: | ---: |
| Phase II annual design capacity | 15 | 15 |
| Planned investment from earmarked fundraising | 758.00 | 758.00 |
| Cumulative earmarked funds invested | 644.10 | 727.83 |
| Cumulative investment progress | 84.97% | 96.02% |
| Earmarked funds invested in H1 2026 | — | 83.74 |
| Company's reported "benefits realized in the year" | — | 19.44 |
| Project budget in construction-in-progress schedule | — | 1,024.55 |

Sources: [\[21\]](#user-content-ref-21)[\[22\]](#user-content-ref-22) Triumph Science & Technology FY2025 annual report p. 9 and fundraising investment schedule; H1 2026 report pp. 14, 25–26 and 87. Planned earmarked-fund investment and total engineering budget have different scopes. "Benefits realized in the year" is the field published in the company's fundraising project schedule.

The company reported in its 2025 annual report that the main production lines for Phase II UTG, designed for 15 million pieces annually, were completed and had entered batch delivery. Its H1 2026 report states that the project reached its intended usable condition in April. Cumulative investment of earmarked fundraising proceeds stood at approximately RMB 728 million at the end of June 2026, including RMB 83.74 million in H1, representing 96.02% investment progress. The fundraising project schedule reported RMB 19.44 million of benefits realized in the year, showing the transition from project construction into operations. The engineering budget is about RMB 1.025 billion; earmarked fundraising represents one funding source. Assessing investment recovery requires full records of actual project output, selling prices, gross profit, cash receipts and payments, and total investment.

At group level, the display materials business recorded RMB 2,433.35 million of revenue and RMB 1,985.67 million of costs in H1 2026, yielding calculated gross profit of RMB 447.68 million and a gross margin of about 18.40%. The business also comprises products such as ITO conductive film glass and touch modules, so its earnings reflect the combined performance of multiple display material categories. For newly commissioned UTG operations, capacity utilization, qualified yields by batch, delivery volumes and customer prices are the core measures of capacity profitability.[\[21\]](#user-content-ref-21)

### Gian Technology: precision components, profitability and working capital

Gian Technology revised its product categories by end-customer applications in its H1 2026 report. The personal smart terminal category covers conventional and foldable smartphones and wearables, including smartphone hinge components and other precision structural parts. Its subsidiary Jiangsu Gian Power System covers foldable and smart-glasses hinges as well as transmission products such as robot vacuum motor gearboxes and pumps.[\[24\]](#user-content-ref-24)[\[25\]](#user-content-ref-25)

**Exhibit 09    Gian Technology's personal smart terminal business｜Restated H1 reporting category; Unit: RMB million, %, percentage points**

| Metric | 2026H1 | YoY change |
| --- | ---: | ---: |
| Revenue | 993.92 | +4.02% |
| Cost of sales | 718.54 | +26.71% |
| Gross profit (calculated) | 275.38 | — |
| Gross margin | 27.71% | −12.95 percentage points |

Sources: [\[24\]](#user-content-ref-24) Gian Technology H1 2026 report, pp. 9 and 16, under the revised product classification.

Both revenue and cost of sales increased in H1 for the personal terminal category, with faster cost growth bringing its gross margin down by 12.95 percentage points. These figures cover a range of smartphone and wearable components. Evaluating foldable hinge projects requires specific order prices, accepted deliveries, material purchases, machining steps, scrap and post-rework quality to explain the differences among customer and product contributions.

**Exhibit 10    Gian Power System revenue, profit and cash generation｜Key financial data for a non-wholly-owned subsidiary; Unit: RMB million**

| Metric | 2025H1 | 2026H1 |
| --- | ---: | ---: |
| Revenue | 321.83 | 389.35 |
| Net profit | 4.14 | 33.64 |
| Operating cash flow | −18.82 | 7.32 |

Sources: [\[24\]](#user-content-ref-24)[\[25\]](#user-content-ref-25) Gian Technology H1 2026 report, p. 142, and June 11 investor meeting record, p. 1.

Gian Power System's revenue grew approximately 21.0% year on year. Net profit increased from about RMB 4.14 million to RMB 33.64 million, while operating cash flow improved from a net outflow of RMB 18.82 million to a net inflow of RMB 7.32 million, an improvement of approximately RMB 26.14 million. The subsidiary therefore recorded improving operating cash flow alongside revenue and profit growth; further assessment of working capital requires monitoring order settlements, production inventory and payment timing. The subsidiary operates across several product categories, so foldable product profitability and working capital need to be calculated using the corresponding customer orders, acceptance and collection records.

### Delivery progress at other display and structural component manufacturers

**Exhibit 11    Publicly reported milestones at display and structural component suppliers｜Company disclosures through the research cutoff**

| Company | Evidence of foldable-related activity | Additional business data to establish |
| --- | --- | --- |
| Triumph Science & Technology | UTG Phase II reached intended usable condition in April 2026; main lines entered batch delivery in 2025 | Output, yield, price per piece and revenue by application |
| Lens Technology | UTG, UTG support glass, CPI film and 3D glass covers; reported large-batch deliveries to a major customer in August 2026 | Actual quotes, individual product costs, orders and collections |
| Token Sciences | H1 2026 report states capability for full-chain UTG volume production and UFG mass production | Deliveries, yields and sales profit for individual products |
| Gian Technology | Precision functional and structural components including foldable smartphone hinges | Hinge output by line, unit price, yield and after-sales obligations |

Sources: [\[21\]](#user-content-ref-21)[\[22\]](#user-content-ref-22)[\[23\]](#user-content-ref-23)[\[24\]](#user-content-ref-24)[\[26\]](#user-content-ref-26) Interim or annual reports and investor activity records from the listed companies.

Lens Technology reported H1 2026 smartphone and computer product revenue of approximately RMB 22.382 billion, down 17.67% year on year, with a gross margin of 16.17%, up 2.99 percentage points. The company explained that memory chip disruptions affected demand and assembly revenue fell while the mix of higher-value products changed. Its August investor activity record states that deliveries of foldable structural components to a major customer began at the end of Q2 and had reached large-batch volumes by the time of the record. The customer was not named. Revenue and delivery data indicate that new product orders have entered the supply process, while foldable-specific revenue, costs and profit require individual business accounting.[\[23\]](#user-content-ref-23)

## 05　Repair Costs and Consumer Ownership Risk

Foldable smartphones require long-term maintenance of inner and outer displays, hinges and device structures. Where damage occurs, the service options depend on the affected component, warranty terms and availability of repair centers. The parts replaced under different service options affect costs borne by consumers and whether the device remains available during repair.

**Exhibit 12    Inner-screen repair prices for foldable smartphones in the US｜Samsung recommended non-warranty retail prices; Unit: USD/service**

![Samsung inner-screen repair and module replacement prices](assets/screen-repair.en.svg)

Sources: [\[8\]](#user-content-ref-8) Samsung US official service prices as of December 24, 2026. Screen repair addresses the damaged screen-related parts; screen module replacement includes the screen, bezel and battery. Recommended retail prices include parts and labor; authorized service providers may charge differently. Eligibility for screen-only repair includes an undamaged frame, no battery swelling and no other hardware issues detected during inspection.

Samsung's reference inner-screen repair prices for Fold8 Ultra and Fold8 are $479 and $419, respectively; corresponding module replacement prices are $639 and $579. Flip8 service prices are $249 and $359. For the previous generation, Fold7 screen repair cost $449 and module replacement $589, while Flip7 prices were $249 and $329. Differences in form factor, device generation and service method therefore affect ownership costs even within the same brand.

**Exhibit 13    Repair prices by location and as a share of launch price｜Public prices in the same US market; Unit: USD, %**

| Product | Launch starting price | Outer-screen repair | Inner-screen repair | Inner-screen repair / launch price | Inner module replacement / launch price |
| --- | ---: | ---: | ---: | ---: | ---: |
| Galaxy Z Fold8 Ultra | 2,099.99 | 149 | 479 | 22.81% | 30.43% |
| Galaxy Z Fold8 | 1,899.99 | 139 | 419 | 22.05% | 30.47% |
| Galaxy Z Flip8 | 1,199.99 | 129 | 249 | 20.75% | 29.92% |

Sources: [\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9) Samsung US official recommended retail repair prices and US launch starting prices; ratios are calculated from these public price schedules.

Relative to launch starting prices, inner-screen repair of the three new devices costs around 20.75%–22.81% of the initial price, while inner module replacement costs 29.92%–30.47%. Samsung also lists a recommended screen repair retail price of $289 for S26 Ultra, providing a comparison with the purchase price of screen repair services for Fold models. Whether users need repairs, which service is appropriate, and actual prices depend on damage, warranty eligibility and service provider diagnostics. These are public non-warranty service prices in a particular market; the costs incurred by manufacturers for warranty repairs depend on their parts, labor, logistics and contractual obligations.

Long-term device design must also support repair services. Annex II B of the consolidated EU Regulation 2023/1670 establishes repair and reuse requirements for qualifying smartphones newly placed on the market. It requires specified existing parts, such as hinge components and mechanical folding mechanisms, to be made available to professional repairers within prescribed periods. The availability period extends to at least seven years after the model's end of placement on the market; the regulation also covers specified display components and protective foil for folding displays, subject to its conditions. For brands, spare-part supply, repair labor and service network coverage should be planned alongside sales volumes and product generations.[\[20\]](#user-content-ref-20)

## 06　Project Economics: Yield, Rework and Warranty

As flexible displays, hinges and other components enter device assembly in sequence, rejected units upstream have already consumed some inputs, while a rejection in final inspection can waste several preceding processing costs. Rejected units at different stages embody different amounts of materials and processing cost, so the effect of yield improvements on unit cost also varies by stage. The following independent author scenarios compare ramp-up, base and mature processes for the same foldable device under the same acceptance requirements, focusing on qualified output and operating contribution.

### Processes and cumulative yield

**Exhibit 14    Staged foldable manufacturing and cost assumptions｜Unit: RMB per starting set or qualified device, sets, %**

| Standard item | Assumption | Cost basis |
| --- | ---: | --- |
| Period starts and design start capacity | 100,000 sets | Stage-one inputs |
| Stage-one cost | 1,200 | Each starting set (flexible display inputs and inspection) |
| Stage-two cost | 650 | Each set passing stage one (hinge, frame and connections) |
| Stage-three cost | 2,400 | Each set passing stage two (other components, assembly and final inspection) |
| One terminal rework attempt | 180 | Each eligible set actually reworked |
| Net settlement revenue | 6,200 | Each final qualified device sold |
| Incremental fulfillment cost | 300 | Each device sold |
| Assumed average net warranty event cost | 1,200 | Per warranty event, at most one in 24 months |
| Period fixed costs | 90,000,000 | Fixed operating cash payments in the period |

Source: Author scenario

The assumed production line starts at most 100,000 sets annually. Three stages proceed in sequence, with incremental costs of the next stage incurred only after passage of the preceding inspection. Rejects at the first two stages are scrapped. Eligible rejects at the final stage undergo one rework attempt and must meet all final inspection requirements before being counted as qualified. No salvage value is obtained from scrap. Manufacturing costs are calculated from actual process inputs and rework attempts. Warranty expenses are estimated by multiplying the probability of one warranty event within 24 months after sale by its average net cost. All parameters are assumed by the author and independent of any brand's actual accounts and of the retail repair prices in Section 05.

**Exhibit 15    Conditional yields and final qualified output at three process stages｜Unit: %, sets or devices**

| Metric | Ramp-up | Base process | Mature process |
| --- | ---: | ---: | ---: |
| Stage-one pass rate | 85% | 90% | 96% |
| Stage-two conditional pass rate | 92% | 95% | 98% |
| Stage-three first-pass rate | 88% | 92% | 96% |
| Share of final rejects eligible for rework | 60% | 75% | 75% |
| Rework pass rate | 70% | 80% | 80% |
| Rework attempts (expected) | 5,630.40 | 5,130.00 | 2,822.40 |
| Qualified reworked units (expected) | 3,941.28 | 4,104.00 | 2,257.92 |
| Final qualified devices (expected) | 72,757.28 | 82,764.00 | 92,574.72 |
| Cumulative final yield | 72.76% | 82.76% | 92.57% |
| Warranty probability within 24 months of sale | 5% | 3% | 2% |

Source: Author scenario, common initial input of 100,000 sets

Let initial input be N, stage-one and stage-two conditional yields a and b, stage-three first-pass rate c, the share of qualified-for-rework final rejects r, and the rework pass rate t. First-pass final output is Nabc, rework attempts R = Nab(1−c)r, qualified reworked output Rt, and final qualified output Q = Nab[c+(1−c)rt]. In the base process, of 100,000 starts, 90,000 pass the first stage and 85,500 pass the second. At stage three, 78,660 pass on their first attempt and 6,840 fail. Of these, 5,130 are eligible for rework and 4,104 subsequently qualify, yielding 82,764 qualified devices in total. The cumulative final yield is 82.764%, calculated through the sequential stages and rework recovery; costs of units rejected in the first two stages or after final inspection have already been incurred. Non-integer results represent statistical expectations at batch scale, while actual production and purchasing quantities are integers.

### Qualified unit costs and break-even

**Exhibit 16    Process maturity and project operating contribution｜Unit: %, RMB per qualified device sold, RMB 10,000**

![Cumulative yield, process cost per qualified unit and project operating contribution](assets/yield-profit.en.svg)

Source: Author scenario; inputs and staged yields in Exhibits 14–15.

For the same starting input, total manufacturing expenditure on the three stages and rework in the period is C = 1,200N+650Na+2,400Nab+180R. Average process manufacturing cost per qualified device is C ÷ Q. The base process entails RMB 384.6234 million (38,462.34 in RMB 10,000) in total manufacturing expenditure, comprising RMB 120 million, RMB 58.50 million and RMB 205.20 million in the three stages and RMB 0.9234 million of rework cost. Dividing expenditure by 82,764 qualified devices gives an average process cost of around RMB 4,647.23.

If all qualified devices sell during the period at net settlement revenue of RMB 6,200 per unit and fulfillment cost of RMB 300, the base warranty probability implies an expected service expense of RMB 36 (3% × 1,200). Each device then contributes approximately RMB 1,216.77 on an expected lifecycle basis toward covering fixed costs. After RMB 90 million in period fixed costs, the production cohort's expected operating contribution is RMB 10.7047 million (1,070.47 in RMB 10,000). The scenario incorporates this cohort's expected future warranty expenses over 24 months, distinct from annual accounting operating profit and actual warranty cash payments in the period.

**Exhibit 17    Unit costs and break-even at different process stages｜Unit: RMB/device, devices or sets, RMB 10,000**

| Metric | Ramp-up | Base process | Mature process |
| --- | ---: | ---: | ---: |
| Process manufacturing cost per qualified device | 5,002.16 | 4,647.23 | 4,414.81 |
| Expected warranty expense per device sold | 60 | 36 | 24 |
| Expected operating contribution per qualified device sold | 837.84 | 1,216.77 | 1,461.19 |
| Cohort expected operating contribution after fixed costs | −2,904.10 | 1,070.47 | 4,526.90 |
| Qualified devices sold required to break even (rounded up) | 107,419 | 73,967 | 61,594 |
| Corresponding initial starts to break even (rounded up) | 147,641 | 89,371 | 66,535 |

Source: Author scenario, common start limit of 100,000 sets

During ramp-up, rejections across stages generate considerable losses of manufacturing inputs. The average process cost per qualified device is RMB 5,002.16, with the 100,000-set start limit falling short of the 147,641 starts required for break-even. At base-process yields, expected qualified output rises by approximately 10,007 units and unit process cost falls by approximately RMB 355. Improved after-sales costs also contribute to covering fixed costs. A mature process lifts cumulative yield further to around 92.57%, increasing qualified output and unit contribution. The net unit selling price remains RMB 6,200 across all three scenarios. Returns improve through additional qualified output, lower allocated process cost and lower warranty expense. Where yields remain low, first address processing and acceptance issues and schedule inputs against qualified output. The base-case 73,967 in Exhibit 17 is contribution break-even using allocated manufacturing cost per qualified unit; Exhibit 19 addresses the separate cash threshold for full production.

### Warranty expenses and demand shortfalls

**Exhibit 18    Effect of warranty probability on project contribution｜Unit: %, RMB/device, RMB 10,000**

| Expected warranty probability within 24 months | Expected warranty expense per device sold | Cohort expected operating contribution after fixed costs |
| ---: | ---: | ---: |
| 1% | 12 | 1,269.10 |
| 3% | 36 | 1,070.47 |
| 8% | 96 | 573.89 |
| 14% | 168 | −22.02 |

Source: Author scenario, base yield and all qualified units sold

With the base manufacturing cost and sales volumes, one warranty event costing RMB 1,200 implies a break-even ceiling of around 13.78% for the expected 24-month warranty probability. Increasing the assumed probability from 3% to 8% raises expected after-sales costs by RMB 60 per device sold, reducing cohort operating contribution by around RMB 4.9658 million. This analysis helps manufacturers trace reliability costs to actual warranty units and net expenses and evaluate whether further structural or material upgrades are appropriate. For different failure modes, manufacturers should record the number of repairs per device, occurrence dates, warranty coverage and costs borne by external suppliers.

**Exhibit 19    Demand shortfall and inventory funding at base yield｜Unit: devices, RMB 10,000**

| Metric | All qualified sold | Demand of 75,000 devices |
| --- | ---: | ---: |
| Final qualified devices | 82,764 | 82,764 |
| Devices sold | 82,764 | 75,000 |
| Unsold qualified devices | 0 | 7,764 |
| Manufacturing expenditure incurred | 38,462.34 | 38,462.34 |
| Net sales settlement | 51,313.68 | 46,500.00 |
| Process cost allocated to sold units | 38,462.34 | 34,854.23 |
| Process cost allocated to unsold units | 0.00 | 3,608.11 |
| Fulfillment expense | 2,482.92 | 2,250.00 |
| Expected warranty expenditure over next 24 months | 297.95 | 270.00 |
| Period fixed costs | 9,000.00 | 9,000.00 |
| Sold cohort's expected contribution after fixed costs | 1,070.47 | 125.77 |
| Sales cash received less actual manufacturing, fulfillment and fixed payments (before future warranty costs) | 1,368.42 | −3,212.34 |
| Cash balance after earmarking expected warranty funds | 1,070.47 | −3,482.34 |

Source: Author scenario, common 100,000 starts

If the same 100,000 sets are started at base yield, but orders support sales of only 75,000 devices during the year, 7,764 qualified devices remain unsold. Approximately RMB 36.0811 million of process expenditure is allocated to those units. Assuming all production payments are made, all period sales collected and fulfillment and fixed costs fully paid, the balance before future warranty costs is negative RMB 32.1234 million. If RMB 2.70 million is earmarked to cover expected future warranty expenses for the sold cohort, the balance is negative RMB 34.8234 million. The sold cohort still generates an expected contribution of approximately RMB 1.2577 million after allocated manufacturing costs, fulfillment, expected warranty and fixed costs. The difference primarily reflects completed inventory that has not yet been converted into cash.

When all 100,000 starts have been completed, manufacturing cash of RMB 384,623,400 and fixed costs of RMB 90,000,000 have been paid, every sale is fully collected during the period at RMB 6,200 and fulfillment costs of RMB 300/device are paid, a nonnegative period cash balance requires at least (384,623,400+90,000,000)/(6,200−300), rounded up to 80,445 sales. Earmarking RMB 36/device for expected warranty expenses reduces net cash per sale to RMB 5,864, raising that threshold to 80,939 sales. At 75,000 sales, the shortfall is 5,939 units. This full-start cash threshold differs from the 73,967 contribution break-even volume based on allocated costs. Before production begins, use irreversible purchase commitments, still-avoidable spending and actual payment terms to build a rolling cash plan; assess markdown risks of unsold devices.

## 07　Paths to Scalable Operations

From component development to the sale of complete foldable devices, businesses need continuous validation records for the same products and processes. Suppliers can track prototype production, qualification, batch orders, acceptance and collections by product model. Device manufacturers need to align their product portfolios, production inputs and actual after-sales obligations.

**Exhibit 20    Verification indicators from prototype to mass sales**

| Stage | Records to obtain | Decision basis |
| --- | --- | --- |
| Development and engineering validation | Crease, bending, impact, temperature and final inspection records for specified materials and modules | Structural performance, repairable design and customer acceptance standards |
| Small-batch production | First-pass rates by process, failure causes, scrap and rework eligibility | Identify cumulative yield and stages with the largest cost losses |
| Scale manufacturing | Qualified batch output, equipment utilization, actual orders and accepted deliveries | Set starts and additional equipment based on effective output and customer purchase plans |
| Distribution and funding | End-customer purchases, paid orders, retained inventory, net settlement and cash timing | Manage starts, inventory, collections and fixed investment |
| Device use and after-sales | Repair incidence by model over a common 24-month or other observation window, net expenditure and parts availability | Validate complete device reliability and long-term service capabilities |

Source: Author's operating decision framework

Manufacturers should prioritize stages where high-value components are scrapped, reducing wasted materials and downstream processing while maintaining the same quality and safety standards. Suppliers can establish feedback and continuous improvement processes for critical operations, for example verifying optical and mechanical performance of high-value display modules before final device assembly. Rework requires specific eligible defect categories, repeat inspection requirements and subsequent batch reliability checks to avoid increasing short-term yield at the cost of long-term warranty losses.

Brand expansion needs to match customer demand. Triumph Science & Technology's UTG Phase II project has reached the production stage, and utilization should follow actual orders, qualified output and settlement data. Suppliers serving multiple products can improve efficiency by sharing equipment and tooling and allocating production appropriately across different sizes. Customers have distinct price and quality requirements; additional capacity and equipment modifications should be based on qualified orders and cash plans.

On the consumer side, device usage surveys can help establish buyers' demand for larger open displays, portability, video and office applications. With relatively high purchase prices, stronger repair capabilities, transparent coverage and available spare parts can reduce uncertainty during ownership. Reliable devices, accurate information on service coverage and costs, and ongoing improvements to multi-screen application experiences can increase the long-term value of foldable devices.

## 08　Conclusions and Outlook

### Integrated assessment

Global foldable shipments reached approximately 18.2 million devices in 2025, but H1 2026 shipments declined by 21.6% to just 5.1 million. China Q3 foldable shipments fell 32.7% to 1.77 million, around 3.05% of smartphone shipments during the quarter. At the same time, book-style devices represented 69% of global H1 2026 foldable shipments, Samsung's new devices went on sale in August and Apple's iPhone Duo reached stores in October. The August full-year forecast’s lower bound implies H2 device shipments above 16.9 million. Structural shifts are clearer than overall volume growth at present. Sustained expansion will depend on configurations that customers purchase and use, actual transaction prices and reliable experiences.

Manufacturing a qualified foldable requires flexible displays, UTG, adhesives and precision hinges to work together. Triumph Science & Technology's UTG Phase II project, with annual design capacity of 15 million pieces, reached intended usable condition in April 2026, having invested approximately RMB 728 million of earmarked proceeds by June. The interim report disclosed RMB 19.44 million of realized benefits in the year. Component and device manufacturers need to verify capacity value using qualified output, sales and actual cash recovery. In this report's yield scenarios, with 100,000 starts, cumulative yield improves from about 72.76% to 82.76%, reducing average process cost from about RMB 5,002 to RMB 4,647 and changing expected cohort contribution after fixed costs from negative RMB 29.04 million to positive RMB 10.70 million. If demand supports sales of only 75,000 devices, unsold inventory is allocated approximately RMB 36.08 million of costs and the cash balance after earmarking expected warranty funds remains negative RMB 34.82 million. Under the full-start and full-settlement assumptions, a nonnegative cash balance after earmarking warranty funds requires 80,939 sales. Both process improvement and actual sales must therefore materialize.

Long-term reliability is also significant. Fold7's panel completed 500,000 folds under specified room-temperature test conditions, and Samsung's next-generation devices underwent more than 100 reliability tests. Where consumers require non-warranty inner-screen service, the published US recommended retail prices of $479, $419 and $249 for Fold8 Ultra, Fold8 and Flip8 respectively correspond to over one-fifth of launch starting prices. Brands should monitor repair incidence, net expenditure and availability for inner screens, hinges and other components. The independent scenarios illustrate how warranty and rework expenses affect scalable manufacturing returns; product-specific investment and purchasing decisions should be based on actual repair volumes and costs for the same models.

### Outlook

**Near term (approximately one year): verify new product shipments and quality.** Product announcements, retail availability and channel sell-through are distinct milestones. Track foldable-specific sales, channel inventories and average transaction prices following launches by Apple, Samsung and domestic brands, alongside orders and batch deliveries at component suppliers. Tracking returns, exchanges and warranty incidents by model, batch and common maintenance window can improve evidence on complete device reliability. Factories ramping production should focus on cumulative yield, causes of final inspection failures and units eligible for rework before increasing volumes.

**Medium term (approximately one to three years): reduce the cost of qualified complex structures.** Advancing glass and adhesive processing, hinge design and display supports may improve manufacturing economics by lowering losses and enabling equipment reuse. Monitor effective yields of key components, actual qualified output, net warranty expenses and recovery of equipment investment to establish whether multiple product lines can support shared fixed capabilities. If wide-screen application support and improved ownership costs attract new customers, manufacturers can increase production gradually against orders and evaluate market forecasts alongside confirmed orders when expanding capacity.

**Long term (approximately three years or more): shift from premium form-factor innovation to product value and lifecycle efficiency.** As more devices offer similar large open displays, brands may increasingly compete on device reliability, application continuity, energy consumption and repair efficiency. If higher effective output, repairability and sustained demand develop together, foldable products may attract new users at more affordable lifecycle prices. Overall opportunity will depend on net acquisition and ownership costs that consumers accept, suppliers' qualified delivery costs and service capabilities. Future industry shares and manufacturing profitability remain subjects for ongoing measurement.

## Research Scope and Notes

This report is based on publicly available information through December 2026. Device and panel shipments, forecasts, reported specifications, specified sample tests, recommended repair prices and company operating disclosures retain their original measures; project capacity is design capacity. Author scenarios assume consistent quality requirements, sequential inputs, one limited rework attempt, no scrap recovery and specified cash payments or collections in full. Future warranty expenditure is estimated for a 24-month sold cohort. Taxes, financing, unsold inventory impairment and other additional expenses are excluded.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [Omdia: Foldable smartphone shipments forecast through 2028](https://omdia.tech.informa.com/pr/2026/aug/foldable-smartphone-shipments-will-double-to-36-million-units-by-2028)  2026-08-20

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [IDC: 2026 Q3 China smartphone and foldable shipments](https://www.idc.com/resource-center/blog/%E5%AD%98%E5%82%A8%E6%B6%A8%E4%BB%B7%E6%8A%91%E5%88%B6%E9%9C%80%E6%B1%82%EF%BC%8CQ3%E6%89%8B%E6%9C%BA%E5%87%BA%E8%B4%A7%E4%B8%8B%E6%BB%9115-2%EF%BC%8C%E9%AB%98%E7%AB%AF%E5%B8%82%E5%9C%BA%E9%80%86/)  2026-10-29

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Counterpoint Research: H1 foldable display panel shipment research](https://counterpointresearch.com/en/insights/in-fold-panel-growth-signals-h2-2026-recovery-in-foldable-smartphone-panel-shipments-despite-h1-decline)  2026 (accessed 2026-12-24)

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Counterpoint Research: Global Foldable Smartphone Market Analysis Q3 2026, public summary](https://counterpointresearch.com/en/reports/global-foldable-smartphone-market-analysis-q3-2026)  2026-12-08

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [Apple: iPhone Duo introduction](https://www.apple.com/newsroom/2026/09/apple-unveils-iphone-duo/)  2026-09-09

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [Apple: iPhone Duo arrives at Apple Stores worldwide](https://www.apple.com/newsroom/2026/10/iphone-duo-arrives-at-apple-store-locations-worldwide/)  2026-10-23

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [Apple: iPhone Duo US technical specifications](https://support.apple.com/en-us/148588)  2026 (accessed 2026-12-24)

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [Samsung US: Repair Cost](https://www.samsung.com/us/support/repair-cost/)  accessed 2026-12-24

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [Samsung US: Galaxy Z Fold8 Ultra, Fold8 and Flip8 launch](https://news.samsung.com/us/samsung-galaxy-z-fold8-ultra-fold8-flip8-foldables-perfected-every-way-of-living/)  2026-07-22

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Samsung US: New Galaxy Z lineup begins retail rollout](https://news.samsung.com/us/samsung-launches-galaxy-z-fold8-ultra-fold8-flip8-watch-ultra2-watch9/)  2026-08-07

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Huawei: Pura X Max specifications](https://consumer.huawei.com/cn/phones/pura-x-max/specs/)  accessed 2026-12-24

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Xiaomi / HKEX: Results for three and nine months ended September 30, 2026](https://www.hkexnews.hk/listedco/listconews/sehk/2026/1124/2026112400538.pdf#page=4)  2026-11-24

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [Samsung: Engineering interview, Galaxy Z series](https://news.samsung.com/global/interview-galaxy-unpacked-july-2026-inside-the-engineering-behind-the-latest-galaxy-z-series)  2026 (accessed 2026-12-24)

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [SCHOTT: UTG product brief](https://media.schott.com/api/public/content/93ea3c1253ce4512b0e95a388ccdfef8?download=true&v=da601ac8#page=1)  2021-06

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [Samsung Display: Fold7 display panel 500,000-fold test](https://global.samsungdisplay.com/31384)  2025-07-22

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [Samsung Display: TriFold OLED panel production and test](https://global.samsungdisplay.com/31449?type=main)  2026-04-29

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [IEC: IEC 62715-6-1:2018 Flexible display deformation tests](https://webstore.iec.ch/en/publication/59479)  2018

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [IEC: IEC 62715-6-23:2024 Misaligned folding test](https://webstore.iec.ch/en/publication/65301)  2024

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [IEC: IEC 62715-6-22:2026 Crease and waviness measurement](https://webstore.iec.ch/en/publication/96176)  2026

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [EU: Commission Regulation (EU) 2023/1670 consolidated text](https://eur-lex.europa.eu/eli/reg/2023/1670/2025-06-20/eng)  2025-06-20 consolidated

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [Triumph Science & Technology (凯盛科技): 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-26/1225506693.PDF)  2026-08-26

<a name="ref-22"></a><a name="user-content-ref-22"></a>

[22] [Triumph Science & Technology (凯盛科技): 2025 annual report](https://static.cninfo.com.cn/finalpage/2026-03-31/1225061795.PDF#page=9)  2026-03-31

<a name="ref-23"></a><a name="user-content-ref-23"></a>

[23] [Lens Technology (蓝思科技): Investor relations activity record 2026-004](https://static.cninfo.com.cn/finalpage/2026-08-25/1225500631.PDF)  2026-08-25 published

<a name="ref-24"></a><a name="user-content-ref-24"></a>

[24] [Jiangsu Gian Technology (精研科技): 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-29/1225532717.PDF)  2026-08-29

<a name="ref-25"></a><a name="user-content-ref-25"></a>

[25] [Jiangsu Gian Technology (精研科技): Investor relations activity record June 11](https://static.cninfo.com.cn/finalpage/2026-06-11/1225366356.PDF#page=1)  2026-06-11

<a name="ref-26"></a><a name="user-content-ref-26"></a>

[26] [Wuhu Token Sciences (长信科技): 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-28/1225520930.PDF#page=12)  2026-08-28

<a name="ref-27"></a><a name="user-content-ref-27"></a>

[27] [Omdia: Foldable smartphone display shipments forecast](https://omdia.tech.informa.com/pr/2026/oct/foldable-smartphone-display-shipments-forecast-to-increase-44percent-in-2026-as-wider-screens-gain-ground)  2026-10-21

## Related Regulatory and Exchange Filings

[Triumph Science & Technology: H1 2026 Report](https://static.cninfo.com.cn/finalpage/2026-08-26/1225506693.PDF)

[Gian Technology: H1 2026 Report](https://static.cninfo.com.cn/finalpage/2026-08-29/1225532717.PDF)

[EU Regulation 2023/1670 Consolidated Text](https://eur-lex.europa.eu/eli/reg/2023/1670/2025-06-20/eng)

## Image credit

[Samsung Galaxy Z Flip7 FE Its Look When Closed](https://commons.wikimedia.org/wiki/File:Samsung_Galaxy_Z_Flip7_FE_Its_Look_When_Closed.jpg)[ · X-SHLIED](https://commons.wikimedia.org/wiki/User:X-SHLIED)[ · CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped and resized. Photo taken January 21, 2026 of the Samsung Galaxy Z Flip7 FE in its closed state, illustrating the folded body, hinge and cover display.

