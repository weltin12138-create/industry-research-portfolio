# Domestic Semiconductor Substitution in China: Export Controls, AI Computing Gaps and Industry Strategies

Weltin Shao　｜　Data as of December 2026

Keywords: Export controls, Domestic semiconductor substitution, AI accelerators, Wafer manufacturing, High-bandwidth memory, Advanced packaging

## 01　The export control landscape

In December 2026, both chambers of the United States Congress passed the Export Controls Modernization Act of 2026 (S.6088), which was presented to the President on December 21. As of December 24, the latest congressional record shows the bill as presented to the President, with no record of its having been signed into law. Congress initiated the legislation; the Bureau of Industry and Security (BIS) within the Department of Commerce implements the existing export controls, and the Department of State has a consultative role in certain equipment reviews and international coordination activities contemplated by the bill. [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)

Meanwhile, Chinese industrial enterprises above the designated size produced 550.8 billion integrated circuits in the first eleven months of 2026, up 22.2% year on year. This growth preceded the passage of the December bill. Chinese factories manufacture both general-purpose chips for appliances, vehicles and industrial equipment and products for high-performance computing. Aggregate output measures the scale of manufacturing activity. Reliable supply of a particular advanced chip also requires its production line, memory, packaging and software to be ready for delivery. [\[3\]](#user-content-ref-3)

**Exhibit 01    Effective rules and legislation awaiting signature｜US advanced computing and manufacturing policy**

| Date and status | Activities affected | Implications for company decisions |
| --- | --- | --- |
| October 2022: BIS rules issued for phased implementation; updated October 2023 | Certain advanced computing chips, manufacturing equipment, related end uses and support activities | Sellers should assess licensing requirements by product and customer end use; fabs must also consider ongoing access to equipment and services |
| December 2024: BIS expands controls | Additional manufacturing equipment, related software and certain high-bandwidth memory (HBM) | Assessing advanced computing supply now extends beyond processors to memory, equipment and software |
| January 15, 2026: licensing review policy effective | Qualifying products such as the H200 and MI325X may be reviewed case by case for direct exports from the United States to China or Macau | Delivery schedules still depend on specific licenses, customers and delivery conditions |
| November 19, 2026: BIS interim final rule effective | Certain supplies of advanced chips to overseas data centers providing remote computing access under specified conditions; rescission of the previous AI Diffusion Rule | Suppliers must examine data center customers, service recipients and remote access |
| December 15, 2026: new BIS rule effective | Worldwide licensing requirements, with specified exceptions, for certain backside power delivery design and manufacturing software and technology | Verify the relevant software functions and distinguish specified controlled functions from the entire design tool suite |
| December 18, 2026: Entity List revisions effective; published December 22 | Addition of 47 entities across multiple locations, for different reasons | Verify each transaction party and relevant license conditions; this action is separate from the bill passed on December 21 |
| December 20–21, 2026: S.6088 passes both chambers and is presented to the President | Proposed statutory chip licensing and approval requirements, equipment and facility reviews, and international coordination | Comply with existing rules in procurement plans and model a separate delivery scenario if the bill becomes law |

Sources: [\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9)[\[10\]](#user-content-ref-10)[\[11\]](#user-content-ref-11)[\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2). Scope and effective dates of BIS rules; congressional action records and Sections 2–3 of the enrolled bill.

According to the congressional action record, the Senate passed the bill by unanimous consent on December 20, and the House passed it the following day, by 331 votes to zero. If enacted, Section 2 would impose statutory licensing requirements on certain advanced chips supplied to specified entities. Licenses for restricted chips would have to be denied for the destinations or entities defined in the legislation. For certain other licenses, the application, proposed authorization and supporting certifications would have to be provided to Congress at least 15 days before approval. The proposed section also requires a final rule within 60 days of enactment, addressing remote access by specified entities and computing thresholds prescribed by the responsible agency. [\[1\]](#user-content-ref-1)[\[12\]](#user-content-ref-12)[\[2\]](#user-content-ref-2)

Section 3 brings certain advanced packaging equipment used in through-silicon via deposition, etching and chip bonding within the scope of review. The enrolled bill requires the Department of Commerce, in coordination with the Department of State and others, to complete a review of critical equipment and facilities within 90 days of enactment and advance the associated certifications and rulemaking within 150 days, subject to the statutory conditions. These deadlines run from enactment, not presentation to the President. The bill would also require an interim final rule concerning specified chip security verification mechanisms within one year of enactment; the detailed requirements remain to be determined. On December 21, the Dutch government stated that it already maintains targeted export controls and would work with EU partners to oppose implementation of the US MATCH provisions. Congressional passage and changes to other jurisdictions' rules therefore remain distinct steps requiring international coordination. [\[2\]](#user-content-ref-2)[\[13\]](#user-content-ref-13)

**Exhibit 02    How licensing changes affect supplier financials｜NVIDIA financial disclosures; Unit: USD billion**

| Period and product | Company disclosures | Business implications |
| --- | --- | --- |
| Quarter ended April 27, 2025, H20 | Sales of 4.6 before new license requirements; 2.5 in additional revenue associated with products not shipped in that quarter | Recognized sales and products customers did not receive |
| Same quarter, H20 | Charge of 4.5 for excess inventory and purchase obligations | Suppliers have already procured inventory or incurred purchase commitments; demand changes affect inventory valuation and profit |
| Nine months ended October 25, 2026, H200 | Licenses for certain Chinese customers obtained from February; only part of the licensed volume was actually shipped; related inventory and purchase obligation charge of approximately 0.4 | After licensing, actual customer procurement, delivery and inventory management are still necessary |

Sources: [\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15). NVIDIA FY2026 first-quarter earnings release and FY2027 third-quarter Form 10-Q, export control and inventory disclosures.

The USD 4.5 billion H20 charge was an expense recognized in the period, whereas USD 2.5 billion represented revenue associated with shipments that could not be completed. One reflects resources already committed to the supply chain; the other reflects a sales opportunity. They have distinct implications for reported profit and the sales and delivery schedule. By November 2026, NVIDIA stated that it had decided to stop shipping H200 products to China and was not seeking licenses for subsequent models at that time. Although certain licenses had been obtained previously, the company reported restrictions on sales in China, leaving some authorized quantities unsold. [\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15) These purchasing outcomes reflect policies on both sides as well as company decisions. The Chinese customer's immediate question is when the planned computing capacity can go live. A shipment delay can generate orders for a domestic supplier only when its alternative solution passes the customer's business acceptance tests.

## 02　Implications across the semiconductor supply chain

Integrated circuits are manufactured domestically and also move across borders as intermediate goods for processing and resale. In 2025, China imported 591.7 billion integrated circuits worth RMB 3,035.5 billion and exported 349.5 billion worth RMB 1,444.2 billion. In the same year, import volume grew 7.8% and export volume grew 17.4%, showing that domestic manufacturing and cross-border purchasing can expand simultaneously. Breaking down trade flows by product and production stage helps identify the demand facing direct delivery constraints. [\[16\]](#user-content-ref-16)

**Exhibit 03    Integrated circuit imports and exports both grew in 2025｜China's merchandise trade; Unit: 100 million units and RMB 100 million**

![China's 2025 integrated circuit imports and exports by quantity and value](assets/ic-trade-2025.en.svg)

Sources: [\[16\]](#user-content-ref-16). National Bureau of Statistics, Statistical Communiqué on China's 2025 National Economic and Social Development, Tables 11 and 12.

The import and export product mixes differ and include chips moving across borders for further processing. To estimate orders domestic vendors can fulfill, demand and capacity need to be matched by product category and processing stage. Automakers buying power-management chips, for example, consider reliability within specified temperature ranges and multiyear supply arrangements. Data center accelerator customers also consider timely delivery of suitable HBM, packaging and software. The same increase in total chip output has different implications for these two purchasing decisions.

**Exhibit 04    How export control risks spread across supply chain stages｜Supply chain assessment framework**

| Stage | How the impact spreads | Evidence needed for decisions |
| --- | --- | --- |
| Advanced chip design and manufacturing | Electronic design automation (EDA), available design IP blocks and the manufacturing process must be compatible; changing one element may prolong qualification | Design closure, fabricated silicon returned after tape-out, and customer qualification for the same product |
| Manufacturing equipment and materials | Maintenance, spare parts and material formulations jointly affect production line consistency | Actual operating hours, yield, consumable consistency and repeat purchases on a specified line |
| Mature-node products | Buyers emphasize supply duration, reliability and cost; capacity expansion and supplier transitions have separate timelines | Shipment and customer adoption by product; monitor pricing and utilization as supply and demand change |
| HBM and advanced packaging | Stacked memory, package interconnects, cooling and testing must work together; systems may face a bottleneck even when processors are available | Packaging yield, reliable supply and customer acceptance for specified capacity and bandwidth configurations |
| Accelerator systems and software | Models, runtime software, interconnects and operations jointly determine service capability; migration costs persist after delivery | Qualifying output, tail latency, task success rate and unit service cost for the same workload |

Sources: [\[7\]](#user-content-ref-7)[\[9\]](#user-content-ref-9)[\[2\]](#user-content-ref-2)[\[17\]](#user-content-ref-17). Based on the relevant rules, enrolled legislation and public system benchmarks; decision criteria are the author's analysis.

In advanced manufacturing, changes to tools or equipment may require downstream process stability to be reconfirmed. Equipment sales demonstrate demand for a specific product; sustained fab deliveries also require adjacent processes, equipment maintenance and material batches to meet specifications. Mature-node products may have several usable process options; constraints often concern requalification costs, demand durability and pricing after capacity additions. ASML reported worldwide net system sales of EUR 8.4 billion in the third quarter of 2026. China accounted for 23% by shipment destination, while extreme ultraviolet (EUV) lithography accounted for 49% of worldwide net system sales by technology. The 23% describes where equipment was shipped; the 49% describes what equipment was sold worldwide. ASML reports these separately. Considerable purchasing activity continues alongside specific restrictions on advanced equipment, so resources should be allocated by product and production line. [\[18\]](#user-content-ref-18)

## 03　Manufacturing and supporting capabilities

In wafer manufacturing, the initial question is how much qualifying output a fab can deliver, followed by which process technologies that output covers. Semiconductor Manufacturing International Corporation (SMIC) reports wafer shipments in 8-inch equivalents to compare output across wafer sizes. In the third quarter of 2026 it shipped 3.0337 million equivalent wafers, up approximately 21.4% year on year, while revenue rose approximately 33.9%. Revenue grew faster than volume. Identifying its sources of growth also requires examination of product prices and the revenue mix.

**Exhibit 05    SMIC's shipments grew as capacity utilization recovered｜Consolidated figures; Unit: million 8-inch-equivalent wafers, USD billion, %**

| Metric | Q3 2025 | Q2 2026 | Q3 2026 |
| --- | ---: | ---: | ---: |
| Wafer shipments | 2.4995 | 2.8695 | 3.0337 |
| Revenue | 2.382 | 3.006 | 3.190 |
| Gross profit | 0.523 | 0.761 | 0.953 |
| Gross margin | 22.0 | 25.3 | 29.9 |
| Capacity utilization | 95.8 | 93.7 | 97.3 |

Sources: [\[19\]](#user-content-ref-19). SMIC's Q3 2026 results, PDF pages 4–5; quantities and monetary amounts converted from the original reporting units.

Between the second and third quarters, capacity utilization increased by 3.6 percentage points, while gross margin rose by 4.6 percentage points. SMIC attributed the gross margin improvement to higher utilization and changes in product mix. To assess supply capability for a particular high-end product, buyers would also need its process-specific yield, monthly qualifying deliveries and customer acceptance data. Fabs planning capacity expansion must examine contracted long-term orders separately from near-term utilization.

**Exhibit 06    Equipment and materials reach different stages of qualification｜Periodic company reports, product literature and public shipment records**

| Stage and company | Verifiable progress | Evidence to monitor before the next stage |
| --- | --- | --- |
| Thin-film equipment: AMEC | Tungsten-series deposition tools received repeat production orders from key memory and logic customers | Qualification at new facilities or for the next process, plus reuse of spare parts and services |
| Epitaxial equipment: AMEC | Reduced-pressure epitaxial equipment passed qualification with mature-process customers; certain advanced processes remain in volume production qualification | Separate volume orders following qualification on advanced production lines |
| Substrate materials: Aisen | Supporting reagents for substrate production using the MSAP process are in volume supply; via-filling copper plating products remain in customer validation | Consistent filling of fine vias, followed by volume supply after multiple qualified batches |
| Lithography equipment: SMEE | The vendor lists the SSX600 series as suitable for relevant layers at 90, 110 and 280 nm on 8/12-inch lines; separate shipment records exist for packaging lithography equipment | Distinguish front-end fabrication and packaging operations; verify delivered equipment models, process layers and operating records |
| Design software: Empyrean | Tools cover the relevant complete workflows for analog, memory, radio frequency and display design; coverage of digital design continues to expand | Completion of digital design and sign-off for the intended process, followed by fabrication of qualifying chips |

Sources: [\[20\]](#user-content-ref-20)[\[21\]](#user-content-ref-21)[\[22\]](#user-content-ref-22)[\[23\]](#user-content-ref-23)[\[24\]](#user-content-ref-24). AMEC interim report, PDF pages 15–17; Aisen interim report, pages 15–16; Empyrean interim report, page 36. MSAP: modified semi-additive process.

Repeat production orders show that a customer continues purchasing equipment after obtaining operating experience. Material qualification improves the prospects for the next selection or procurement round. These milestones offer different degrees of commercial certainty. At Aisen, for example, supporting reagents for one substrate process are already in volume supply, while via-filling copper plating products are still being qualified. Within a fab, etching, thin-film deposition and lithography equipment serve distinct functions. The Netherlands requires case-by-case export licenses for certain advanced deep ultraviolet equipment sent outside the European Union. Repeat orders for domestic tungsten deposition equipment address supply in the deposition process. Substitution must therefore be evaluated by product, process and customer production line. [\[25\]](#user-content-ref-25)

**Exhibit 07    Assessing memory and packaging progress by product｜Company disclosures; Unit: RMB billion, %**

| Stage | Observable commercial or delivery evidence | Implication for AI system delivery |
| --- | --- | --- |
| CXMT: general-purpose and low-power memory | In H1 2026, revenue from DDR (double data rate) and LPDDR (low-power DDR) reached RMB 69.472 billion and RMB 78.191 billion, respectively, totaling 98.24% of revenue | Both standard memory categories have established sales; assess progress in HBM for AI systems separately |
| SK hynix: high-bandwidth memory | Reported that HBM4 had entered the main shipment phase in its third-quarter 2026 earnings announcement | Overseas suppliers have reported shipments of a specific generation; buyers must also compare capacity, bandwidth and packaging configurations |
| JCET: advanced packaging | The XDFOI chiplet integration platform has reached volume production, while a silicon photonics engine based on the platform has completed customer sampling and validation | The platform has an established production base; new products have their own bulk procurement and ramp-up processes |

Sources: [\[26\]](#user-content-ref-26)[\[27\]](#user-content-ref-27)[\[28\]](#user-content-ref-28). CXMT interim report, PDF page 144; SK hynix Q3 2026 earnings; JCET interim report, PDF page 12.

DDR and LPDDR together accounted for 98.24% of CXMT's revenue in H1 2026, reflecting its foundation in general-purpose and low-power memory. HBM stacks memory dies to provide high data bandwidth close to the processor. Assessing domestic supply progress in this segment requires product-specific HBM specifications, packaging qualification and actual shipments. Similarly, JCET's established platform may shorten the qualification path for new products, but volume shipments of a silicon photonics engine still depend on customer product development and bulk orders.

## 04　Comparing AI computing capabilities

What users purchase is a model service. A model may respond rapidly at low concurrency, but output speed and response time can change markedly when many users access it simultaneously. Assessing the gap between domestic and overseas platforms requires differentiating training, which updates model parameters using data, prefill, which processes the input prompt, and decoding, which generates output tokens sequentially. These workloads place different demands on computation, memory and interconnects.

**Exhibit 08    Public evidence measures distinct aspects of platform scale, training adoption and inference performance｜Vendor disclosures and open-source projects; Unit: devices, EFLOPS, TB, device-hours**

| Level of analysis | Public information | What it shows |
| --- | --- | --- |
| Domestic system specifications | Huawei exhibited a 1,024-device Atlas 950 supernode in July, rated at 1 EFLOPS in FP8 and 2 EFLOPS in FP4, with a unified address space of 256 TB | System scale and vendor-rated performance at different precisions; measure service speed using a specific model |
| Model training adoption | On December 14 DeepSeek disclosed that Flash-1214 had been jointly trained on NVIDIA and Ascend 950DT accelerators and released | Confirms domestic hardware participation in mixed-platform training; comparative workload shares, energy and time to target quality remain to be disclosed on a consistent basis |
| Historical training workload | DeepSeek-V3's technical report records 2.788 million H800 device-hours for formal training, including 2.664 million for pretraining, 119,000 for context extension and 5,000 for post-training | Documents completed training work and provides a reference for future comparisons on the same task |
| Latest overseas commercialization | NVIDIA disclosed in November that shipments of Vera Rubin NVL72 had begun | The international reference platform is also advancing; measurements against earlier hardware reflect a particular point in time |

Sources: [\[29\]](#user-content-ref-29)[\[30\]](#user-content-ref-30)[\[31\]](#user-content-ref-31)[\[32\]](#user-content-ref-32). EFLOPS: exaflops, or 10^18 floating-point operations per second; FP8 and FP4 indicate 8-bit and 4-bit floating-point precision; TB denotes terabytes; one device-hour is one device operating for one hour.

Huawei reports specifications for a complete supernode. Connecting more accelerators can expand the size of workloads supported, while software's ability to distribute work evenly affects actual throughput. Huawei disclosed that more than 750 Ascend 384 supernodes from the prior generation had been deployed. In September, the company reported that a 256,000-device Atlas 950 cluster was being deployed and the next-generation Atlas 960 was under testing. Overseas, AWS announced on December 1 that Rubin instances were generally available in selected regions. These disclosures relate to deployed units, systems under construction and services that customers can procure, respectively. [\[29\]](#user-content-ref-29)[\[33\]](#user-content-ref-33)[\[34\]](#user-content-ref-34) Joint training on domestic and overseas accelerators has begun. To compare the speed or energy efficiency of training the same model, both platforms must provide operating records on the same data, target quality and training configuration. Computing resources are one input to model development, and training time affects the pace of iteration. Model capabilities ultimately depend on accuracy and completion quality on the same application tasks.

**Exhibit 09    The decoding performance gap varies with concurrency｜Project authors' offline benchmark, approximate values read from public charts; Unit: output tokens per second per device**

![Offline decoding throughput per device at three concurrency levels](assets/decode-throughput.en.svg)

Sources: [\[17\]](#user-content-ref-17)[\[35\]](#user-content-ref-35). DeepSeek's DeepInfer project, archived December 12 version, decoding performance charts. Each system used 64 devices within one high-speed interconnect domain, with a context length of 131,072 tokens. Values are approximate readings from the published curves.

For the V4.1-Flash model configuration in the test, when each data-parallel replica processed 16 requests, per-device throughput was approximately 4,700 tokens per second on the Ascend 950DT and 5,400 on NVIDIA SM100. The former achieved approximately 87% of the latter. Increasing concurrency to 64 requests yielded approximately 8,400 and 18,000 tokens per second respectively. At 256 requests, throughput was approximately 9,900 and 27,600, or a relative performance level of about 36%. The domestic platform came closer to its reference at lower concurrency in this benchmark, while the reference gained more aggregate throughput at higher concurrency. Under the offline benchmark's conventions, dividing per-device throughput by requests per replica gives approximately 294 and 338 tokens per second per user in the 16-request case, compared with 39 and 108 at 256 requests. These estimates concern decoding speed; live requests also undergo queuing and scheduling. Businesses must select systems according to their own concurrency distribution and response-time requirements, balancing aggregate service capacity with individual user experience.

The decoding benchmark uses Flash-1017 by default. It assumes the model accepts 75% of speculative draft tokens. The project's published prefill tests used 4 NVIDIA GPUs and 8 Ascend NPUs respectively; the exhibit compares only decoding, using 64 devices in each system. Live services also handle incoming requests, scheduling and recovery from failures, and users care particularly about receiving results promptly at peak demand. SM100 identifies the NVIDIA architecture used in this benchmark. Commercial availability of newer overseas platforms and the offline benchmark represent separate evidence. The benchmark highlights software and deployment priorities, but comparison against the latest platform requires further testing on the same workloads.

Actual deployment also depends on whether memory can accommodate the model and whether data can be read promptly when generating each token. Huawei's published specifications for one 64-NPU Atlas 950 rack indicate 96 GB per processor and peak memory bandwidth of 4.0 TB/s. AWS's specifications for its P7-Rubin instances list 252 GB of HBM4 per GPU and up to 16 TB/s of peak bandwidth. This is approximately four times the rated memory bandwidth of the former, although actual usable bandwidth depends on model architecture, batching, parallel execution and software scheduling. Customers can first check that memory and multi-device configurations can accommodate weights and runtime caches, then compare solutions that meet the capacity requirement on practical workloads. [\[36\]](#user-content-ref-36)[\[37\]](#user-content-ref-37)

**Exhibit 10    The performance gap depends on the relative growth of effective throughput｜Unit: index points, %**

| Next iteration | Domestic / overseas throughput growth | Next domestic / overseas index | Next domestic throughput as % of overseas |
| --- | --- | --- | ---: |
| Both improve at the same rate | 40% / 40% | 70 / 140 | 50.0% |
| Domestic platform improves faster | 70% / 30% | 85 / 130 | 65.4% |
| Overseas platform improves faster | 20% / 60% | 60 / 160 | 37.5% |

Source: Author's normalized scenario

To illustrate how the gap can evolve, assume that on a fixed task the current effective throughput is indexed at 100 for an overseas platform and 50 for a domestic platform. If both improve by 40%, the domestic-to-overseas ratio remains 50%. If the domestic platform improves by 70% and the overseas platform by 30%, the ratio rises to 85 ÷ 130, or approximately 65.4%. Conversely, even if the domestic platform improves by 20%, the ratio falls to 37.5% if the overseas platform improves by 60%. The starting points and growth rates are hypothetical and do not derive from the measured platforms discussed earlier. Whether domestic system improvements translate into catching up depends on timely software optimization for new hardware and the ability to meet quality, energy consumption and response-time requirements after scaling.

## 05　From product adoption to repeat purchasing

As computing demand grows, customers often test an independently verifiable workload before increasing purchases. The first test establishes whether a solution can run on the current configuration. Sustained purchasing depends on reliable service after model updates, deployment software that can be reused for the next customer, and suppliers' ability to collect payments on schedule. Public financial disclosures provide a way to compare technical progress with actual revenue, changes in customer composition and cash requirements.

**Exhibit 11    Three commercial indicators of customer adoption｜Company disclosures; Unit: RMB million, %**

| Business activity | Observable business figures | Purchasing questions to track |
| --- | --- | --- |
| Design IP licensing: VeriSilicon | In H1 2026, chip IP licensing revenue was approximately RMB 293 million and royalty revenue approximately RMB 56 million | Licensing reflects design adoption; royalties are recognized under conditions including the licensee's production sales, allowing separate tracking of design adoption and downstream volume production |
| Accelerator sales: Biren Technology | Customer F contributed approximately RMB 183 million in 2024. In 2025 this customer's share of group revenue was below 10%, yielding an upper bound of approximately RMB 103.46 million | Using the disclosed upper bound, the revenue decline exceeds 43.58%. Evaluating sales expansion also requires tracking customers' subsequent orders |
| Inventory and delivery: Cambricon | At the end of September 2026, inventory and prepayments together had increased by RMB 9,021 million from year-end 2025; bills payable and trade payables together increased by RMB 5,677 million | Inventory preparation and supplier payment balances change during business expansion; sustained delivery requires operating funds |

Sources: [\[38\]](#user-content-ref-38)[\[39\]](#user-content-ref-39)[\[40\]](#user-content-ref-40). VeriSilicon interim report, PDF pages 17, 169–170 and 235–236; Biren annual report, PDF page 137 (printed page 136); Cambricon third-quarter report, pages 6–7.

When customers move from trials to large-scale purchasing, suppliers must address at least two questions. The first concerns the technical cost of repeat deployment, including whether a second installation still requires considerable software rewriting. The second concerns financing arrangements, such as when suppliers must pay for inventory and when customers complete acceptance and pay. Biren's customer F and Cambricon's balance-sheet changes illustrate distinct aspects of revenue durability and inventory financing. For buyers, the first shipment confirms an initial delivery schedule; repair response times and on-time delivery rates across repeat purchases provide better insight into long-term service capability.

## 06　Unit service cost and delivery capacity

Lower hardware purchase costs do not always reduce the cost per request for a text inference service. Customers also pay for electricity, migration and operating support. Annual qualifying output from a system depends on actually available operating hours and throughput. The following scenario compares two hypothetical new purchases from the same starting point, holding model quality, input and output length, concurrency distribution and tail-latency limits constant. Equipment costs are allocated across qualifying output. An owner considering early replacement instead compares future avoidable cash flows: continued operation against new investment, migration and parallel-operation costs, net of proceeds from disposing of existing hardware. Past payments are sunk costs.

**Exhibit 12    Procurement and operating assumptions for two inference systems｜Unit: RMB thousand, hours, kW, RMB/kWh, tokens per second**

| Item | Reference new purchase | Domestic candidate |
| --- | ---: | ---: |
| System purchase price / useful life | RMB 1,200 thousand / 3 years | RMB 900 thousand / 3 years |
| Annual other operating expenses / one-time first-year migration | RMB 200 thousand / 0 | RMB 200 thousand / RMB 100 thousand |
| Facility power while running / electricity price | 10 kW / RMB 0.8 | 12 kW / RMB 0.8 |
| Annual operating time under the scenario | 6,000 hours | 6,000 hours |
| Full-system output meeting service quality and latency requirements | 2,000 tokens/s | 1,500 tokens/s |

Source: Author's scenario

The purchase price is spread equally over three years. Facility power includes cooling, while other operating expenses cover standby during non-operating periods and other outlays. Under these assumptions, the reference system produces 2,000 × 3,600 × 6,000, or 43.2 billion qualifying tokens annually; the domestic candidate produces 32.4 billion. These are the author's full-system workload assumptions, distinct from the previous section's per-device offline benchmark results.

**Exhibit 13    A lower purchase price can coexist with a higher unit service cost｜no repeated migration in later years; Unit: RMB per million qualifying output tokens**

![Unit service cost for the same workload in year one and after migration](assets/tech-model-cost.en.svg)

Source: Author's scenario; inputs are in Exhibit 12.

The reference new purchase incurs annual equipment cost allocation of RMB 400,000, operating expenses of RMB 200,000 and electricity costs of RMB 48,000, totaling RMB 648,000. This results in a cost of RMB 15.00 per million qualifying tokens. The domestic candidate costs 25% less to purchase but requires RMB 100,000 in first-year migration expenditure, bringing the annual cost to RMB 657,600. This amount is spread over only 32.4 billion tokens, yielding RMB 20.30 per million. After the one-time migration is completed, its unit cost falls to RMB 17.21. Suppliers who can reuse the same software for a subsequent customer can reduce repeated migration effort. Further narrowing the cost gap requires increasing qualifying output per unit of time.

**Exhibit 14    Cost parity and on-time delivery require different conditions｜Unit: tokens per second, hours, billion tokens, RMB per million tokens**

| Decision question | Constraint | Required outcome |
| --- | --- | --- |
| Reach the reference system's unit cost in the first year | 6,000 operating hours annually; target RMB 15.00 per million tokens | Full-system throughput of at least approximately 2,030 tokens/s |
| Reach the same unit cost after migration | Annual cost falls from RMB 657,600 to RMB 557,600 | At least approximately 1,721 tokens/s (cost parity only) |
| Deliver the same 43.2 billion tokens in year one | Domestic candidate stays at 1,500 tokens/s; work is deferrable and extra hours available | Requires 8,000 hours; first-year unit cost approximately RMB 15.67 |
| Available operating time remains limited to 6,000 hours | Domestic candidate remains at 1,500 tokens/s | Only 32.4 billion tokens delivered, a shortfall of 10.8 billion |

Source: Author's scenario

Delivering 43.2 billion qualifying tokens within 6,000 hours at no more than RMB 15 per million requires both the volume and cost thresholds. Cost parity alone needs 2,030 tokens/s in year one or 1,721 thereafter. At the latter rate, 1,721 × 3,600 × 6,000 yields only 37.1736 billion tokens. The volume threshold is 2,000 tokens/s, so meeting both requirements takes at least 2,030 in year one and 2,000 thereafter. At the original 1,500 tokens/s, 8,000 operating hours raise electricity cost to RMB 76,800 and first-year total cost to RMB 676,800 while delivering 43.2 billion tokens; this schedule applies to deferrable or time-shiftable work. Only 760 of 8,760 annual hours remain for maintenance or idle time. Live services must meet peak concurrency and latency at the time users submit requests; spare machine time later does not recover missed deadlines. If peak capacity is insufficient, assess the full cost of additional equipment, networking and power.

## 07　Priorities for domestic substitution by stage

For buyers, longer delivery times, rising prices or changes in the scope of available supply increase the value of identifying a second supplier. Reliable supply also depends on technology, financing and service. Investment should correspond to the evidence available at each stage: products that already receive volume orders can be qualified with more customers or lines, while products still being sampled are better suited to a pilot that can be discontinued.

**Exhibit 15    Criteria for advancing different supply chain segments**

| Segment | Near-term actions | Conditions for advancing |
| --- | --- | --- |
| Materials and equipment with stable deliveries | Qualify a second source with comparable customers or production lines; establish yield, rework and downtime standards in advance | Subsequent batches meet the same production-line standards as the incumbent solution and secure independent repeat orders |
| Advanced processes, HBM and new packaging | Jointly qualify a complete product, recording design, memory, packaging and testing results separately | Successive batches meet the agreed specifications; the system customer has accepted delivery and after-sales support and further supply are feasible |
| Text inference and enterprise applications | Begin with real workloads using lawfully accessible data and manageable request volumes; compare output quality, latency, energy and migration effort on both systems | Consistently meet standards during actual peak demand, with unit cost and expansion spending within the purchasing budget |
| Long-duration general-purpose training | Test model convergence, cluster stability, communication overhead and recovery early; expand in stages while retaining a reference solution | Larger training runs continue to meet the same target quality, supported by verifiable schedules, power and maintenance plans |

Source: Author's recommendations

For industrial customers, the quickest gains generally start with existing procurement contracts. Identify the specific components that would be most difficult to replenish following a disruption, and reserve shared qualification windows for alternatives. Software and accelerator suppliers can create value beyond their initial large-scale demonstrations by investing in reusable software, failure records and customer acceptance tools. These can lower deployment costs for the second customer and help buyers determine expansion timing based on real operating evidence.

Public investment can prioritize shared qualification infrastructure. Materials startups often need cross-company cooperation for reliability testing, failure analysis and small-batch customer trials. Public testing facilities can publish their test methods, failure categories and repeat test results while protecting customer intellectual property. For computing platforms, independent comparison using the same models, quality thresholds and electricity measurement boundaries is more useful for purchasing than demonstrations focused solely on peak performance. R&D support at critical stages can be allocated in milestones tied to qualification, repeat deliveries and reuse across customers. Common software interfaces and test standards are well suited to open specifications and compatibility testing. Where outside technology is still required, lawful purchases, authorized technical cooperation and after-sales service can support the transition. Basing capacity additions on verified demand also helps prevent multiple regions investing to serve the same unconfirmed orders.

## 08　Conclusions and outlook

### Overall assessment

Combining policy developments, supply chain operating figures and computing-service benchmarks, China's semiconductor substitution progress and future opportunities can be considered from three perspectives.

**First, export controls increase the value of supply chain diversification, while domestic products need actual delivery capacity to capture additional demand.** After the H20 licensing requirements changed in 2025, NVIDIA reported that products associated with USD 2.5 billion in revenue could not be shipped that quarter and recognized a USD 4.5 billion charge related to inventory and purchase commitments. Although certain H200 licenses were obtained in 2026, actual sales remained below authorized quantities. Meanwhile, China produced 550.8 billion integrated circuits in the first eleven months of 2026, up 22.2% year on year. With import and export volumes both increasing in 2025, the manufacturing base offers scope to expand domestic supply, while addressable substitution demand must still be estimated by product category. [\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15)[\[3\]](#user-content-ref-3)[\[16\]](#user-content-ref-16)

Domestic suppliers need to demonstrate sustained delivery after securing trial opportunities. Calculated using the disclosed revenue ceiling, Biren's former major customer F generated over 43.58% less revenue for the company in 2025 than in 2024. By September 2026, Cambricon's inventory and prepayments had increased by RMB 9.021 billion in total from the prior year-end, while bills payable and trade payables together had increased by RMB 5.677 billion over the same period. The first case concerns the durability of customer orders and the second illustrates changes in inventory preparation and supplier payment balances. Suppliers need cash budgets based on actual payment and collection schedules to fulfill additional demand consistently. [\[39\]](#user-content-ref-39)[\[40\]](#user-content-ref-40)

**Second, public disclosures show an established supply base in certain individual products; broader substitution requires coordination across complementary parts of the supply chain.** In the third quarter of 2026, SMIC's wafer shipments grew approximately 21.4% year on year, consolidated revenue increased approximately 33.9% and capacity utilization reached 97.3%. AMEC has secured repeat production orders for certain thin-film equipment, and Aisen is supplying certain substrate materials in volume. These developments support the expansion of second-source procurement. At JCET, the XDFOI platform has reached volume production and a silicon photonics engine based on it has completed customer sampling and qualification, with bulk orders still to be monitored. DDR and LPDDR accounted for 98.24% of CXMT's H1 2026 revenue, while SK hynix disclosed that HBM4 had entered the main shipment phase. Volume production of general-purpose products can therefore support further R&D, whereas advanced computing systems require design tools, fabrication processes, memory and packaging to meet specific customer acceptance criteria together. Investment should address outstanding component and process constraints as products progress toward joint system qualification and sustained delivery. [\[19\]](#user-content-ref-19)[\[20\]](#user-content-ref-20)[\[21\]](#user-content-ref-21)[\[26\]](#user-content-ref-26)[\[27\]](#user-content-ref-27)[\[28\]](#user-content-ref-28)

**Third, the relative AI computing gap varies by workload, and actual service costs will affect the scope for adoption.** In the DeepInfer offline decoding benchmark, Ascend 950DT per-device throughput was approximately 87% of SM100 at 16 requests per replica, but approximately 36% at 256 requests per replica. High-concurrency workloads warrant close assessment of actual service speed, energy and software efficiency. Shipments of NVIDIA's Vera Rubin have already begun, with overseas platforms continuing to advance. [\[17\]](#user-content-ref-17)[\[35\]](#user-content-ref-35)[\[32\]](#user-content-ref-32)

In the same-start new-purchase scenario, the domestic candidate costs 25% less up front, yet first-year service cost is RMB 20.30 per million qualifying tokens versus RMB 15.00 for the reference system. After migration, the candidate costs RMB 17.21 per million. Delivering 43.2 billion qualifying tokens in 6,000 hours at or below RMB 15 per million requires at least 2,030 tokens/s in year one and 2,000 thereafter. At the original throughput, time-flexible work requires 8,000 hours, leaving only 760 hours for maintenance or inactivity; first-year unit cost is about RMB 15.67 per million. Separately verify live peak concurrency and tail latency. Expand deployments that pass quality, delivery and unit-cost acceptance together, using software reuse to reduce deployment costs for subsequent customers.

### Future outlook

The following three periods are observation windows in which progress should be assessed against actual policy and business developments.

**Near term (approximately the next year): securing supply and expanding proven products.** As of the research cutoff, S.6088 had been presented to the President. If enacted, chip licensing, equipment reviews and subsequent rules would proceed under their respective procedures. The Dutch government's stated opposition to the implementation of MATCH provisions also makes specific rule changes in other jurisdictions important to monitor. Domestic customers can comply with existing rules while prioritizing second-source qualification where suppliers have production records. Equipment and materials companies should match expansion to consistent product quality across batches, cash collection and new orders, scaling back or delaying additional investment if orders fall short. [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)[\[13\]](#user-content-ref-13)

**Medium term (approximately one to three years): complementary capabilities and cost competition.** If key components can be supplied reliably, system stability, actual throughput and cost will become important competitive measures for advanced manufacturing and computing systems. Domestic computing platforms will be better placed to expand sales when customers receive reliable inference service meeting the same quality, latency and peak-demand requirements. In model training, mixed-platform training using domestic accelerators has already been demonstrated. The next step is to monitor training duration, energy use, failure rates and deployment efficiency across customers at the same target quality. Industry funding can be allocated in stages against complete-system qualification, software reuse and sustained delivery. [\[30\]](#user-content-ref-30)

**Long term (beyond three years): effective computing improvement and industry coordination.** The relative gap depends on progress on both sides. In the earlier hypothetical scenario, starting with domestic throughput at 50% of the overseas level, improvements of 70% and 30% respectively in the next iteration would raise the ratio to approximately 65.4%; improvements of 20% and 60% respectively would reduce it to 37.5%. If domestic manufacturing, memory, packaging and software develop consistent joint qualification capabilities, substitution can potentially expand from individual components to more complete systems while reducing migration and delivery costs for new customers. If reliable supplies of critical inputs improve slowly, frontier model training time and costs may increase, affecting the pace of research iteration. Long-term investment should focus on open compatibility standards, shared testing infrastructure, lawful procurement and technical cooperation, with priorities adjusted according to the operating results of each iteration.

### Decisions and monitoring indicators

**Exhibit 16    Developments that could change procurement and industry investment**

| Question | Information and review milestones | Decision triggers |
| --- | --- | --- |
| Have legal requirements changed? | Congressional action records, public law numbers; Commerce rules' scope and effective dates; actual licenses applicable to transaction parties | Update compliance checklists and delivery scenarios; verify required licenses or uncertain status with compliance staff before committing to procurement |
| Can domestic supply be sustained? | Quarterly review of customer acceptance, repeat purchases, actual shipments, spare parts and service timelines by product | Increase second-source purchases for products with reliable deliveries; keep products in qualification at limited quantities, without early annual commitments |
| Is the computing gap narrowing or widening? | Retest the same workloads with each hardware or software upgrade; record peak concurrency, training completion time, energy use and actual customer usage separately | Move resources from trials to production services only once the target workload meets requirements at an acceptable unit cost |
| What is driving improvement? | Separate growth in actual usage, existing customer repeat orders, price changes and product mix; monitor inventory, collections and after-sales service | Reassess capacity plans and cash budgets if growth mainly reflects prices or one-time stockpiling |

Source: Author's monitoring framework

China's semiconductor industry can build sustained supply from products with completed customer acceptance, while directing R&D toward constraints in complementary inputs needed for advanced products. As effective throughput increases for the same workload, unit service cost declines and repeat purchases materialize, new investment can gradually translate into durable industry competitiveness.

### Research scope and methodology

This report draws on laws, regulations, legislative records, company disclosures and original technical material publicly available as of December 2026. It covers chip design, manufacturing, supporting technologies and computing procurement for civilian industry. Company examples illustrate specific mechanisms; import and export statistics, production within China and domestic supplier sales follow their respective reporting definitions.

Open-source benchmark values are approximate readings; training device-hours, rated system performance and live inference metrics are interpreted separately. Costs and relative growth rates are hypothetical scenarios. Equipment costs are spread over three years; financing, taxes and residual value are excluded. Calculations are neither product quotations nor determinations of transaction licensing requirements.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [US Congress / GovInfo: S.6088, official legislative actions](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml)  2026-12-23

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [US Congress / GovInfo: S.6088, Export Controls Modernization Act of 2026, enrolled bill](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/xhtml/BILLS-119s6088enr.html)  2026-12-22

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [National Bureau of Statistics: Industrial value added above designated size increased by 4.6% in November 2026](https://www.stats.gov.cn/sj/zxfb/202612/t20261215_1966083.html)  2026-12-15

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [BIS: Advanced computing and semiconductor manufacturing export controls](https://www.govinfo.gov/content/pkg/FR-2022-10-13/html/2022-21658.htm)  2022-10-13

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [BIS: Revisions to advanced computing item and end-use controls](https://www.govinfo.gov/content/pkg/FR-2023-10-25/html/2023-23055.htm)  2023-10-25

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [BIS: Revisions to semiconductor manufacturing item controls](https://www.govinfo.gov/content/pkg/FR-2023-10-25/html/2023-23049.htm)  2023-10-25

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [BIS: Advanced computing, manufacturing equipment and certain HBM controls](https://www.govinfo.gov/content/pkg/FR-2024-12-05/html/2024-28270.htm)  2024-12-05

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [BIS: Revision to license review policy for advanced computing commodities](https://www.federalregister.gov/documents/full_text/html/2026/01/15/2026-00789.html)  2026-01-15

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [BIS: Addressing remote access to advanced semiconductors](https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm)  2026-11-19

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [BIS: Controls on critical quantum and semiconductor technologies](https://www.govinfo.gov/content/pkg/FR-2026-12-15/html/2026-25447.htm)  2026-12-15

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [BIS: Additions and revisions to the Entity List](https://www.federalregister.gov/documents/2026/12/22/2026-26009/additions-and-revisions-to-the-entity-list)  2026-12-22

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [US House Clerk: S.6088, Roll Call 382](https://clerk.house.gov/Votes/2026382)  2026-12-21

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [Dutch government: Statement on the passage of the MATCH Act](https://www.government.nl/documents/2026/12/21/statement-by-the-netherlands-on-the-passage-of-the-match-act)  2026-12-21

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [NVIDIA: First quarter fiscal 2026 financial results](https://investor.nvidia.com/news/press-release-details/2025/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2026/)  2025-05-28

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [NVIDIA: Third quarter fiscal 2027 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)  2026-12-09

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [National Bureau of Statistics: 2025 Statistical Communiqué](https://www.stats.gov.cn/sj/zxfb/202602/t20260228_1962662.html)  2026-02-28

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [DeepSeek: DeepInfer, offline decoding comparison for DeepSeek-V4.1-Flash](https://github.com/deepseek-ai/DeepInfer/tree/5393484725695547dbe5e84f28688ea5b11ea762#performance-benchmarks)  2026-12-12

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [ASML: Q3 2026 results presentation](https://www.sec.gov/Archives/edgar/data/937966/000162828026065813/a2026_10x14xpresentation.htm)  2026-10-14

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [SMIC: Third quarter 2026 results announcement](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1112/2026111200682.pdf)  2026-11-12

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [AMEC: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-20/1225482884.PDF)  2026-08-20

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [Aisen: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-26/1225505856.PDF)  2026-08-26

<a name="ref-22"></a><a name="user-content-ref-22"></a>

[22] [Empyrean Technology: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-29/1225525615.PDF)  2026-08-29

<a name="ref-23"></a><a name="user-content-ref-23"></a>

[23] [Shanghai Micro Electronics Equipment (SMEE): SSX600 series lithography equipment](https://www.smee.com.cn/eis.pub?differ_net=0&method=indexinfo&onclicknodeno=1_4_1_1&service=homepageService)  Undated (checked 2026-12-24)

<a name="ref-24"></a><a name="user-content-ref-24"></a>

[24] [Shanghai Municipal Science and Technology Commission: Advanced packaging lithography equipment shipment record](https://stcsm.sh.gov.cn/xwzx/mtjj/20220208/c37e308bb6f24ca3954cb08af16ec7dd.html)  2022-02-08

<a name="ref-25"></a><a name="user-content-ref-25"></a>

[25] [Dutch government: Expanded export licensing for advanced semiconductor manufacturing equipment](https://www.government.nl/latest/news/2024/09/06/the-netherlands-expands-export-control-measure-advanced-semiconductor-manufacturing-equipment)  2024-09-06

<a name="ref-26"></a><a name="user-content-ref-26"></a>

[26] [CXMT: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-29/1225529543.PDF)  2026-08-29

<a name="ref-27"></a><a name="user-content-ref-27"></a>

[27] [SK hynix: Third quarter 2026 financial results](https://news.skhynix.com/en/q3-2026-business-results/)  2026-10-28

<a name="ref-28"></a><a name="user-content-ref-28"></a>

[28] [JCET: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-21/1225487900.PDF)  2026-08-21

<a name="ref-29"></a><a name="user-content-ref-29"></a>

[29] [Huawei: Atlas 950 live demonstration at the 2026 World Artificial Intelligence Conference](https://www.huawei.com/cn/news/2026/7/atlas-950-superpod)  2026-07-17

<a name="ref-30"></a><a name="user-content-ref-30"></a>

[30] [DeepSeek: API change log, December 14, 2026](https://api-docs.deepseek.com/updates/#date-2026-12-14)  2026-12-14

<a name="ref-31"></a><a name="user-content-ref-31"></a>

[31] [DeepSeek: DeepSeek-V3 Technical Report](https://arxiv.org/html/2412.19437v2#S1.T1)  2024-12-27/2025-02-18(v2)

<a name="ref-32"></a><a name="user-content-ref-32"></a>

[32] [NVIDIA: Third quarter fiscal 2027 financial results](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027/)  2026-11-17

<a name="ref-33"></a><a name="user-content-ref-33"></a>

[33] [Huawei: Peerium computing architecture announcement](https://www.huawei.com/cn/news/2026/9/new-computing-architecture-peerium)  2026-09-17

<a name="ref-34"></a><a name="user-content-ref-34"></a>

[34] [AWS: EC2 P7-VeraRubin and P7-Rubin general availability announcement](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/)  2026-12-01

<a name="ref-35"></a><a name="user-content-ref-35"></a>

[35] [DeepSeek: DeepInfer benchmark methodology and sweeps](https://github.com/deepseek-ai/DeepInfer/blob/5393484725695547dbe5e84f28688ea5b11ea762/examples/README.md#sweeps-and-pareto-curves)  2026-12-12

<a name="ref-36"></a><a name="user-content-ref-36"></a>

[36] [Huawei Ascend: Atlas 950 SuperPoD specifications](https://www.hiascend.com/en-sg/hardware/cluster)  Product specifications; as of 2026-12-24

<a name="ref-37"></a><a name="user-content-ref-37"></a>

[37] [AWS: Amazon EC2 P7 instance specifications](https://aws.amazon.com/ec2/instance-types/p7/)  Product specifications; as of 2026-12-24

<a name="ref-38"></a><a name="user-content-ref-38"></a>

[38] [VeriSilicon: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-18/1225478749.PDF)  2026-08-18

<a name="ref-39"></a><a name="user-content-ref-39"></a>

[39] [Biren Technology: 2025 annual report (Chinese edition)](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200046_c.pdf#page=137)  2026-04-22

<a name="ref-40"></a><a name="user-content-ref-40"></a>

[40] [Cambricon: Third quarter 2026 report](https://static.cninfo.com.cn/finalpage/2026-10-24/1225620944.PDF#page=6)  2026-10-24

## Related Regulatory and Exchange Disclosures

- [US Congress: S.6088, all legislative actions](https://www.congress.gov/bill/119th-congress/senate-bill/6088/all-actions): Review the record for presidential signature or subsequent action.
- [Federal Register: Addressing remote access to advanced semiconductors](https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm): See the effective date and covered exports, reexports and in-country transfers.
- [NVIDIA: Quarterly report for the period ended October 25, 2026](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm): See management discussion and risk factors for H200 sales to China.
- [SMIC: Q3 2026 results](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1112/2026111200682.pdf#page=4): PDF pages 4–5 show consolidated results, equivalent wafer shipments and capacity utilization.




## Image credit

[5C2A5960R – Silicon Wafer 20200519](https://commons.wikimedia.org/wiki/File:5C2A5960R_%E2%80%93_Silicon_Wafer_20200519.jpg)[ · Rob Bulmahn](https://www.flickr.com/photos/rbulmahn/49914473856/)[ · CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) · Cropped and resized. Illustrative wafer photograph; not a case site.
