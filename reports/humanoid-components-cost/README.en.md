# Embodied AI: Core Component Supply Chains and Manufacturing Costs

Weltin Shao　｜　Data as of December 2026

Keywords: Embodied AI, Precision reducers, Joint actuators, Screw drives, Force sensing, Manufacturing costs

[中文](README.md) · [Download PDF](../../output/humanoid-components-cost-report-en.pdf) · [Main model workbook](../../output/humanoid_components_cost_evidence.xlsx) · [Supplemental calculations (C1; C2 sheets)](../../output/Weltin-Embodied-R2-supplementary-calculations.xlsx)

## 01　The market foundation for core components

The continued development of industrial automation has established a supply system centered on motion control, precision transmission, sensing and system integration. Advances in embodied AI are creating new product requirements across these components. Robots must move, grasp objects and adapt to different tasks in changing environments while meeting load, energy consumption and safety requirements. For industrial and commercial robots, the critical question is moving beyond whether a particular action can be demonstrated toward whether robots can perform reliably throughout the required service life and whether hardware can be sourced economically.

**Exhibit 01    Industrial and humanoid robot demand are at different stages of development｜Global statistics for 2025; Unit: robots**

| Statistical category | 2025 quantity | Implications for component suppliers |
| --- | ---: | --- |
| New industrial robot installations worldwide | 603,307 | Established market for industrial motors, reducers, controls and other components |
| Of which, new industrial robot installations in China | 354,226 | Substantial installed-market base supporting local manufacturing, delivery and maintenance |
| Global operational stock of industrial robots | 5,079,078 | Existing equipment creates demand for spare parts, maintenance and replacement |
| Reported global sales of full-size professional or commercial humanoids (over 140 cm tall) | Approximately 6,900 | Actual sales in the emerging market still include testing, research and pilot applications |

