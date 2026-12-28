# Commercializing Industrial Humanoid Robots: From Factory Trials to Delivery at Scale

Weltin Shao　｜　Data as of December 2026

Keywords: Embodied AI, Humanoid robots, Industrial automation, Bipedal mobile manipulation, Robotics as a service, Delivery at scale

[中文](README.md) · [Download PDF](../../output/industrial-humanoid-robots-report-en.pdf) · [Main model workbook](../../output/industrial_humanoid_robots_evidence.xlsx) · [Supplemental calculations (I2 sheet)](../../output/Weltin-Embodied-R2-supplementary-calculations.xlsx)

## 01　The demand base for industrial automation

Industrial companies already use different types of robots for material handling, welding, assembly and inspection. According to the International Federation of Robotics (IFR), factories worldwide installed 603,000 industrial robots in 2025, up 11% year on year. The operational stock reached 5.079 million units, an increase of 9%. Chinese factories installed 354,000 robots in the same year, up 20% and accounting for approximately 59% of global installations. These figures indicate an established market for industrial automation equipment, as well as the experience factories have accumulated in systems integration, safety management and production data. [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)

**Exhibit 01    China is a major market for industrial robot installations｜New industrial robot installations in 2025; Unit: 10,000 robots**

![Global and Chinese industrial robot installations](assets/ifr-industrial-installations.en.svg)

Sources: [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2). International Federation of Robotics, World Robotics 2026 and related China market disclosures.