Sources: [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)[\[22\]](#user-content-ref-22). IFR, World Robotics 2026 industrial robot executive summary, PDF page 4; service robot executive summary, PDF page 6; and September 30 news release (full-size height definition).

In 2025, China accounted for approximately 58.7% of global new industrial robot installations (354,226 ÷ 603,307), giving domestic suppliers opportunities to build manufacturing and service experience through existing automation projects. Humanoid robots introduce different combinations and uses of components. Given differences in robot design, joint count and reducer specifications, installation figures should be broken down by actual model and task before estimating component demand. Demand for replacement parts in the installed base also depends on component life, maintenance practices and the original manufacturer's service arrangements.

A fixed robotic arm, for example, repeatedly performs operations at the same workstation, and the joint's load and range of motion are generally defined by the production process. Mobile robots encounter more varied surfaces, obstacles and postures; their joints and sensors must also address dynamic loads, repeated motion and unintended contact. These differences can increase demand for certain components and change the specifications and quantities required for established automation products. Supply chain demand should therefore be assessed through specific robot applications, joint designs, supplier deliveries and whole-robot acceptance.

**Exhibit 02    From factory tasks to core components｜Supply chain framework**

| Supply chain layer | Principal components | Sources of value and purchasing considerations |
| --- | --- | --- |
| Motion and power | Motors, drives, encoders and power supply | Produce continuous motion under specified loads; manage temperature rise, control stability and energy efficiency |
| Transmission and support | Precision reducers, ball or roller screws, bearings | Convert power into suitable rotary or linear motion; ensure precision, durability and consistency |
| Sensing | Vision, force/torque and tactile sensors | Capture environmental, end-effector contact and internal state information for control and quality inspection |
| Joint and functional modules | Joint actuators, integrated modules and dexterous hands | Combine components into products that can be assembled, calibrated and maintained |
| Whole robot and delivery | Body, energy, control systems and site integration | Complete customer process acceptance, volume delivery and sustained operation |

Sources: [\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9). Based on manufacturers' product literature and the main product systems described in Unitree's prospectus; purchasing considerations are the author's analysis.

Within a precision joint, the motor, reducer, drive and feedback measurement must work together. Replacing even one component may require a robot manufacturer to retune controls or requalify operating life. As a joint module becomes reusable across more robot models, suppliers are better positioned to standardize machining, testing and maintenance processes. Starting from component functions and operating conditions, this report examines publicly disclosed purchasing and sales costs, production progress and customer validation before comparing the economics of making or buying components.

## 02　Component selection and operating conditions

A reducer transmits and increases motor torque at an appropriate speed. Torque is the rotational effect of a force; where equipment needs to move heavier loads reliably, the transmission support system and thermal loads also matter. Together, the motor, reducer and bearings determine the tasks a joint can handle. Differences in transmission efficiency, backlash and stiffness affect energy use, positioning accuracy and responses to disturbances such as impacts.

**Exhibit 03    Selection criteria for three common precision transmission solutions｜Product design comparison**

| Transmission type | Characteristics described in public product literature | Suitable duties and specifications to verify |
| --- | --- | --- |
| Harmonic (strain-wave) reducer | Uses deformation of a flexible gear for engagement; some designs are compact and have very low backlash | Space-constrained joints with high positioning precision requirements; verify rated torque, torsional stiffness, shock load and service life |
| Cycloidal precision reducer | Nabtesco's RV product literature, for example, emphasizes stiffness, accuracy and overload resistance | Higher loads and repetitive duties; compare assembly mass, output support, efficiency, maintenance and installation space |
| Precision planetary reducer | Planetary gear geometry allows compact coaxial transmission; ranges offer different backlash, torque and speed specifications | Joints and industrial operations that emphasize dynamic response, speed or cost; distinguish precision and general-purpose types |

Sources: [\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5). Official technical literature from Harmonic Drive, Nabtesco and Neugart. Validate selection criteria by actual model.

For the same output torque, installation space and positioning requirements, a low-backlash design may reduce positional deviations during direction changes; impact resistance affects component life under actual operating conditions. These characteristics help narrow down candidate models, while buyers must qualify solutions against the same loads, speed, duration and expected maintenance conditions. Joints within the same robot may also perform very different tasks. OEMs should first create a model-specific joint requirements list, then calculate the quantities of each reducer type needed per robot.

**Exhibit 04    Qualification priorities for linear transmission, motors and sensing components｜Components and duties**

| Component | Function in the machine | Impact on cost and reliability |
| --- | --- | --- |
| Ball screws or planetary roller screws | Convert rotary motion into linear motion; certain roller screw products target heavy loads, frequent operation and high stiffness | Verify load, stroke, speed, durability and lubrication; compare procurement and replacement cost for the same duty |
| Frameless motors and drives | Motor stator and rotor are integrated into the joint structure; the drive regulates motor output | Compare continuous and peak torque, temperature rise, efficiency, assembly and testing costs, and interface reuse |
| Bearings and support structures | Support rotary or linear loads while reducing friction | Confirm load capacity, smooth operation and life meet equipment plans; maintain consistent installation across batches |
| Six-axis force/torque sensors | Measure forces along three axes and torques around three axes | Verify range, measurement error, calibration, thermal drift and repeatability in the intended installation and operating environment |
| Vision and other feedback devices | Supply information on target positions, surroundings and joint motion | Compare required workstation accuracy, data stability and control integration cost |

Sources: [\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9). SKF screw drive materials, Kollmorgen frameless motor materials, ATI multi-axis sensor materials and Unitree's prospectus. Control and procurement indicators compiled by the author.

Planetary roller screws transfer loads through contact between rollers and the associated threaded surfaces. Suppliers must meet precision processing, assembly and inspection requirements. When comparing linear transmission types, buyers should specify expected life under the relevant load, stroke and operating frequency. Six-axis force/torque sensing yields force and torque information across six measurement dimensions; installation error and calibration can also affect actual control performance. Purchasing torque or force-sensing components should account for the component itself, calibration, robot integration, operation and maintenance, while validating measurements against the task requirements.

These components often undergo several design iterations. Upstream suppliers that establish standardized product models, integration support and dependable delivery can lower new customer qualification costs. Robot manufacturers, in turn, can use clear interfaces and quality requirements to establish comparable arrangements for qualified components from multiple sources, reducing the impact of changes in any single supplier's delivery schedule.

## 03　Robot procurement and cost composition

The value of core components depends on actual manufacturing and purchasing economics. Procurement figures, cost of sales and bills of materials (BOMs, which list the materials and components needed for a given product) in public prospectuses measure different things. Procurement represents transactions in a reporting period; cost of sales represents resources consumed by products sold; a BOM relates to the configuration of a particular product version.

**Exhibit 05    Unitree's raw material procurement mix｜All products, 2025; Unit: RMB 10,000**

![Unitree's 2025 procurement expenditures across six raw material categories](assets/unitree-procurement.en.svg)

Sources: [\[9\]](#user-content-ref-9). Unitree prospectus, PDF page 149; raw material procurement categories for all products and components.

In 2025, Unitree purchased RMB 793.7800 million of raw materials, including RMB 402.5554 million in mechanical parts, RMB 177.8218 million in electronic components and RMB 176.4258 million in electrical materials. Together, these three categories amounted to RMB 756.8030 million, approximately 95.34% of total purchasing. They support multiple parts of the finished products, including structure, motion and control. The company's materials purchases included components across a variety of specifications for quadrupeds, humanoids and robot modules. To estimate motor, transmission and sensor purchasing prices for a given joint, buyers need its specific model, quantity, material specifications and settlement terms. Unitree also notes in its prospectus that average procurement prices for broad material categories do not readily reveal price movements for individual items.

**Exhibit 06    Materials' share rose while all production cost amounts increased｜Unitree, all principal business operations; Unit: RMB 10,000, %**

| Cost item | 2024 amount | 2025 amount | 2024 proportion | 2025 proportion |
| --- | ---: | ---: | ---: | ---: |
| Direct materials | 12,230.44 | 54,615.94 | 72.93% | 81.73% |
| Direct labor | 2,084.91 | 5,396.40 | 12.43% | 8.08% |
| Manufacturing overhead | 2,455.31 | 6,813.69 | 14.64% | 10.20% |
| Total | 16,770.67 | 66,826.03 | 100.00% | 100.00% |

Sources: [\[9\]](#user-content-ref-9). Unitree prospectus, PDF page 211; amounts and proportions as disclosed. Rounding may cause minor differences.

As production expanded, labor and overhead decreased as a proportion of Unitree's cost of principal business operations, while both increased in absolute amount. The company attributes the greater materials proportion to process standardization, improving worker proficiency and a higher humanoid share of product revenue. Production expansion therefore requires greater raw material supply while improved manufacturing processes can reduce unit processing inputs. Assessing the cost implications of higher output requires separate examination of material purchasing, labor productivity, equipment utilization and the actual product sales mix.

Unitree also disclosed that internally developed and manufactured core joint modules had entered volume production, while its overload-impact-resistant reducer technology remained in trial production. The company outsources certain mature processing operations. Its outsourced processing procurement expenditure was RMB 2.3881 million, RMB 7.0118 million and RMB 23.5467 million in 2023, 2024 and 2025 respectively, representing 2.72%, 4.17% and 3.50% of annual cost of revenue. OEMs may thus combine in-house manufacturing, external component purchasing and outsourcing of selected processes, retaining responsibility for core structures and quality while leveraging mature outside processing capacity to expand supply and optimize resources. Continued outsourcing depends on process consistency, lead times and cost. [\[9\]](#user-content-ref-9)

**Exhibit 07    Volume growth accompanied falling blended selling prices and costs｜Unitree humanoid product category; Unit: RMB 10,000 per robot**

![Blended average selling prices and cost of sales for Unitree humanoids, 2024 and 2025](assets/unitree-humanoid-unit-cost.en.svg)

Sources: [\[9\]](#user-content-ref-9). Unitree prospectus, PDF pages 146–147, 208 and 211–213. Average cost of sales equals humanoid-category cost of principal business sales divided by sales volume.

From 2024 to 2025, Unitree's humanoid sales rose from 412 to 5,215 robots, with sales revenue increasing from RMB 107.2976 million to RMB 867.8319 million and corresponding cost of principal business sales of RMB 32.9878 million and RMB 319.5659 million respectively. Dividing by actual sales volume, blended average cost of sales declined from approximately RMB 80,100 to RMB 61,300 per robot, or about 23.47%. Reported blended average selling prices declined from RMB 260,400 to RMB 166,400, or approximately 36.10%. The category's gross margin fell from 69.26% to 63.18%.

The company explained that its medium-sized G1, released in 2024, gradually became the predominant humanoid model sold. Its price, cost and gross margin were lower than those of the full-size H1. Unitree also adjusted selling prices as manufacturing and procurement costs declined. The relationship between R&D and production cost reductions and profit is therefore also shaped by competition and product mix. Suppliers assessing future pricing and profitability for a particular component need the prices, purchase volumes and change cycles for actual customer models, supported by component quotations and measured quality.

**Exhibit 08    Public evidence on robot material cost and supply arrangements｜Agility Robotics; Unit: USD per robot, %**

| Disclosure | Company information | Cost analysis application |
| --- | --- | --- |
| Digit generation 4 bill-of-materials cost | Approximately USD 125,000 per robot | Materials cost reference for a specific historical model |
| Component sourcing at June 30, 2026 | Approximately 66% of components sourced from US suppliers | Assess supplier geographic coverage and external sourcing capability |
| Key proprietary technologies | Cycloidal actuators, modular manipulation, sensing architecture, batteries and control systems | Identify systems for which the company maintains critical design and integration capabilities |

Sources: [\[10\]](#user-content-ref-10). Agility Robotics, SEC Form S-1/A, November 16, 2026; Business: Supply Chain & Manufacturing and Cost Reduction.

Digit generation 4's bill-of-materials cost of approximately USD 125,000 provides a hardware materials reference for a specific model; full manufacturing also entails assembly, testing and other expenses. The disclosed 66% relates to the geographic location of component suppliers, with no explicit breakdown by unit count or value. Procurement geography, product cost boundaries and proprietary technologies have distinct implications. Establishing whether local sourcing can reduce actual cost requires identifying components already available on a dependable basis, whether they meet life and precision requirements and what requalification would cost after supplier changes.

## 04　Precision transmission manufacturing economics

As robot sales increase, component suppliers first need precision machining and inspection capability, followed by production levels determined by actual customer orders. Precision reducer manufacturing involves materials, heat treatment or machining, assembly and inspection. Rework consumes machining and test resources and increases average cost per accepted unit. Supplier costs therefore depend on process efficiency and quality consistency in addition to material prices.

**Exhibit 09    Actual production and sales of Leaderdrive transmission products｜Individual physical product categories, 2025; Unit: units, pieces, sets, %**

| Product (unit) | Production volume | Sales volume | Ending inventory | Sales volume growth YoY |
| --- | ---: | ---: | ---: | ---: |
| Harmonic reducers (units) | 433,655 | 425,158 | 18,238 | +72.48% |
| Metal parts (pieces) | 644,827 | 712,038 | 141,084 | +81.56% |
| Electromechanical integrated products (sets) | 15,406 | 12,178 | 4,135 | +72.10% |

Sources: [\[11\]](#user-content-ref-11). Leaderdrive 2025 annual report, July filing version, PDF page 38; physical product categories have different statistical units.

In 2025, Leaderdrive sold 425,158 harmonic reducers, up 72.48% year on year, and 12,178 sets of electromechanical integrated products, up 72.10%. The company also reported RMB 476.4868 million in revenue for its harmonic reducers and metal parts category at a gross margin of 36.77%, and RMB 74.3034 million in revenue from electromechanical integrated products at a gross margin of 40.89%. The first financial category comprises two physical product classifications, while the second covers integrated products for various applications. Evaluating the price and profitability of a particular transmission component therefore requires additional information on revenue by product, specification and downstream use within these categories. [\[11\]](#user-content-ref-11)

**Exhibit 10    Transmission component cost composition changed as production expanded｜Harmonic reducers and metal parts category; Unit: %**

![Leaderdrive's cost composition for harmonic reducers and metal parts in 2024 and 2025](assets/leader-gear-cost-mix.en.svg)

Sources: [\[11\]](#user-content-ref-11). Leaderdrive 2025 annual report, PDF page 39; product category cost composition.

Within this product category, the direct materials proportion rose from 37.97% to 41.76%, direct labor from 24.95% to 25.37%, and outsourced processing from 8.25% to 9.48%. Although manufacturing overhead declined from 28.83% to 23.39% of total costs, its absolute amount increased from approximately RMB 59.9119 million to RMB 70.4643 million. Direct material costs increased by approximately RMB 46.9150 million year on year, accounting for about half of the category's incremental costs. As sales volumes expand, materials, labor and outsourced processing require more funds, while overhead becomes a smaller share of the larger cost base. Sourcing decisions should assess quotations for externally sourced qualified components, internal processing capability and incremental equipment investment on a consistent basis, selecting solutions based on full cost per accepted unit, quality and production capacity.

**Exhibit 11    Consolidated revenue growth and operating cash flow｜Leaderdrive; Unit: RMB 10,000, %**

| Item | H1 2025 | H1 2026 |
| --- | ---: | ---: |
| Consolidated revenue | 25,141.19 | 34,854.92 |
| Consolidated cost of revenue | 16,399.93 | 23,610.99 |
| Consolidated gross margin (calculated) | 34.77% | 32.26% |
| Net cash from operating activities | 4,679.61 | −1,741.57 |

Sources: [\[12\]](#user-content-ref-12). Leaderdrive 2026 interim report, PDF page 23. Gross margin equals consolidated revenue less cost of revenue, divided by revenue.

In H1 2026, Leaderdrive's consolidated revenue rose 38.64% year on year, but operating cash flow turned negative. The company explained that certain bank acceptance bills received from customers were endorsed to purchase long-term assets, while notes payable were used to settle operating payables, affecting operating cash when payments came due. Changes in operating cash flow can thus reflect bill usage, inventory, investment and payments to upstream suppliers as well as sales settlements. As customer purchases increase, component manufacturers need funding plans aligned with order delivery dates, capacity expansion and collection and payment timing to ensure volume delivery.

## 05　Component supply and customer adoption

From initial samples to dependable commercial delivery, suppliers typically progress through product design, customer qualification, supplier nomination, order placement, consecutive batch delivery and acceptance. Nomination means a customer has selected a supplier for a project; manufacturing, quality assurance and procurement still need to follow the project's progress. Analysis of component suppliers should therefore distinguish recognized financial revenue, actual quantities delivered and products remaining in validation.

**Exhibit 12    Revenue and gross profit for Tuopu Group's actuator-related products｜Company product classifications; Unit: RMB 10,000, %**

| Metric | H1 2025 (electric drive systems) | FY2025 (robotic actuators) | H1 2026 (robotic actuators) |
| --- | ---: | ---: | ---: |
| Revenue | 765.83 | 1,359.12 | 1,404.77 |
| Cost of revenue | 531.80 | 975.17 | 1,025.04 |
| Gross profit (calculated) | 234.04 | 383.95 | 379.74 |
| Gross margin | 30.56% | 28.25% (calculated) | 27.03% |

Sources: [\[21\]](#user-content-ref-21)[\[14\]](#user-content-ref-14)[\[13\]](#user-content-ref-13). Tuopu Group 2025 interim report, PDF pages 9 and 151; 2025 annual report, PDF page 195; 2026 interim report, PDF pages 8 and 141. Amounts converted from original figures; FY2025 gross margin calculated from revenue and cost.

Tuopu Group recorded approximately RMB 14.0477 million in robotic actuator revenue in H1 2026, reporting year-on-year revenue growth of 83.43% and cost growth of 92.75%. Gross margin was 27.03%, down 3.53 percentage points. Its H1 2025 report uses an "electric drive systems" category whose revenue and cost figures align with the year-on-year changes disclosed in the H1 2026 report. Growth analysis follows the company's latest disclosed year-on-year comparison; details of the precise product boundaries of the two classifications should be verified against further company information. Its interim report also disclosed that linear and rotary actuators and dexterous-hand motors had entered small-batch delivery, while body structures, foot impact absorption and flexible skin were still progressing toward industrialization. Actuators have thus generated actual sales revenue, with other products to be tracked through validation, delivery and acceptance. Cost growth outpacing revenue highlights the need to control materials, process and customer adaptation costs as sales expand in order to establish a more stable product contribution.

**Exhibit 13    Nominal capacity, cumulative orders and actual production｜Zhongding, H1 2026 figures and October investor engagement; Unit: pieces, units, robots**

| Product | Nominal annual capacity | Cumulative orders secured | Other progress disclosed |
| --- | ---: | ---: | --- |
| Harmonic reducers | 150,000 units | Approximately 300,000 units | Customer nominations include EngineAI, Fourier and another leading domestic customer |
| Micromotors | 540,000 pieces | Approximately 180,000 pieces | Nominated by a customer |
| Force sensors | 200,000 units | Not separately disclosed | Nominations and samples with multiple customers |
| Humanoid robot contract manufacturing | Not separately disclosed | Not separately disclosed | 60 robots actually produced in H1 2026 |

Sources: [\[15\]](#user-content-ref-15). Zhongding October 21, 2026, investor relations activity record, PDF pages 2–3; cumulative orders measured through H1.

Zhongding disclosed cumulative orders of approximately 300,000 harmonic reducers by the end of H1, compared with nominal annual production capacity of 150,000 units. Orders of this scale require a clear phased delivery schedule. Cumulative orders need to be matched with subsequent production scheduling, contractual deadlines and customer acceptance arrangements to validate delivery capabilities. Its force sensors have secured nominations at multiple customers and entered sampling, while contract manufacturing recorded actual production of 60 humanoids in H1. These data help gauge supply chain preparation and production progress; revenue and cash must be analyzed using delivery recognition and collection records.

**Exhibit 14    Actuator supply and qualification progress across companies｜Public company disclosures**

| Company and product | Actual progress through reporting period | Business outcomes to monitor |
| --- | --- | --- |
| Shuanglin: linear actuating joints and inverted planetary roller screws | Ninghai Meiqiao Phase I line, with capacity of 100,000 sets, ready for volume manufacturing; nominated by a domestic emerging EV manufacturer; relevant humanoid components in small-batch production | Customer-confirmed batch quantities, yield and subsequent orders |
| Sanhua: bionic electromechanical actuators | Interim report states core products are being delivered steadily in batches; production lines continue ramping up | Product-specific revenue, customer acceptance and actual delivered volumes |
| Inovance: motors and bionic arms | October investor engagement reported volume delivery to certain leading customers; wheeled humanoid undergoing validation in its own factory | Model-specific sales and collections; orders and revenue in the tens of millions of RMB for the year were expectations at that time |

Sources: [\[16\]](#user-content-ref-16)[\[17\]](#user-content-ref-17)[\[18\]](#user-content-ref-18). Shuanglin interim report, PDF pages 11 and 22; Sanhua interim report, PDF page 13; Inovance October investor relations activity record, PDF pages 1–3.

These suppliers are extending their established automation or manufacturing businesses into new actuator products, but their near-term priorities differ. Products at the small-batch stage must continue meeting technical requirements in new production batches after customer qualification. Products entering volume delivery need to increase actual capacity while maintaining consistent quality and delivery. Suppliers with established production capacity should align new equipment investment with orders already secured, customer qualification status and anticipated delivery schedules.

**Exhibit 15    Commercial progress of Keli Sensing's robot force sensors｜Company disclosures; Unit: sensors, customers**

| Date and evidence | Reported progress |
| --- | --- |
| 2025 robot force sensor sales | More than 1,500 sensors sold; samples provided to more than 70 customers |
| H1 2026 robot force sensor sales | More than 2,000 sensors sold, which the company stated exceeded shipments for all of the prior year |
| Monthly orders from April 2026 | Consistently above 1,000 sensors |
| Customer progress through H1 2026 | Samples supplied cumulatively to more than 90 humanoid, collaborative and industrial robot companies; volume orders secured from certain customers, with several leading customers still in validation |

Sources: [\[19\]](#user-content-ref-19)[\[20\]](#user-content-ref-20). Keli Sensing 2025 annual report, PDF page 12; 2026 interim report, PDF page 9.

Keli disclosed sales of more than 2,000 robot force sensors in H1 2026 and reported volume shipments in rehabilitation or therapy robots, humanoids and other applications. Orders, sampling and sales represent distinct operating stages, and the product counts cover multiple robot types. Scaling force sensor deliveries requires not only processing capability but also reliable measurement, calibration and control integration at customer sites. The company's automated calibration and inspection line development can support the transition from small-batch supply to dependable volume deliveries. Future evidence may include consistent quality across measurement ranges and applications, actual purchasing, and repeat orders, establishing whether new manufacturing capacity has translated into sustained revenue.

## 06　Make-or-buy economics for joint modules

Once a joint design has been chosen, the OEM decides whether to source finished modules externally or invest in an in-house production line. Buying modules externally reduces initial equipment investment, while in-house production may lower unit costs at a given level of demand and align product evolution more closely with internal engineering. Both options must deliver qualified modules meeting the same functional, load, precision, durability and quality assurance requirements. The following independent illustrative scenario compares purchasing and production costs for qualified rotary joint modules before whole-robot assembly.

**Exhibit 16    Baseline make-or-buy assumptions｜Author's scenario; Unit: RMB, RMB 10,000, %, hours, minutes**

| Parameter | Buy | Make |
| --- | ---: | ---: |
| Delivered quotation / incoming inspection cost per accepted module | RMB 1,350 / 40 | — |
| Material cost / machining and routine inspection per initial production attempt | — | RMB 800 / 130 |
| First-pass yield / share of failed units for which rework is attempted | — | 92% / 50% |
| Rework success rate / cost per rework attempt | — | 75% / RMB 150 |
| Final rejected unit disposal cost | — | RMB 20 per unit |
| Equipment investment / allocation period | — | 480 (RMB 10,000) / 5 years |
| Tooling investment / allocation period | — | 60 (RMB 10,000) / 3 years |
| Annual fixed cash expense | — | 34 (RMB 10,000) |
| Annual scheduled hours / productive uptime | — | 2,000 hours / 85% |
| Bottleneck time per initial attempt / additional rework attempt | — | 5 / 10 minutes |

Source: Author’s scenario for Exhibit 16. See the accompanying workbook for inputs and calculations.

The external supplier replaces or accepts returns of delivered components that fail contractual quality requirements. Delivered purchase and incoming inspection costs total RMB 1,390 per accepted module. For the make option, equipment investment is allocated over five years and tooling over three, resulting in annual depreciation of RMB 960,000 and tooling amortization of RMB 200,000. Adding RMB 340,000 in annual fixed cash expenditure gives annual fixed cost of RMB 1.50 million.

Assume first-pass yield is 92%, rework is attempted on half of the 8% failed units, and rework succeeds 75% of the time. A further 3% of units therefore pass acceptance after rework, resulting in a final yield of 95%. Average cost per initial production attempt, including materials, machining, routine inspection, expected rework and final scrap disposal, is RMB 937. Rework also consumes bottleneck processing time, so average bottleneck time per initial attempt is 5.4 minutes. At 2,000 scheduled hours and 85% productive uptime, the annual initial production attempt limit is approximately 18,888, corresponding to planned qualifying output of approximately 17,943 modules.

**Exhibit 17    In-house unit cost falls as volume increases｜Baseline scenario in which the full demand for qualified modules is feasible; Unit: RMB per qualified unit**

![Make-or-buy unit cost at different levels of demand for qualified components](assets/make-buy-volume.en.svg)

Source: Author’s scenario for Exhibit 17. See the accompanying workbook for inputs and calculations.

At annual demand of just 2,000 qualified modules, in-house unit cost is RMB 1,736.66, above external purchasing cost of RMB 1,390. At demand of 6,000 modules, in-house unit cost falls to RMB 1,236.35. The line must undertake 6,316 initial production attempts, and total annual in-house cost is approximately RMB 7.4181 million, providing a standard annual cost saving of approximately RMB 921,900 versus RMB 8.3400 million for purchased modules. At demand of 15,000, if quality and productive uptime are maintained, in-house unit cost declines further to RMB 1,086.35. Higher volume spreads fixed equipment, tooling and management expenses across more accepted units.

On a continuous approximation, annual break-even demand is RMB 1.50 million ÷ (1,390 − 937 ÷ 95%), or approximately 3,715.78 units. Accounting for integer production attempts, at demand of 3,716 units making the modules still costs RMB 304 more; at 3,717 units it costs RMB 149 less. At demand of 18,000, the baseline in-house line can deliver only 17,943 qualified parts, leaving a shortfall of 57. The OEM must add capacity, make supplementary purchases or revise its delivery plan, and compare costs between two solutions that can both meet the complete requirement.

**Exhibit 18    First-pass yield affects production capacity and unit cost｜Annual demand of 15,000 modules; Unit: modules, %, RMB per qualified unit**

| First-pass yield | Final yield after rework | Annual qualified capacity | Demand shortfall | In-house unit cost when full demand can be met |
| ---: | ---: | ---: | ---: | ---: |
| 92% | 95.00% | 17,943 | 0 | 1,086.35 |
| 85% | 90.625% | 16,075 | 0 | 1,140.71 |
| 80% | 87.50% | 14,875 | 125 | — |
| 65% | 78.125% | 11,805 | 3,195 | — |

Source: Author’s scenario for Exhibit 18. See the accompanying workbook for inputs and calculations.

In this scenario, first-pass yield declining from 92% to 85% increases rework inputs and unit costs and reduces annual deliverable qualified volume by 1,868. If first-pass yield falls further to 80%, the line can produce only 14,875 planned qualified units, falling short of annual demand of 15,000. Improving design and manufacturing consistency can both reduce direct rework expenditure and free machining and inspection hours. Process improvement should therefore track first-pass yield, final yield after rework and output per working hour while keeping acceptance standards unchanged.

On an equal-delivery basis, the in-house cost for 14,875 pieces is RMB 17,607,500. Buying the remaining 125 pieces at RMB 1,390 each, including incoming inspection, adds RMB 173,750. The mixed-source alternative therefore costs RMB 17,781,250, versus RMB 20,850,000 for full outsourcing. This holds only if the supplier confirms equivalent quality, the same delivered price, delivery on time and no expediting premium. Otherwise do not compare the partial-output in-house unit cost against that of full delivery. Supplementary worksheet C1 reproduces the calculation.

**Exhibit 19    Changes in supplier quotes affect in-house economics｜Baseline first-pass yield of 92%; Unit: RMB per qualified unit, RMB 10,000**

| Annual demand (modules) | External delivered quotation | External unit cost including inspection | In-house unit cost | Annual savings from making rather than buying |
| ---: | ---: | ---: | ---: | ---: |
| 6,000 | 1,350 | 1,390 | 1,236.35 | +92.19 |
| 6,000 | 1,150 | 1,190 | 1,236.35 | −27.81 |
| 6,000 | 950 | 990 | 1,236.35 | −147.81 |
| 15,000 | 1,150 | 1,190 | 1,086.35 | +155.48 |

Source: Author’s scenario for Exhibit 19. See the accompanying workbook for inputs and calculations.

At annual demand of 6,000 modules, the break-even external delivered quotation is approximately RMB 1,196.35 (in-house unit cost less RMB 40 of incoming inspection). If the external supplier reduces the delivered quotation from RMB 1,350 to RMB 1,150, buying yields a lower standard cost. At annual demand of 15,000, making remains cheaper at the same external quotation. Purchasing agreements, volumes and capacity for qualified parts must therefore be updated dynamically. More firm demand plans and qualified production records allow a more accurate assessment of the efficiency of in-house investment.

If the delivered quote falls to RMB 950, the external cost including inspection is RMB 990 per qualified piece. With annual fixed costs of RMB 1.50 million, RMB 937 per initial production attempt and final yield of 95%, continuous break-even demand is 1,500,000 ÷ (990 − 937/95%) ≈ 407,143 pieces, well above the baseline single-line capacity of 17,943 qualified pieces. Under these assumptions, increasing volume on the same line alone cannot achieve cost parity. Supplementary worksheet C2 reproduces this calculation.

**Exhibit 20    Investment funding and annual cash savings｜Baseline annual demand of 6,000 modules; Unit: RMB 10,000, years**

| Metric | Amount or duration |
| --- | ---: |
| Initial investment in equipment and tooling | 540.00 |
| First month's average 500 qualified modules: production and fixed cash reserve | 52.21 |
| Total start-up cash reserve | 592.21 |
| Annual in-house operating cash expenditure | 625.81 |
| Annual external purchasing cash expenditure | 834.00 |
| Annual operating cash savings | 208.19 |
| Simple payback on initial equipment and tooling | Approximately 2.59 years |

Source: Author’s scenario for Exhibit 20. See the accompanying workbook for inputs and calculations.

Unlike standard cost analysis, cash flow analysis distinguishes one-time equipment and tooling investment from actual annual payments for materials, machining and maintenance. With baseline demand evenly distributed, producing 500 qualified modules in the first month requires 527 initial production attempts and approximately RMB 493,800 in production cash plus RMB 28,300 in monthly fixed expenditure. Including initial equipment and tooling investment, approximately RMB 5.9221 million is required. At baseline annual volume, assuming both alternatives are paid within the year and excluding additional equipment purchases, annual operating cash savings amount to approximately RMB 2.0819 million. The RMB 5.4 million initial equipment and tooling investment thus has a simple payback of approximately 2.59 years. Actual start-up funding also depends on customer payments, supplier terms, work-in-process reserves and equipment commissioning schedules. If demand falls short or actual qualified capacity is below plan, annual expenses and additional funding requirements for in-house manufacturing must be recalculated.

## 07　Supply chain validation and investment decisions

After a make-or-buy decision, OEMs must still verify whether qualified products can be supplied reliably according to assembly schedules. Actual component production is variable, particularly during model changeovers, scaling production and new customer line integration, when further qualification time may be required. Incoming inspection of purchased parts can verify specifications and consistency, followed by durability, temperature rise, measurement accuracy and reliability testing under the finished robot's actual task conditions.

**Exhibit 21    Align production and funding with qualification milestones｜Implementation framework for buyers and suppliers**

| Stage | Key evidence | Implementation steps |
| --- | --- | --- |
| Model confirmation and sampling | Defined customer operating conditions, matching drawings and interfaces, samples meeting initial specifications | Complete necessary sample investment; record failed tests and subsequent modifications |
| Small-batch validation | Consecutive batches pass the same inspections and meet task and life requirements on the robot | Prepare reusable tooling, inspections and dedicated production documentation; purchase in batches to verify quality |
| Volume supply | Continuous deliveries and customer acceptance; traceable records of production efficiency, rework and payment and collection | Map confirmed orders to available processing hours, funding budgets and safety stock |
| Reuse across customers and models | Same product range used by an independent customer or another robot model, with repeat paid purchases | Prioritize common manufacturing, testing and service capacity while verifying acceptance and payment at each customer |
| Sustained supply | Component life, returns, downtime and replacement costs meet factory operating requirements | Maintain quality records, spare parts and maintenance service; align subsequent capacity with actual usage demand |

Source: Author’s analytical framework based on the cases in this report (Exhibit 21).

Once customers nominate a component for a project, suppliers should progressively map demand onto production and inspection capacity, based on concrete delivery periods and expected volume. For joints required to operate over long periods, failures and maintenance expenses should be tracked even after consecutive successful technical qualification. Manufacturing yield improvements help reduce unit manufacturing cost when reflected in actual order volumes and deliveries of qualified components.

OEMs should develop supply strategies according to the importance of individual joints and sensors. General-purpose components qualified under the same operating conditions by multiple suppliers can be sourced from several vendors with common quality standards. Parts critical to control, load-bearing or precision fit require more comprehensive qualification, design documentation and supplier cooperation. By retaining actual purchasing and in-house cost data, OEMs can reassess internal and external resource allocation whenever demand, product iterations or supplier prices change.

## 08　Conclusions and outlook

### Overall assessment

The make-or-buy decision starts with the cost of an accepted module of a specified design. A manufacturer’s average cost across robot models is not the bill of materials for any one robot, and a supplier’s cumulative orders do not establish this year’s production load. Customer requirements, realized costs and payment for deliveries answer different questions.

**First, precision transmission, motion control and sensing components have an established industrial application base, while new robotic configurations create additional requirements.** In 2025, global new industrial robot installations reached 603,307, of which 354,226 were in China. Meanwhile, the IFR reported sales of approximately 6,900 full-size humanoids over 140 cm tall for commercial and professional applications, including units used in research and pilots. The established market allows component suppliers to accumulate production, inspection, purchasing and service experience, while new robot applications require motors, reducers, screw drives and sensing components to be selected for specific operating conditions. Suppliers need to translate emerging demand into product specifications, named customers and actual purchase orders, estimating quantities based on model-level joint configurations. [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)[\[22\]](#user-content-ref-22)

**Second, manufacturing at scale can improve unit costs, while price and product mix changes can also affect commercial returns.** Unitree's blended average cost of sales for humanoids declined from approximately RMB 80,100 in 2024 to RMB 61,300 in 2025; blended average selling price declined from RMB 260,400 to RMB 166,400, and gross margin declined from 69.26% to 63.18%. Over the same period, Leaderdrive's manufacturing overhead share for harmonic reducers and metal parts declined from 28.83% to 23.39%, while actual overhead expenditure increased. The two sets of figures describe product-level changes in cost of sales and changes in the production cost mix, respectively. As component suppliers scale output, they should manage product profitability using actual lifecycle purchasing prices, processing quality and unit manufacturing cost, allocate capacity by actual model and customer requirements, and assess cost per accepted unit, delivery capability and profit contribution together. [\[9\]](#user-content-ref-9)[\[11\]](#user-content-ref-11)

**Third, sustained commercialization requires suppliers to translate orders into dependable deliveries and cash receipts.** Tuopu's robotic actuator product revenue in H1 2026 reached approximately RMB 14.0477 million, at a gross margin of approximately 27.03%. Zhongding reported cumulative orders of approximately 300,000 harmonic reducers, which still need to be reconciled with nominal capacity and contract delivery schedules. Keli sold more than 2,000 robot force sensors in the same period and continued customer qualification across various robot types. These examples provide evidence of different commercial stages, from supplier nomination and orders through actual sales and volume delivery. Meanwhile, Leaderdrive's revenue increased over the same period while group operating cash flow turned negative, showing that payment arrangements involving bills and upstream suppliers affect actual operating funding. Manufacturers should align production capability and cash plans with verifiable acceptance, actual collections and subsequent orders. [\[12\]](#user-content-ref-12)[\[13\]](#user-content-ref-13)[\[15\]](#user-content-ref-15)[\[20\]](#user-content-ref-20)

In the author's like-for-like rotary joint scenario, at annual demand of 6,000 qualified parts, standard make cost is approximately RMB 1,236.35 per unit, below RMB 1,390 for purchased parts, but equipment and tooling require upfront investment of RMB 5.4 million. Smaller order volumes, weaker yield or lower supplier quotations narrow the cost advantage of making a component internally. Industry investment should align manufacturing scale with customer demand, incorporating quality improvement, delivery capability and cash recovery into a common operating plan.

### Future outlook

**Near term (approximately the next year): qualified products progress toward repeat deliveries.** Applications already receiving small batches should build quality records across successive batches and demonstrate independent customer repeat orders. For products with established line capacity but still in qualification, output should follow actual orders, processing hours and yield, with sales progress confirmed through deliveries and acceptance. Buyers can improve manufacturing consistency, incoming inspection, whole-robot assembly and operating life records for the same component model, translating qualified products into predictable procurement requirements.

**Medium term (approximately one to three years): component standardization and joint module reuse.** Stable functional interfaces and testing standards for joints, motors, transmission and sensor feedback can allow some products and manufacturing processes to be reused across robot models and customers. Suppliers can reduce new-project development and quality management costs through common component designs, stable processes and automated inspection. OEMs should adjust make-or-buy scope dynamically based on sustained demand, actual pass rates and supplier price changes. Companies with standardization capabilities may extend manufacturing achievements on an individual model into wider procurement and ongoing revenue.

**Long term (beyond three years): from individual component performance to system reliability and commercial efficiency.** Sustained robot operation in complex environments requires joints, sensing, control systems and energy configurations to work together. If key component quality and service life continue to improve, and similar products can be replicated across customers and delivered consistently, economics may improve as real demand grows. If manufacturing consistency, control adaptation or repair capability progress slowly, expansion may remain constrained by downtime, rework and after-sales expense. Long-term competitiveness will depend on repeatedly delivering qualifying output to the same standards, at controllable cost and with actual customer business benefits. These periods are observation windows for industry progress rather than commitments to future industry scale or deadlines for reaching specified targets.

### Decisions and monitoring indicators

**Exhibit 22    Developments that could justify additional industry investment｜Author's monitoring framework**

| Question | Core indicators to monitor | Corresponding decision |
| --- | --- | --- |
| Has incremental component demand materialized? | Formal procurement, actual deliveries, customer acceptance, repeat purchases and collections by model | Allocate new capacity against verified orders and delivery requirements |
| Does internal manufacturing offer a cost advantage? | Total finished unit cost at equivalent quality, supplier quote, fixed investment, capacity and first-pass yield | Recalculate break-even demand and deliverable line capacity; retain external sourcing if necessary |
| Can products be used reliably over time? | Continuous operating life, failure and return records, maintenance cost and spare parts availability | Evaluate products and suppliers in actual use conditions; expand applications once confirmed |
| Can production investment yield cash receipts? | Production prepayments, inventory, receivables upon acceptance, bills and payments at maturity, and available funding | Align funding with order schedules, manufacturing and acceptance cycles |

Source: Author’s analytical framework based on the cases in this report (Exhibit 22).

Commercial opportunities in embodied AI hardware will emerge where individual components have been validated in specific processes. For component suppliers, expanding the capability to manufacture qualified parts and sustain supply is the basis for translating incremental purchasing demand into business results. For OEMs and buyers, selecting products for actual operating conditions and comparing cost under equivalent quality and supply conditions can ensure that additional investment delivers clear customer value.

### Research scope and methodology

This report draws on industry statistics, company financial reports, prospectuses and product technical documentation available as of December 2026. Procurement, cost of principal business operations, sales volumes, nominal capacity, cumulative orders and customer validation figures retain the companies' original reporting definitions. Figures covering multiple product categories, robot models or consolidated businesses illustrate commercial mechanisms.

The author's joint-module scenario compares one internal production line and external sourcing with defined return and replacement obligations, using the same quality standard. Capacity, rework and quality losses use expected ratios; required production attempts are rounded up and capacity down. Equipment and tooling costs are allocated on a straight-line basis without residual value. Cost of capital, taxes, additional working capital requirements and new tooling are excluded. The calculations do not represent company quotations or operational forecasts.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [IFR: World Robotics 2026, Industrial Robots, Executive Summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf#page=4)  2026-09-24

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [IFR: World Robotics 2026, Service Robots, Executive Summary](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Service_Robots.pdf#page=6)  2026-09-24

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Harmonic Drive: Strain-wave gearing technology](https://www.harmonicdrive.net/technology/harmonicdrive)  Technical product documentation, as of 2026-12-24

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Nabtesco: Introduction to precision reduction gear technology](https://precision.nabtesco.com/en/products/introduction/)  Technical product documentation, as of 2026-12-24

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [Neugart: Precision planetary gearboxes](https://www.neugart.com/en-us/gearboxes/precision-gearboxes)  Technical product documentation, as of 2026-12-24

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [SKF: Ball and planetary roller screws and electromechanical cylinders](https://www.skf.com/skf/campaign/mechatronicsin/media/4351_EN.pdf#page=6)  Product manual, as of 2026-12-24

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [Kollmorgen: Frameless motors, product and technology information](https://www.kollmorgen.com/en-us/products/motors/frameless-motors)  Technical product documentation, as of 2026-12-24

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [ATI Industrial Automation: Multi-axis force/torque sensors](https://www.ati-ia.com/products/ft/ft_productDesc.aspx)  Technical product documentation, as of 2026-12-24

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [Unitree Robotics: IPO prospectus for listing on the STAR Market](https://static.cninfo.com.cn/finalpage/2026-08-14/1225472621.PDF)  2026-08-14

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Agility Robotics: Form S-1/A, Business — Supply Chain & Manufacturing](https://www.sec.gov/Archives/edgar/data/2074973/000121390026120842/ea0312344-s1a1_agility.htm)  2026-11-16

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Leaderdrive: 2025 annual report (July filing version)](https://static.cninfo.com.cn/finalpage/2026-07-10/1225418036.PDF)  2026-07-10

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Leaderdrive: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-27/1225513912.PDF)  2026-08-27

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [Tuopu Group: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-28/1225521853.PDF)  2026-08-28

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [Tuopu Group: 2025 annual report](https://static.cninfo.com.cn/finalpage/2026-03-24/1225026446.PDF)  2026-03-24

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [Zhongding: Investor relations activity record (2026-003)](https://static.cninfo.com.cn/finalpage/2026-10-21/1225614608.PDF#page=2)  2026-10-21

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [Shuanglin: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-25/1225498971.PDF)  2026-08-25

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [Sanhua Intelligent Controls: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-27/1225514004.PDF)  2026-08-27

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [Inovance: Investor relations activity record](https://static.cninfo.com.cn/finalpage/2026-10-28/1225635636.PDF)  2026-10-28

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [Keli Sensing: 2025 annual report](https://static.cninfo.com.cn/finalpage/2026-04-28/1225199660.PDF)  2026-04-28

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [Keli Sensing: 2026 interim report](https://static.cninfo.com.cn/finalpage/2026-08-28/1225518537.PDF)  2026-08-28

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [Tuopu Group: 2025 interim report](https://static.cninfo.com.cn/finalpage/2025-08-29/1224610322.PDF#page=9)  2025-08-29

<a name="ref-22"></a><a name="user-content-ref-22"></a>

[22] [IFR: Global Sales of Professional Service Robots Surge 24%](https://ifr.org/ifr-press-releases/news/global-sales-of-professional-service-robots-surge-24-percent)  2026-09-30

## Related Regulatory and Exchange Disclosures

- [CNINFO: Listed-company reports and filings](https://www.cninfo.com.cn/)
- [Shanghai Stock Exchange: Information disclosure](https://www.sse.com.cn/disclosure/listedinfo/announcement/)
- [Shenzhen Stock Exchange: Listed-company announcements](https://www.szse.cn/disclosure/listed/notice/index.html)
- [US Securities and Exchange Commission: EDGAR corporate filings](https://www.sec.gov/edgar/search/)






## Image credit

[gear artifact](https://www.nist.gov/image/gear-artifact) · National Institute of Standards and Technology (NIST)[ · NIST public-information reuse policy](https://www.nist.gov/copyrights-disclaimers) · Cropped and resized. Precision inspection of a gear calibration artifact.