In China, domestic suppliers accounted for approximately 195,000 new industrial robot installations, or 55% of the local total, down from 57% the previous year. [\[1\]](#user-content-ref-1) The IFR has now included humanoid robots in its statistics for the first time. Suppliers reported sales of nearly 6,900 full-size humanoids globally in 2025 (approximately 7,000 according to the press release, covering robots over 140 cm tall designed for commercial and professional applications). Several vendors' products are still used mainly for testing, research and pilots. This sales measure differs from new industrial robot installations and includes non-industrial applications. Meanwhile, sales of professional transport and logistics service robots reached about 117,500 units, up 21% year on year. Given this established demand for automation, humanoid robot market analysis should start with economically valuable factory operations and identify which tasks could be served by humanoid solutions. [\[2\]](#user-content-ref-2)[\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4)

Customers seek higher production efficiency and reliable material transfer and loading between processes. At the same time, factories of different ages and with different processes have distinct physical layouts, and changes to existing workstations or product specifications may increase the cost of adapting fixed automation equipment. Humanoids capable of moving and manipulating objects offer another solution to assess. In 2025, BMW completed an approximately ten-month humanoid robot pilot at its Spartanburg plant in the United States, during which robots assisted in the production of more than 30,000 X3 vehicles. Following an earlier proof of concept, logistics operator GXO signed a multi-year robotics-as-a-service agreement with Agility Robotics. These examples provide evidence beyond demonstrations, extending to actual factory operations and procurement agreements. [\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6)

**Exhibit 02    Milestones from humanoid robot development to commercial operations｜Research and procurement framework**

| Stage | Activities completed by the plant or robot supplier | Evidence to verify |
| --- | --- | --- |
| Use-case validation | Perform several tasks at a designated workstation, recording workpieces, obstacles and safety conditions | On-site test records, task completion rates, human interventions and exception logs |
| Paid pilot | Customer pays for a defined process or service period, with agreed test objectives | Contract terms, fees, acceptance criteria and exit conditions |
| Volume delivery | Ship, install and integrate equipment on schedule; pass acceptance at individual workstations | Delivered units, delivery documents, acceptance records and revenue recognition |
| Repeat purchasing | Existing customer places a separate additional order; equipment consistently meets operational standards | Subsequent contracts, reliable operating hours, maintenance records and actual cash collection |
| Replication across customers | Reuse products, software and delivery services with another independent customer | Deployment time and cost, quality, safety and after-sales outcomes across customers |

Source: Author’s analytical framework based on the cases in this report (Exhibit 02).

These stages address whether the product can operate, whether customers are willing to pay, whether suppliers can deliver reliably and whether the service can expand. If a supplier reuses its software and workflows at a second plant, the on-site engineering resources needed for each additional unit may decline. Buyers can then compare the complete automation solution's procurement, modification, operation and maintenance costs. This report examines factory tasks, customer deployment, technical acceptance, supplier operations and same-task economics to identify the conditions for commercializing industrial humanoids at scale.

## 02　Factory tasks and automation options

Industrial embodied AI allows machines to perceive their environments through sensors and perform physical tasks using control, planning and manipulation capabilities. Factories purchase equipment or services that can support safe, reliable production. Of the industrial robots newly installed worldwide in 2025, 142,235 went to electrical and electronics, 138,429 to automotive and 108,571 to metal and machinery, together accounting for approximately 64.5% of installations. These robots already serve a range of production processes, and humanoid buyers often have access to established automation solutions. [\[2\]](#user-content-ref-2) The same material transfer task might be performed manually, by automated guided vehicles or autonomous mobile robots (AMRs), by fixed robotic arms, or by robots capable of both moving and handling objects. Humanoids are one equipment configuration within a wider automation system.

**Exhibit 03    Different automation configurations can serve the same task｜Author's procurement framework**

| Task and environment | Available options | Economic and operating measures |
| --- | --- | --- |
| Repetitive loading and unloading at fixed cycle times and workpiece positions | Fixed robotic arm, fixtures and dedicated conveying equipment | Accepted parts per hour, fixture cost, maintenance downtime, product changeover time |
| Tote transport between workstations | AMR, or combinations of mobile platforms and fixed robotic arms | Route accessibility, loading and unloading coordination, productive uptime and adaptation costs |
| Picking and manipulating objects across multiple stations on an existing line | Humanoid or other mobile manipulation equipment | Success rate across stations, on-site adaptation hours, human recovery interventions and maintenance cost |
| Small orders, frequent changes or complex human judgment | Manual work, assistive tools or selective automation | Labor cost per accepted unit, training time, occupational safety and capacity flexibility |

Source: Author’s analytical framework based on the cases in this report (Exhibit 03).

At a high-volume fixed workstation, for example, a mature robotic arm with a dedicated fixture can operate on a predetermined cycle. If operations, routes and product specifications frequently change at adjacent stations, each modification's time and cost become important. Mobile manipulation capability may add unnecessary complexity at a fixed high-volume station, but it can be more valuable where several workstations require costly recurring changes. Selection therefore depends on the entire process's accepted output, equipment cost and the practical value of additional flexibility. In DHL's loading and unloading operations, its 2025 disclosure stated that the Stretch robot could unload cartons at up to 700 cartons per hour and that the companies had signed a memorandum of understanding for additional purchases. The robot had entered commercial deployment in 2023. Because this maximum rate applies to a particular unloading task and operating conditions, customers should compare actual qualifying output under the same unloading conditions. [\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8)

**Exhibit 04    Estimating serviceable demand from real tasks｜Author's staged validation framework**

| Progressive condition | Evidence to record | Procurement implications |
| --- | --- | --- |
| The factory has ongoing repetitive work | Task volumes by workstation, product and shift | Identify stable demand and peak loads |
| The machine can complete tasks in the existing production environment | On-site demonstration and cross-shift retesting with the same parts and workflow | Identify modifications required to stations, fixtures, conveyors and safety equipment |
| Continuous production meets quality and safety requirements | First-pass acceptance, faults, human interventions and productive operating hours | Progress from a pilot to usable production capacity |
| The purchasing or operating budget covers full costs | Equipment, rental, operation, on-site integration and after-sales costs | Decide whether to expand procurement and which payment or rental model to adopt |

Source: Author’s analytical framework based on the cases in this report (Exhibit 04).

Actual factory output depends on the proportion of actions a robot completes, whether the resulting workpiece passes inspection and whether the process causes production stoppages. Starting with current production tasks, buyers can assess task frequency and acceptable downtime before identifying workstations suitable for automation. If each process requires separately developed software and tools, suppliers should include customer-specific on-site engineering resources in the real delivery cost.

## 03　Customer deployment in practice

The humanoid robot industry has released numerous technical demonstrations, but evidence of actual factory production comes primarily from customers' own disclosures. BMW, GXO and SAIC Motor illustrate adoption through production operations, service contracts and line integration respectively.

**Exhibit 05    BMW's factory pilot operating records｜Spartanburg plant, United States, 2025; Unit: months, operating hours, parts, vehicles, steps**

| Disclosed process or operating metric | Customer's reported record | Validation achieved |
| --- | ---: | --- |
| Figure 02 pilot duration | Approximately 10 months | Continued learning, improvement and process operation |
| Robot operating hours | Approximately 1,250 hours | Cumulative actual operating scale |
| Metal parts handled | More than 90,000 | Placement of parts for welding and related manufacturing processes |
| X3 vehicles whose production was supported | More than 30,000 | Adoption in an automotive production workflow |
| Cumulative steps | Approximately 1.2 million | Actual factory movement and manipulation experience |

Sources: [\[5\]](#user-content-ref-5). BMW Group's disclosure on humanoid robot trials in its US plant and Leipzig, Germany.

Dividing approximately 90,000 reported parts by about 1,250 operating hours yields roughly 72 metal parts handled per cumulative operating hour. The calculation describes the scale of pilot activity. Actual procurement assessment also calls for total scheduled hours, number of robots involved, first-pass acceptance and downtime. BMW also noted that site deployment involved additional safety barriers or controlled areas and improved 5G connectivity. Even where the robot can handle components, deployment in an existing factory requires consideration of line safety, communications and management systems. In 2026, BMW began a new AEON humanoid pilot at Leipzig. Future results may indicate how production qualification and safety management experience can be reused at another factory.

**Exhibit 06    GXO moves from validation to a multi-year service contract｜Customer disclosures; Unit: totes, sites**

| Date | Project progress | Business outcomes to monitor |
| --- | --- | --- |
| 2023 | GXO and Agility conduct a proof of concept | Suitability for logistics operations |
| 2024 | Multi-year robotics-as-a-service (RaaS) agreement signed | Supply of equipment or services, operational and support arrangements |
| 2026 customer disclosure | More than 100,000 totes moved cumulatively at Flowery Branch in the United States | Actual logistics operations; further evidence required on site operating hours, equipment count and billing |
| Expanded scope | Two additional US operating sites, with deployment expected to begin in early 2027 | Delivery, acceptance and start of service revenue at the new sites |

Sources: [\[6\]](#user-content-ref-6)[\[9\]](#user-content-ref-9). GXO announcements of its multi-year service contract and expanded partnership.

Under a robotics-as-a-service (RaaS) agreement, a robot supplier or service provider supplies equipment and related operational support for an agreed fee. Compared with buying and maintaining equipment outright, this can reduce the customer's initial outlay while requiring the supplier to maintain committed service capability over time. GXO's multi-year contract and cumulative movement of more than 100,000 totes illustrate progress from proof of concept to actual operations. The two additional sites are planned for 2027 and belong to the same customer, GXO; they have not yet been delivered. Once they operate and pass acceptance, comparing installation time, interventions and service costs can test replication within that customer. Evidence of replication across customers requires a contract, deployment and acceptance records from another independent customer.

**Exhibit 07    Mobile manipulation and site validation in Chinese factories｜Customer or manufacturer disclosures; Unit: seconds per unit, %, screws, months, hours**

| Application | Publicly disclosed operating or process information | Commercial implications |
| --- | --- | --- |
| Nengzai No. 1, developed by SAIC-GM with AgiBot | A wheeled humanoid handles battery cell picking and loading on a Buick Electra E7 volume-production line; SAIC reports approximately 2 seconds per cell and less than 15% of a traditional automated station's footprint | Potential cycle-time and space advantages at a specific workstation; verify continuous operation, paid contracts and replication orders |
| Longcheer and AgiBot joint application | Proof-of-concept acceptance in early 2026; integrated into the Nanchang tablet production line on March 16; by April 14, more than 200 cumulative operating hours, averaging more than 10 consecutive operating hours per day, with a disclosed downtime loss rate of 4% | Consumer electronics inspection integrated into production; monitor longer-term uptime, inspection pass rates and replication orders |
| Midea Group's in-house Meiluo series applications | Material loading in the Jingzhou and Wuxi washing machine factories and a high-end manufacturing park; Meiluo U in the park operated for more than 2 months, fastened more than 100,000 screws, and reduced workstation equipment footprint by more than 50% | Mobile manipulation and process integration can provide production benefits; compare this internal application and particular equipment configuration with alternatives |

Sources: [\[10\]](#user-content-ref-10)[\[11\]](#user-content-ref-11)[\[12\]](#user-content-ref-12). SAIC Motor announcement of March 27, 2026, Longcheer announcement of April 15, 2026, and Midea Group 2026 interim report, PDF pages 18–19.

SAIC's application was developed jointly by its automotive company and a robot enterprise in which the group has invested. The wheeled solution entered a designated volume-production line, while other bipedal configurations need separate qualification under comparable conditions. The approximately two-second cycle and comparatively small footprint indicate potential for mobile manipulation to reduce equipment space at some existing stations. Further disclosure is needed on hours sustaining that rate, actual delivered units and commercial agreements. Longcheer's disclosed site acceptance, production-line integration and operating record through April 14 provide evidence of progress from a proof of concept to factory operations. The application was jointly developed, and the 4% downtime loss rate relates to that disclosed operating period and the customer's definition. Further independent records of actual output and production requirements can help verify replication in other processes. Midea's internal factory applications also illustrate the value of selecting equipment appropriate to each process. Customer acceptance depends on whether a particular operation can be performed reliably, so humanoids, mobile manipulators and other industrial robots should be compared under the same site conditions.

## 04　Technical applicability and reliable operation

Humanoid locomotion and two-arm manipulation offer flexibility for tasks requiring movement between workstations. Factory applications also require precise placement, reliable camera and sensor information, stable actuation, and safe shutdown and recovery from faults. A rapid action in an individual demonstration can show capability, but day-to-day factory production requires prolonged operation and predictable results.

**Exhibit 08    Production measures for factory acceptance｜Author's standardized task record**

| Acceptance dimension | Measurable definition | Business impact |
| --- | --- | --- |
| Actual cycle time | Time required to complete a full operation for the same product, including picking, movement, placement and confirmation | Determines maximum tasks per hour |
| Productive uptime | Actual hours spent on effective task attempts divided by scheduled hours | Charging, maintenance and waiting use scheduled resources |
| First-pass acceptance rate | Quantity meeting quality and positioning requirements on first attempt divided by total attempts | Determines resources needed for rework and repeated inspection |
| Site safety and exceptions | Record the frequency and duration of stops, human interventions, faults and restarts | Affects worker safety and production downtime |
| Deployment reuse | Time and cost to deploy the same type of workpiece task at the next station or customer | Determines marginal delivery cost as deployment expands |

Source: Author’s analytical framework based on the cases in this report (Exhibit 08).

Several related measures connect technical capability with service capability. A robotic arm may execute actions rapidly, but repeated inaccurate placement or manual repositioning reduces actual qualifying output. When a humanoid switches between several stations, navigation, grasping and changeover time must also be monitored; for work in a fixed position, compare operating continuity and maintenance needs with dedicated equipment. Consistent output and safety standards help customers translate different vendors' trial results into comparable operating data.

At the component and software level, repeated loads on actuators, motors and reduction gears require assessment of service life and maintenance intervals. Sensors and end effectors affect grasp accuracy and replacement time. Computing, controls, data and software interfaces must support reliable perception, fault recovery and reuse across workstations. Battery systems, thermal management, charging and battery swapping affect productive operating hours, and electricity should be measured within a consistent facility boundary. Hazards involving movement and manipulation require site-specific risk assessment, work-zone protection and safe incident handling. Suppliers can record acceptance rates, causes of downtime, maintenance costs and actual deployment inputs to identify the components constraining overall service.

For example, UBTECH's interim report disclosed a 75% success rate in laboratory loading and unloading tests using its vision-language-action model. This illustrates model capabilities at the testing stage; actual factories still need to record qualifying output, fault recovery and human intervention across shifts, workpieces and environments. [\[13\]](#user-content-ref-13)

The 2025 edition of ISO 10218 addresses the safety of industrial robots and of industrial robot applications and integrated systems in its respective parts; Part 1 excludes motion-related hazards associated with mobile platforms. ISO 3691-4:2023 addresses driverless industrial trucks and their systems. New equipment configurations require assessment of system-level safety responsibilities in light of their movement, manipulation and particular factory environments. China's recommended national standard GB/T 48317.5-2026 on robot operations is scheduled to take effect on April 1, 2027. Customers should verify applicable standards, document actual risk assessments and retain acceptance results. [\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15)[\[16\]](#user-content-ref-16)[\[17\]](#user-content-ref-17)

## 05　From orders to revenue and operating cash flow

Customer deployment eventually affects suppliers' revenue, inventory and cash collection. Equipment sales and multi-year service contracts can have different revenue recognition schedules even when both involve industrial humanoids. A company expanding sales may also have to invest in manufacturing and on-site service before receiving payment.

**Exhibit 09    Revenue and cash expenditure at Agility Robotics｜Nine months ended September 30, consolidated; Unit: USD thousand**

| Item | 2025 | 2026 |
| --- | ---: | ---: |
| Robot sales | 1,560.0 | 0.0 |
| Deployment and professional services revenue | 166.5 | 358.2 |
| Repair and maintenance revenue | 9.0 | 1.2 |
| Other revenue | 4.0 | 1.4 |
| Total net sales | 1,739.5 | 360.9 |
| Cost of revenue | 3,942.2 | 5,783.0 |
| Gross loss (amount) | 2,202.7 | 5,422.2 |
| R&D expenditure | 62,471.8 | 244,746.1 |
| Net cash used in operating activities (amount) | 70,358.0 | 131,640.1 |

Sources: [\[18\]](#user-content-ref-18). Agility Robotics Form S-1/A, financial statements F-69, F-72 and F-77, and management's discussion and analysis. Original USD figures converted; totals may differ due to rounding.

Agility recognized no robot sales revenue in the first nine months of 2026, but its deployment and professional services revenue increased from USD 166,500 to USD 358,200 year on year. Meanwhile, net sales declined from approximately USD 1.7395 million to USD 360,900, while R&D spending and operating cash outflows increased. At the end of September 2026, the company disclosed USD 444,800 in remaining performance obligations, primarily related to deferred payments for milestones under certain contracts. Under its accounting policies, this measure excludes certain shorter-term contracts and specified variable consideration.

The same registration statement disclosed approximately USD 300 million in multi-year RaaS orders with one customer, covering 1,000 Digit 5 robots under a three-year agreement that includes warrants vesting in proportion to actual deployment. The arrangement is subject to conditions including milestones, functionality and specifications. The approximately USD 300 million commercial contract value, USD 444,800 of remaining performance obligations and USD 360,900 in recognized revenue describe three distinct measures: commercial commitments, unfulfilled obligations under a defined accounting disclosure and realized results for the period. At scale, the supplier must perform the contracted service to earn the associated revenue. On November 4, the company completed its merger with a special purpose acquisition company; on November 5, its shares began trading on Nasdaq. The financial figures in the exhibit relate to the pre-merger robotics operating business. The registration statement disclosed approximately USD 334.1 million in net cash from the merger and related financing, excluding USD 100 million previously received in July. [\[19\]](#user-content-ref-19) This financing supports further development and delivery; operating revenue still depends on actual fulfillment of equipment and service contracts. [\[18\]](#user-content-ref-18)

**Exhibit 10    Product revenue growth and cash requirements at domestic sample companies｜First half of 2025 and 2026, consolidated or product disclosures; Unit: RMB million**

| Metric | UBTECH 2025 H1 | UBTECH 2026 H1 | DOBOT 2025 H1 | DOBOT 2026 H1 |
| --- | ---: | ---: | ---: | ---: |
| Consolidated revenue | 621.46 | 1,269.13 | 153.09 | 316.32 |
| Relevant product and service revenue | 38.21 | 590.30 | 2.11 | 45.23 |
| Consolidated gross profit | 217.31 | 566.88 | 71.92 | 149.83 |
| Consolidated net loss (amount) | 439.99 | 338.83 | 40.87 | 107.94 |
| R&D expenses / costs | 218.3 | 303.1 | 40.89 | 101.60 |
| Net operating cash flow | −370.81 | −749.49 | −64.92 | −259.19 |

Sources: [\[13\]](#user-content-ref-13)[\[20\]](#user-content-ref-20). UBTECH interim report, PDF pages 7–9, 16, 24, 48–51, 124, 132 and 135; DOBOT interim report, pages 7, 19, 21, 48 and 57. UBTECH reports full-size embodied humanoid robot products and services; DOBOT reports embodied intelligence products, including humanoids and multilegged robots. Each company's own reporting definition is used.

UBTECH's full-size embodied humanoid robot product and service revenue rose from RMB 38.21 million to RMB 590.30 million, increasing from 6.1% to 46.5% of group revenue. The category includes education and products and services customized for other industries. The group also added landscaping equipment, automotive and hydraulic component businesses through an acquisition. Examining the new businesses and humanoid product revenue separately helps identify the drivers of group growth. The company reported sales of 921 relevant robots for the period, up 1,946.7%; this implies approximately 45 units in the prior comparable period. These sales cover various application scenarios. In H1 2026, one customer contributed approximately RMB 308.54 million, or 24.31% of consolidated group revenue. More detail is needed on the customer and specific products purchased. For industrial humanoid operations, the figures indicate growing sales volume; the next step is to distinguish the products actually adopted by industrial customers, separate subsequent orders and realized cash collections. [\[13\]](#user-content-ref-13)

In an overseas distribution channel example, German retailer ROSSMANN disclosed that it received its first Walker S2 on March 17, 2026, with plans for phased logistics pilots throughout the year. In July, UBTECH disclosed that its distribution partner Terra Robotics had purchased an initial batch of dozens of full-size embodied robots for deployment in industrial environments including ROSSMANN. The two figures concern a single end customer's first trial unit and a distributor's procurement for multiple customers, respectively. Subsequent acceptance by end customers, continued usage and additional purchases can establish how much actual end-customer demand emerges from channel orders. [\[21\]](#user-content-ref-21)[\[22\]](#user-content-ref-22)

DOBOT's embodied intelligence product revenue grew by approximately RMB 43.12 million, contributing about 26.42% of incremental group revenue in the same period. Revenue from its six-axis collaborative robots rose from RMB 93.65 million to RMB 196.87 million, contributing approximately 63.24% of incremental group revenue. Established collaborative robot operations and newer embodied intelligence products both drove group revenue growth. For suppliers with mature automation product lines, it is worth assessing whether existing distribution channels, software and after-sales service can support the new robot configurations and tracking the actual delivery costs associated with this revenue. [\[20\]](#user-content-ref-20)

**Exhibit 11    Unitree's shipments, sales and revenue growth｜Humanoid robot products; Unit: robots, RMB million, RMB thousand per robot**

| Item | 2024 | 2025 |
| --- | ---: | ---: |
| Production | 545 | 5,716 |
| Shipments | 537 | 5,511 |
| Sales volume | 412 | 5,215 |
| Humanoid product sales revenue (RMB million) | 107.2976 | 867.8319 |
| Average selling price (RMB thousand) | 260.4 | 166.4 |

Sources: [\[23\]](#user-content-ref-23). Unitree prospectus, PDF pages 146–147 and 208.

In 2025, Unitree shipped 5,511 humanoids and recorded sales of 5,215, a difference of 296 units. The company explained that certain shipped products had not yet completed receipt sign-off, customer acceptance or other required revenue recognition procedures. Different models also serve research, consumer and other applications, so this sales volume needs to be broken down by customer use case. The average selling price in 2025 declined approximately 36.10% from 2024, while humanoid revenue increased by approximately RMB 760.5343 million. The prospectus attributes RMB 1,250.8509 million of revenue increase to higher volume, offset by a RMB 490.3166 million reduction from changes in average selling price. Accordingly, higher volume drove revenue growth, while assessment of commercial quality also requires consideration of selling prices and actual manufacturing and delivery costs.

According to Unitree's listing announcement, group revenue in H1 2026 rose from RMB 775.7192 million to RMB 1,152.2456 million year on year. Operating cash flow remained positive but declined approximately 32.53%, from RMB 343.1936 million to RMB 231.5453 million. The company attributed the decline to increases in purchasing, operating expenses and employee-related payments outpacing growth in customer cash collections. Comparing revenue and cash flow highlights the company's ability to recover funds during expansion. Assessing the profitability of industrial humanoids specifically would require costs and collections matched to the relevant products and customer contracts. [\[24\]](#user-content-ref-24)

Unitree's latest unaudited third-quarter report further showed that consolidated revenue for the first nine months of 2026 reached approximately RMB 1.81729 billion, up 55.71% year on year. Operating cash flow remained positive at approximately RMB 193.71 million, down 54.69%. The divergence between revenue and cash generation reinforces the need to track collections and working capital as businesses expand. [\[25\]](#user-content-ref-25)

**Exhibit 12    Working capital accounts for part of UBTECH's profit-to-cash gap｜Consolidated cash flow reconciliation for H1 2026; Unit: RMB million**

![UBTECH's consolidated net loss to operating cash flow reconciliation](assets/ubtech-cash-bridge.en.svg)

Sources: [\[13\]](#user-content-ref-13). UBTECH 2026 interim report, PDF page 132. Other adjustments aggregated from original precise figures; cumulative values rounded from the original amounts.

Amounts in the exhibit are in RMB million. Starting with UBTECH's consolidated net loss of −338.8, increased inventory produces a −268.4 cash flow adjustment, bringing the cumulative figure to −607.3. Changes in operating receivables contribute a further −407.5, bringing it to −1,014.8; changes in operating payables add +2.8, to −1,012.0. Adding the remaining cash flow adjustments, which together amount to +262.5, gives net operating cash flow of −749.5. Beyond consolidated losses and revenue recognition, inventory preparation and changes in operating receivables require additional operating funds. When customers shift from small-batch tests to large-scale deployment, suppliers need to arrange funds in advance of capacity, inventory and service expansion, based on actual contractual payment and collection schedules.

The three domestic companies and Agility differ in business scope, revenue recognition arrangements and development stage. Sales volumes, shipments and acceptance, product classifications and cash flow provide distinct evidence about order growth, service revenue and production funding needs. For businesses offering multi-year rentals, cash receipts should also be assessed against actual in-service dates and contractual billing cycles for individual robots, separating long-term contract commitments from cash currently available for operations.

## 06　Same-task economics and supplier break-even

### Customer procurement and cost per accepted unit

Manufacturing labor costs differ by industry, location and occupation. China's National Bureau of Statistics reports that the 2025 average annual wage of manufacturing production and related workers at enterprises above designated size was RMB 79,182. In September 2026, the US Bureau of Labor Statistics (BLS) reported an employer compensation cost of USD 39.51 per hour worked for production occupations in private manufacturing, comprising USD 25.84 in wages and USD 13.67 in benefits. For transportation and material-moving occupations in manufacturing, the cost was USD 34.69 per hour, comprising USD 23.14 in wages and USD 11.55 in benefits. The Chinese measure is annual wages, whereas the US measure includes benefits per hour actually worked. Customers estimating automation economics should value displaced working hours using local shifts, wages and additional costs, taking the composition of the compared occupations' costs into account. [\[26\]](#user-content-ref-26)[\[27\]](#user-content-ref-27)

The following scenario involves moving a standard tote weighing no more than 5 kg between adjacent workstations on a level floor, placing it in position and confirming it by barcode scan. The three options face the same quality, positioning and safety requirements. Output is measured in totes that pass customer acceptance. Each complete task attempt includes return travel and picking and placement, and counts a single tote. The scenario and all its parameters are the author's assumptions, independent of actual operating data disclosed by BMW, GXO and other customers discussed earlier.

**Exhibit 13    Procurement and operating assumptions for three same-task solutions｜Author's scenario; Unit: RMB 10,000, years, workers, seconds, kW, RMB/kWh, %**

| Item | Manual workstation | Mobile manipulator | Humanoid robot |
| --- | ---: | ---: | ---: |
| Equipment plus one-time site integration | 3+2 | 26+15 | 28+8 |
| Equipment and integration cost allocation period | 5 | 5 | 5 |
| Full-time equivalents per shift for labor or shared supervision | 1.00 | 0.10 | 0.20 |
| Annual full cost per worker per shift | 9 | 9 | 9 |
| Annual maintenance | 0.3 | 2.0 | 3.0 |
| Annual safety management and software | 0.5 | 0.9 | 1.0 |
| Average facility electricity demand during scheduled hours | 0.15 | 0.70 | 0.90 |
| Electricity price | 0.8 | 0.8 | 0.8 |
| Cycle time per attempt | 45 | 42 | 55 |
| Productive time as a share of scheduled time | 80% | 82% | 70% |
| Acceptance rate per attempt | 99.5% | 99.5% | 98.0% |

Source: Author’s scenario for Exhibit 13. See the accompanying workbook for inputs and calculations.

Under these assumptions, initial equipment and integration investment for the humanoid is RMB 360,000, below RMB 410,000 for the mobile manipulator. However, each humanoid task cycle is longer and productive uptime is lower. Both automation options still need some human supervision and exception handling time, so their cost calculations retain equivalent labor expenses. Each solution follows the same shift schedule and acceptance definition: 250 operating days per year and 8 hours per shift. Average facility electricity consumption includes charging and standby. Productive operating time includes time spent on both accepted and unsuccessful task attempts; the acceptance rate is applied separately.

**Exhibit 14    Compare service costs only after capacity meets demand｜Author's scenario; Unit: hours, accepted totes per year**

| Annual schedule and demand | Manual workstation | Mobile manipulator | Humanoid robot |
| --- | ---: | ---: | ---: |
| One shift: 2,000 hours; demand of 80,000 totes | 127,360 | 139,868 | 89,803 |
| Two shifts: 4,000 hours; demand of 160,000 totes | 254,720 | 279,737 | 179,607 |

Source: Author’s scenario for Exhibit 14. See the accompanying workbook for inputs and calculations.

Potential annual accepted tote volume equals scheduled hours × 3,600 × productive time share ÷ cycle time in seconds × acceptance rate, rounded down. For example, the two-shift humanoid scenario yields approximately 179,607 totes: 4,000 × 3,600 × 70% ÷ 55 × 98%. All three options satisfy the assumed demand of 80,000 totes on one shift and 160,000 on two shifts. Costs below therefore use the same actual demand volume as their denominator. Higher potential capacity in the exhibit establishes whether demand can be served; unused capacity does not count towards actual output for the unit cost calculation.

**Exhibit 15    Operating scale affects the unit cost of alternative solutions｜Author's scenario; Unit: RMB per accepted tote**

![Unit cost per accepted tote for three options under one- and two-shift operation](assets/workload-cost.en.svg)

Source: Author’s scenario for Exhibit 15. See the accompanying workbook for inputs and calculations.

Equipment and one-time integration investment are spread evenly over five years. In one-shift operation, annual humanoid costs total RMB 131,440: allocated equipment and integration cost of RMB 72,000; supervision of RMB 18,000; maintenance of RMB 30,000; safety management and software of RMB 10,000; and electricity of RMB 1,440. At actual demand of 80,000 totes, unit cost is approximately RMB 1.643, above RMB 1.353 for a manual workstation and RMB 1.514 for a mobile manipulator.

In two-shift operation, higher demand spreads fixed costs across additional output. Annual costs for the three options are RMB 198,480, RMB 131,240 and RMB 150,880, respectively, or approximately RMB 1.241, RMB 0.820 and RMB 0.943 per accepted tote. In this stable material transfer scenario, the humanoid costs less than manual work, while the mobile manipulator has the lowest unit cost. If humanoid deployment could reduce separate integration and line modification expenses at other workstations, that benefit would need to be measured alongside actual multi-station delivery capability.

Where both devices meet the same annual demand of 160,000 accepted totes under the same acceptance standard, the humanoid costs RMB 150,880 − 131,240 = RMB 19,640 more per year, or approximately RMB 0.123 per accepted tote. To justify choosing it, any additional annual net savings from line changes, repeated integration or downtime elsewhere must at least offset RMB 19,640. Do not count unmeasured flexibility as savings. Supplementary worksheet I2 reproduces this difference.

**Exhibit 16    Conditions for viable humanoid economics and sensitivity analysis｜Author's scenario; Unit: RMB, RMB per accepted tote, totes, %, years**

| Scenario or comparison | Result | Purchasing implication |
| --- | --- | --- |
| One-shift demand declines to 40,000 totes, with the original schedule and costs unchanged | Unit cost rises to approximately RMB 3.286 | Lower volume spreads fixed costs across fewer units |
| Two-shift demand of 160,000 totes; 55-second cycle and 98% acceptance | Productive uptime must reach at least 62.36% | Falling below the threshold requires process improvement or extra capacity |
| Two-shift productive uptime falls to 55% | Only 141,120 totes can be completed, a shortfall of 18,880 | Even when unit costs look low, meeting demand comes first |
| Two-shift annual maintenance rises from RMB 30,000 to RMB 45,000 | Unit cost increases to approximately RMB 1.037 | Equipment maintenance and service arrangements affect ongoing operating costs |
| Two-shift humanoid hardware prices at parity with manual work and mobile manipulator respectively | Maximum approximately RMB 518,000 and RMB 181,800 | Acceptable hardware price ceilings differ across competing options |
| One-shift parity with manual work | Maximum hardware price approximately RMB 164,000 | Low-demand scenarios require lower hardware and operating costs |
| New two-shift humanoid workstation compared with a new manual workstation | Incremental initial investment of RMB 310,000; annual operating expense savings of RMB 109,600; simple payback approximately 2.83 years | Payback depends on stable demand and actual operating performance |

Source: Author’s scenario for Exhibit 16. See the accompanying workbook for inputs and calculations.

With two-shift output targets, a decrease in productive uptime from 70% to 55% produces a shortfall of about 18,900 totes. If maintenance increases or peak-time queues develop, buyers must first restore reliable service capacity before comparing unit costs. Simple payback on incremental upfront investment likewise depends on stable annual output and expense savings. For existing workstations, the value of installed equipment and adaptation costs require separate assessment for each project.

### Supplier economics at scale and cash requirements

Robot materials and assembly account for only part of delivery costs. In its registration statement, Agility disclosed that engineering optimization, supplier collaboration, manufacturing experience and scale had reduced its Digit v4 bill of materials (BOM) to approximately USD 125,000 per robot. This represents component material costs; complete manufacturing also requires labor, testing and overhead, while customer delivery incurs installation and service expenses. [\[18\]](#user-content-ref-18) Suppliers setting equipment prices should consider these direct costs alongside fixed R&D and service capability expenses.

To illustrate volume delivery economics, assume an equipment vendor sells a robot for RMB 280,000 upon acceptance, pays RMB 200,000 in manufacturing cash expenditure for each installed unit and RMB 20,000 for deployment service per accepted unit, and incurs RMB 12 million in annual fixed cash expenditure. The vendor's deployment cost represents its own expense in fulfilling an equipment sales contract; the one-time integration expense in the customer TCO scenario concerns additional site facilities and integration paid on the customer side. The two calculations address different parties.

**Exhibit 17    Accepted deliveries determine annual project contribution｜Author's supplier sales scenario; Unit: RMB 10,000, robots, %**

| Metric | Assumption or calculation |
| --- | ---: |
| Selling price per accepted unit | 28 |
| Manufacturing cash expenditure per installed unit / deployment service per accepted unit | 20 / 2 |
| Sales contribution per accepted unit (using accepted unit cost) | 6 |
| Annual fixed cash expenses | 1,200 |
| Accepted units required for annual contribution to cover fixed expenses | 200 |
| Installations required at an 80% same-period acceptance rate | 250 |
| Baseline monthly installations / accepted units | 25 / 20 |
| Baseline annual installations / accepted units | 300 / 240 |
| Recognized annual sales revenue | 6,720 |
| Annual sales contribution from accepted units | 1,440 |
| Annual operating contribution after fixed expenses | 240 |

Source: Author’s scenario for Exhibit 17. See the accompanying workbook for inputs and calculations.

Sales contribution is 28 − 20 − 2 = 6, or RMB 60,000 per accepted robot. With an 80% acceptance rate and manufacturing costs of unaccepted units excluded from the accepted units' contribution, 200 accepted robots cover fixed cash expenses, requiring 250 installations. The baseline scenario assumes 240 accepted units annually, producing RMB 2.4 million in annual operating contribution after fixed expenses. Unaccepted inventory nevertheless ties up cash, and some accepted sales may still be uncollected.

**Exhibit 18    Positive contribution on acceptance can still require working capital｜Author's supplier sales scenario; Unit: RMB 10,000**

| Cash flow period | Period net cash movement | Cumulative net cash movement (zero opening balance, excluding financing) |
| --- | ---: | ---: |
| Start-up month (next month's manufacturing prepayment) | −150 | −150 |
| Month 1 | −640 | −790 |
| Months 2–11, per month | −80 | −1,590 at end of month 11 |
| Month 12 | +70 | −1,520 |

Source: Author’s scenario for Exhibit 18. See the accompanying workbook for inputs and calculations.

The model assumes that 30% of manufacturing costs are prepaid in the prior month and the remaining 70% are paid in the installation month. Deployment costs are paid in the month of acceptance, and customers pay in full the month after acceptance, without prepayments. No manufacturing prepayment for the following year is required in month 12. In the first month, the supplier pays RMB 3.5 million in manufacturing balances, RMB 1.5 million in manufacturing prepayments for the next month, RMB 400,000 in deployment costs and RMB 1 million in fixed spending, totaling RMB 6.4 million, while customer receipts have yet to begin. From month 2 through month 11, the supplier receives RMB 5.6 million per month, but still records a net cash outflow of RMB 800,000 per month. The cumulative funding deficit reaches RMB 15.9 million at the end of month 11.

At year-end, manufacturing funds tied up in 60 unaccepted robots reach RMB 12 million, and receivables for 20 robots accepted in the final month but not yet paid for amount to RMB 5.6 million. After deducting these amounts from RMB 2.4 million in annual operating contribution, cumulative net cash movement is −RMB 15.2 million, reconciling with the monthly scenario. Thus even after reaching annual contribution break-even, suppliers need working capital based on inventory, actual acceptance and payment collection schedules. The baseline scenario excludes financing, taxes, capital expenditure and the order of intramonth receipts and payments. Actual funding arrangements must be calculated separately based on contracts and necessary cash buffers.

**Exhibit 19    Later payments increase funding needs for the same delivery project｜Author's supplier sales scenario; Unit: RMB 10,000**

![Month-end cash flow positions when payment arrives one, two or three months after acceptance](assets/supplier-cash-scenarios.en.svg)

Source: Author’s scenario for Exhibit 19. See the accompanying workbook for inputs and calculations.

Maintain the baseline of 25 installations and 20 acceptances per month, with other costs unchanged. If customers pay in the second or third month after acceptance rather than the following month, year-end receivables rise from RMB 5.6 million to RMB 11.2 million and RMB 16.8 million, respectively. The maximum month-end funding deficits for the three cases are RMB 15.9 million, RMB 21.5 million and RMB 27.1 million, all at the end of month 11. Corresponding cumulative year-end cash movements are −RMB 15.2 million, −RMB 20.8 million and −RMB 26.4 million, while annual operating contribution from accepted units remains RMB 2.4 million. If all monthly outlays are additionally assumed to occur before receipts from customers, potential intramonth funding requirements reach RMB 21.5 million, RMB 27.1 million and RMB 32.7 million respectively. Before scaling deliveries, suppliers should assess peak funding requirements using actual collection terms and payment sequencing, alongside annual contribution, when planning production capacity.

## 07　Staged strategies for companies and investors

Industrial humanoid companies seeking to turn pilots into sales at scale must address both customer technical acceptance and their own delivery financing. Once a use case is operating reliably, fewer development resources may be needed for repeated demonstrations, allowing investment to shift toward sustained on-site operation, product reliability and service processes. For use cases still in testing, investment should proceed in stages based on their potential to improve real customer operations.

**Exhibit 20    Priorities for customers and suppliers at successive stages｜Author's commercial and investment diligence framework**

| Stage | Customer or industry actions | Evidence for suppliers and investors |
| --- | --- | --- |
| Use-case selection and small-batch testing | Compare existing manual, dedicated automation and mobile manipulation options; define safety responsibilities, acceptance criteria and termination conditions | Test records with real workpieces and operating conditions, customer trial fees and existing alternatives |
| Paid operations at existing stations | Summarize cross-shift operation, faults, downtime and actual after-sales records; establish demand for additional equipment at the same site | Accepted and paid services, monthly qualifying output, after-sales service labor hours |
| Volume delivery and new sites | Expand purchases in batches based on installation, acceptance and payment milestones; prioritize reuse of validated workpieces and workflows | New contracts with the same customer, cross-site delivery costs and equipment counts, supplier monthly funding gaps |
| Standardized products and ongoing services | Validate interfaces, troubleshooting and spare parts supply across customers; develop repeatable service procedures | Independent customer repeat orders, deployment hours for a common software version, contribution per robot, continued operating cash collection |

Source: Author’s analytical framework based on the cases in this report (Exhibit 20).

Industrial customers should prioritize workstations with well-defined recurring tasks, measurable modification benefits and safe test arrangements. Processes requiring multiple machines to cooperate can use open communication and data interfaces, incorporating each device's safety responsibilities and human exception handling into the site design. For solutions satisfying the same production requirements, customers can compare five-year total costs and replacement arrangements using expected annual qualifying output before deciding between outright purchase and paid ongoing service.

For robot manufacturers, customer qualification can help establish the specifications and expectations driving component and controls R&D. Once repeat orders are secured, manufacturers should further improve manufacturing consistency, ease of maintenance and delivery lead times. When similar adaptation needs emerge across different customers, a common hardware and software platform can help reduce additional development cost per robot. Arranging funding around actual prepayments, acceptance and collection milestones, while maintaining cash for unaccepted inventory and intramonth payments, helps align production scale with financial capacity.

For growth-stage investors, trial records and signed customer contracts can offer early validation; companies already engaged in manufacturing and delivery require further analysis of whether revenue sources support actual production, fixed R&D and after-sales teams. Investment can be staged against completed acceptance, initial payments received, repeat purchasing and product cost reductions. Contracts subject to milestones should be evaluated as the underlying conditions are met. For service-based models, investors should also examine actual expenses and monthly revenue attributable to each robot placed into service.

## 08　Conclusions and outlook

### Overall assessment

The purchasing decision turns on accepted output per shift and its cost relative to a robot arm or a staffed station. For a supplier, a shipment is only one milestone: recognized revenue, customer acceptance and cash collection need to be tracked separately.

**First, established industrial automation offers numerous specific tasks, but the appropriate robot configuration varies by workload.** More than 600,000 industrial robots were newly installed worldwide in 2025, with electronics, automotive and metal and machinery among the leading application industries. In the same year, the IFR reported sales of approximately 6,900 full-size humanoids designed for commercial and professional applications, with some still purchased for testing and other uses. Traditional automation already provides mature solutions for fixed high-volume processes. For work involving frequent workstation changes and site modifications, the flexibility of humanoids warrants further examination for tangible cost benefits. Purchasing potential should be derived progressively from actual factory workload, tasks suitable for automation and acceptance outcomes. [\[1\]](#user-content-ref-1)[\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4)[\[2\]](#user-content-ref-2)

**Second, customer examples offer distinct evidence of pilot operation, paid service arrangements and production-line integration; the next test for business models is delivery at scale.** BMW's trial handled more than 90,000 metal parts, GXO moved more than 100,000 totes under its multi-year service arrangement, and Longcheer's joint application entered a tablet production line with disclosed operating hours. These records allow buyers to compare solutions for specific tasks, but verifiable procurement economics also require production cycle times, acceptance criteria, equipment counts and service costs. The gap between Agility's multi-year order for 1,000 robots and its recognized revenue in the first nine months further illustrates the importance of fulfilling contract obligations before realizing revenue. [\[5\]](#user-content-ref-5)[\[9\]](#user-content-ref-9)[\[11\]](#user-content-ref-11)[\[18\]](#user-content-ref-18)

**Third, the pace of expansion depends on alignment between realized supplier revenue, delivery costs and funding arrangements.** UBTECH's relevant full-size humanoid product and service revenue reached approximately RMB 590.30 million in H1 2026, while consolidated operating cash outflow amounted to approximately RMB 749.49 million. Unitree's humanoid shipments and sales volume differed by 296 units in 2025, and increased sales volume accompanied declining unit prices. These facts highlight the role of working capital, acceptance timing and selling prices as orders expand. In the author's customer cost scenario, humanoid cost per accepted tote falls from approximately RMB 1.643 under one-shift operation to RMB 0.943 under two shifts. The latter is below manual costs but above approximately RMB 0.820 for a mobile manipulator. Improvements in sustained operating efficiency and delivery capability can broaden actual substitution benefits for customers, while suppliers need funds aligned with inventory and acceptance schedules. [\[13\]](#user-content-ref-13)[\[23\]](#user-content-ref-23)

In the author's supplier model, annual acceptance of 240 robots yields RMB 2.4 million in operating contribution after fixed expenses, yet produces a maximum month-end funding deficit of RMB 15.9 million. Long-term commercialization links qualifying output, actual customer savings and supplier cash recovery. Increasing robot production alone can create additional unrecovered manufacturing expenditure if inspection, acceptance and collection cycles do not improve accordingly.

### Future outlook

**Near term (approximately the next year): progressing pilots and expanding proven processes.** Some robots have entered automotive, consumer electronics and logistics sites. Subsequent progress can be assessed by whether additional sites begin deployment as planned and customers obtain consistently accepted output. Projects with records of paid operations can prioritize cross-shift validation, spare parts and service support. Projects still in field testing should address task failures and the frequency of human intervention before increasing unit counts. Customers lacking sufficiently detailed operating and procurement-cost records should extend qualification windows to avoid acquiring equipment that does not deliver productive capacity.

**Medium term (approximately one to three years): product reuse and service operations.** If vendors can reuse process software, actuators and deployment workflows across comparable plants, integration cost per additional customer could decline. Improving actual uptime and reducing maintenance expense can also improve unit output economics. For projects shifting from equipment sales to RaaS, monitor service revenue from robots actually placed into operation, operational obligations over the contract period and capital tied up in equipment. Where dedicated automation retains a substantial efficiency advantage for individual operations, humanoid suppliers may continue building orders in use cases that require mobile manipulation and product changeovers.

**Long term (beyond three years): cross-process capability and a complete industry ecosystem.** Replication across customers and factories is more likely when embodied AI performs safely and reliably in varied production environments and the associated adaptation knowledge is standardized. Capacity for parts manufacturing, controls software, on-site integration and maintenance services would then need to expand in step. If consistency of critical component manufacturing, autonomous robot operation and exception recovery improve slowly, industry expansion could remain constrained by maintenance and actual output. These time windows are intended for monitoring progress and revising assessments; commercial scale should be measured using customer acceptance, unit service costs and sustained procurement data.

### Decisions and monitoring indicators

**Exhibit 21    Evidence that could change the assessment of industry progress｜Author's monitoring framework**

| Question | Key indicators to update | Decision trigger |
| --- | --- | --- |
| Can customer pilots become sustained usage? | Paid acceptance and effective operation across successive shifts at the same station, repeat purchases and new-site delivery | Expand testing or procurement when business is sustained; resolve process issues before expansion if acceptance targets are unmet |
| Does the humanoid solution deliver actual benefits? | Qualifying output, maintenance expense, human recovery time, changeover cost and safety requirements for the same task | Advance after meeting same-task cost targets; reconsider the solution if other equipment is more efficient |
| Can manufacturing and delivery be sustained? | Production, shipments, acceptance and inventory by product, alongside cash collection and monthly payments | Adjust inventory preparation and funding to acceptance schedules; invest in batches after confirming orders |
| Can additional investment be reused? | Development and installation time for the second independent customer, unit delivery costs and continuous operation records | Expand shared platforms and after-sales capabilities when reliable reuse is demonstrated |

Source: Author’s analytical framework based on the cases in this report (Exhibit 21).

Industrial humanoid commercialization should start with processes that have real demand, improve the quality of continuous operation, and enhance commercial efficiency through software reuse, dependable supply and timely cash collection. As more factories establish verifiable economic benefits on the same tasks, investment in additional capacity can be supported by clearer evidence of customer purchasing and cash recovery.

### Research scope and methodology

This report draws on civilian industrial automation statistics, customer disclosures, company periodic reports and regulatory filings available as of December 2026. Industrial robot installations and operational stock, humanoid and professional service robot sales, and company shipment and sales figures follow their original reporting definitions. Some company disclosures cover research, service or other non-industrial applications. Public examples use customer-disclosed projects and reporting periods; company consolidated financials and product category revenue differ from standalone industrial humanoid operating results.

Customer cost and supplier delivery scenarios use the author's assumptions and do not constitute company quotations, forecasts or guarantees of investment returns. Equipment and integration costs are allocated over five years. The models exclude financing, taxes, residual value and separate incremental loss and rework expenses. The baseline summarizes cash flows monthly, with separate stress testing of outlays preceding receipts; actual transaction-by-transaction timing is not modeled. Actual procurement needs measurement at the same station and against consistent safety and acceptance standards. Funding capability must be assessed against contracts and intramonth payment arrangements.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [IFR: Five Million Robots Now Operate in Factories Globally](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally)  2026-09-24

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [IFR: World Robotics 2026, Industrial Robots, Executive Summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf#page=4)  2026-09-24

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [IFR: Global Sales of Professional Service Robots Surge 24%](https://ifr.org/ifr-press-releases/news/global-sales-of-professional-service-robots-surge-24-percent)  2026-09-30

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [IFR: World Robotics 2026, Service Robots, Executive Summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Service_Robots.pdf#page=6)  2026-09-24

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [BMW Group: Leipzig humanoid robot trial and US factory operating records](https://www.bmwgroup.com/en/news/general/2026/humanoid-robot-in-leipzig.html)  2026-09-21

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [GXO: Multi-year robotics-as-a-service agreement with Agility Robotics](https://gxo.com/news_article/gxo-signs-industry-first-multi-year-agreement-with-agility-robotics/)  2024-06-27

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [DHL Group: Memorandum of understanding with Boston Dynamics for further automation](https://group.dhl.com/en/media-relations/press-releases/2025/dhl-group-signs-mou-with-boston-dynamics-and-accelerates-cross-business-automation-strategy.html)  2025-05-13

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [DHL: First commercial deployment of the Stretch robot](https://www.dhl.com/us-en/home/press/press-archive/2023/dhl-supply-chain-achieves-first-commercial-deployment-of-boston-dynamics-stretch-robot.html)  2023-01-31

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [GXO: Expanded humanoid deployment partnership with Agility Robotics](https://gxo.com/news_article/gxo-and-agility-robotics-expand-partnership-to-accelerate-deployment-of-humanoids-in-u-s-operations/)  2026-10-26

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [SAIC Motor: Nengzai No. 1 on the Buick Electra E7 battery production line](https://www.saicmotor.com/chinese/xwzx/xwk/2026/64051.shtml)  2026-03-27

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Longcheer: Humanoid robots in tablet inspection line validation](https://us.longcheer.com/en/col76/260.html)  2026-04-15

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Midea Group: 2026 interim report](https://disc.static.szse.cn/disc/disk03/finalpage/2026-08-29/df25443f-d67a-4cc5-8bd6-6c3e681a9575.PDF#page=18)  2026-08-29

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [UBTECH Robotics: 2026 interim report](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0924/2026092401451.pdf)  2026-09-24

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [ISO: ISO 10218-1:2025, Safety requirements for industrial robots, Part 1](https://www.iso.org/standard/73933.html)  2025-02

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [ISO: ISO 10218-2:2025, Safety requirements for industrial robot applications, Part 2](https://www.iso.org/standard/73934.html)  2025-02

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [ISO: ISO 3691-4:2023, Driverless industrial trucks and their systems](https://www.iso.org/standard/83545.html)  2023-06

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [Standardization Administration of China: GB/T 48317.5-2026, Technical requirements for humanoid robots, Part 5: Operation](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=59B65B90DE80877734A66BDF7E02A810)  2026-09-28

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [Agility Robotics (SEC filing): Form S-1/A registration statement](https://www.sec.gov/Archives/edgar/data/2074973/000121390026120842/ea0312344-s1a1_agility.htm)  2026-11-16

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [Agility Robotics (SEC filing): Form 8-K/A, Exhibit 99.4, Legacy Agility management discussion and analysis](https://www.sec.gov/Archives/edgar/data/2074973/000121390026119809/ea031195901ex99-4.htm)  2026-11-13

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [DOBOT: 2026 interim report](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0930/2026093000460.pdf)  2026-09-30

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [ROSSMANN: First humanoid robot in a logistics pilot](https://unternehmen.rossmann.de/presse/pressemeldung/rossmann-testet-ersten-humanoiden-roboter.html)  2026-03-26

<a name="ref-22"></a><a name="user-content-ref-22"></a>

[22] [UBTECH Robotics: Expanding European retail logistics with partners](https://www.ubtrobot.com/en/about/news/826574022332485)  2026-07-13

<a name="ref-23"></a><a name="user-content-ref-23"></a>

[23] [Unitree Robotics: IPO prospectus](https://static.cninfo.com.cn/finalpage/2026-08-14/1225472621.PDF#page=146)  2026-08-14

<a name="ref-24"></a><a name="user-content-ref-24"></a>

[24] [Unitree Robotics: IPO listing announcement](https://static.cninfo.com.cn/finalpage/2026-08-18/1225478658.PDF#page=36)  2026-08-18

<a name="ref-25"></a><a name="user-content-ref-25"></a>

[25] [Unitree Robotics: Third quarter 2026 report](https://static.cninfo.com.cn/finalpage/2026-10-29/1225637442.PDF#page=9)  2026-10-29

<a name="ref-26"></a><a name="user-content-ref-26"></a>

[26] [National Bureau of Statistics: Average annual wages of urban employees in 2025](https://www.stats.gov.cn/sj/zxfbhjd/202605/t20260515_1963707.html)  2026-05-15

<a name="ref-27"></a><a name="user-content-ref-27"></a>

[27] [US Bureau of Labor Statistics: Employer Costs for Employee Compensation, September 2026](https://www.bls.gov/news.release/archives/ecec_12162026.htm)  2026-12-16

## Related Regulatory and Exchange Disclosures

- [Agility Robotics registration statement (Form S-1/A)](https://www.sec.gov/Archives/edgar/data/2074973/000121390026120842/ea0312344-s1a1_agility.htm): Printed pages 67–69, F-69 and F-72–77: manufacturing, operations and revenue recognition.
- [UBTECH 2026 interim report, HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0924/2026092401451.pdf#page=132): PDF page 132: supplementary cash flow statement figures.
- [DOBOT 2026 interim report, HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0930/2026093000460.pdf#page=21): PDF page 21: revenue by product category.
- [Unitree prospectus](https://static.cninfo.com.cn/finalpage/2026-08-14/1225472621.PDF#page=146): PDF pages 146–147 and 207–208: shipments, sales volume, revenue and volume-price changes.




## Image credit

[AI and Humanoid Robotics Projects in EU: CRIS iCub Production Lab (P-058324, image P058324-119830)](https://commons.wikimedia.org/wiki/File:P058324-119830.jpg)[ · © European Union, 2026 / Piero Cruciatti](https://audiovisual.ec.europa.eu/en/photo/P-058324~2F00-19)[ · CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped and resized. Photographed June 2022 in the iCub research lab, not a customer deployment.
