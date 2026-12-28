# HBM and Advanced DRAM: Turning AI Server Demand into Deliverable Supply

Author: Weltin Shao
Keywords: High-bandwidth memory; Server DRAM; Stack yield; Wafer output; Supply agreements; Capital expenditure
Data as of December 2026

## 01 HBM requirements for eight-GPU servers

In December 2026, AWS made two commercial Rubin GPU configurations generally available. Each GPU in the eight-GPU P7-Rubin has 252GB of high-bandwidth memory (HBM), or 2,016GB per instance. The 72-GPU P7-VeraRubin has 288GB per GPU, about 20.7TB in total. Applying the larger system’s per-GPU specification to the eight-GPU instance would overstate its memory requirement by 14.3%. [2][3]

HBM places multiple layers of dynamic random-access memory (DRAM) close to the accelerator, where they hold frequently accessed data. Capacity is only part of what a customer buys. An eight-GPU B300 node has 2,304GB against 2,016GB for P7-Rubin, yet the latter offers up to 16TB/s per GPU, twice the former’s peak. Capacity sets the amount of resident data; bandwidth sets the rate at which it can move. Compute and interconnects also affect application throughput. [1][2][5]

### HBM capacity in four eight-GPU systems
Unit: GB of capacity; TB/s peak per GPU

| Platform | HBM | GB/GPU | GB/node | TB/s/GPU |
| --- | --- | --- | --- | --- |
| HGX H200 SXM | 3E | 141 | 1128 | 4.8 |
| HGX B200 SXM | 3E | 180 | 1440 | Up to 8 |
| HGX B300 SXM | 3E | 288 | 2304 | Up to 8 |
| EC2 P7-Rubin | 4 | 252 | 2016 | Up to 16 |

Source: [1] Tables 1–2; [2] P7-Rubin specifications. Node capacity = per-GPU capacity × 8.

A fleet estimate therefore needs the node count, GPUs per node and capacity per GPU for each configuration. Moving 100 eight-GPU nodes from B200 to B300 would increase HBM demand from 144TB to 230.4TB, or 60%, with no change in the server count. P7-Rubin separately includes 3TiB of CPU-side memory. It belongs on a different procurement line. [1][2]

## 02 Stack height and die density

A 36GB stack can reach 48GB by adding four more 24Gb DRAM dies, or by keeping 12 layers and moving from 24Gb to 32Gb dies. Both add one-third more capacity. The first consumes more dies per stack; the second requires higher-density silicon. In March 2026 Micron disclosed 48GB samples taking the first route. In June, SK hynix shipped samples of a 48GB HBM4E stack with only 12 layers. In December Micron also disclosed that its HBM4E uses 32Gb dies. [4][6][14]

### Two paths to higher capacity per stack
Unit: Gb per die and GB per stack; 8 bits = 1 byte

| Configuration | Gb/die | Layers | GB/stack | Evidence |
| --- | --- | --- | --- | --- |
| HBM3E (SK hynix) | 24 | 8 | 24 | Previously shipped |
| HBM3E (SK hynix) | 24 | 12 | 36 | Volume production, Sep 2024 |
| HBM4 (Micron) | 24 | 12 | 36 | Volume shipments, CY Q1 2026 |
| HBM4 (Micron) | 24 | 16 | 48 | Sampling disclosed, Mar 2026 |
| HBM4E (SK hynix) | 32 (derived) | 12 | 48 | Sampled, Jun 2026 |

Source: [5] HBM3E; [4][6] Micron HBM4; [14] SK hynix HBM4E. Last row: 48GB × 8 ÷ 12 = 32Gb per die.

More layers must fit within the available package height. SK hynix thinned the DRAM in its 12-high HBM3E by 40%; the package retained the thickness of its eight-high predecessor while capacity rose from 24GB to 36GB. Thinner dies can warp, and heat must escape from the finished assembly. Adding four layers changes not just the number of dies but also the workload for assembly and testing. [5][7]

A buyer comparing equal-capacity parts still needs to check bandwidth, physical dimensions and qualification. Micron’s 36GB, 12-high HBM4 started volume shipments in calendar Q1 2026 and offers more than 2.8TB/s per stack. A 48GB sample gives a design team something to validate; a monthly delivery schedule for a production system requires separate evidence. [4]

## 03 Delivery bottlenecks and yield thresholds

An accelerator can move to integration only when its required HBM is available. Advantest describes separate wafer tests for the DRAM and logic base, followed by tests on the bonded stack. Customer-specific temperatures and test conditions can change the time required. A supplier promising a delivery month needs to reconcile screened dies, logic bases and the number of stacks that assembly and test can process in that month. [7]

Consider an illustrative order for 9,600 customer-qualified 36GB, 12-high stacks in one period. Suppose 144,000 screened DRAM dies can form 12,000 stacks. Only 11,000 qualified logic bases are available, and assembly and test can process 10,500 stacks. The smallest of the three determines starts. A 90% final pass rate delivers 9,450 stacks, leaving 150 stacks or 5,400GB unfilled. Applying front-end yield again would double-count losses already screened out. [4][7]

### Qualified output against an order for 9,600 stacks
Unit: Stacks per period; illustrative scenarios

| Case | Value |
| --- | --- |
| 85% pass rate | 8925 |
| 90% pass rate | 9450 |
| Order target | 9600 |
| 95% pass rate | 9975 |

Source: [4][7] Stack design and test stages. Counts and pass rates are assumptions. Current starts = 10,500; expansion also requires qualified bases and dies. Dashed line marks demand separately from the modeled output.

At 10,500 starts, the final pass rate must reach 9,600 ÷ 10,500, or 91.43%. At 90%, the minimum is 10,667 starts, 167 more than planned. At 85%, at least 11,295 starts are needed: 11,295 × 85% = 9,600.75, or 9,600 whole good stacks. This requires a minimum of 795 additional assembly-and-test slots and 295 qualified bases relative to the base case. The original 11,000 bases support 9,350 good stacks at that pass rate. These are minimum quantities at fixed pass rates. Before confirming delivery, obtain actual pass rates across consecutive lots of the specified part and reserved slots for the period, then recalculate at a lower evidenced rate or allow spare capacity as needed.

## 04 Wafer allocation and product mix

AI servers need both accelerator HBM and host memory. SK hynix reported a substantial rise in server DDR5 sales as HBM4 shipments ramped in Q3 2026. Micron estimated that a given number of HBM3E bits takes about three times as many wafers as standard DRAM and expects HBM4E to approach four times. This is a wafer requirement for equal bit output, not a selling-price ratio. [6][8]

Set output to 100 if all wafers make standard DRAM. If HBM represents 10% of delivered bits and needs three times the wafers per bit, the line can deliver 83.33 units, of which 8.33 are HBM. At a 20% HBM share and a 4× wafer ratio, the same budget delivers 62.50 units in total, including 50 units of standard DRAM. The assumed mix is a share of final bits, not a share of allocated wafers. [6]

### How the HBM mix changes bit output at a fixed wafer budget
Unit: Index; all-standard-DRAM output = 100

| HBM share of bits | Wafer ratio | HBM output | Standard DRAM | Total output |
| --- | --- | --- | --- | --- |
| 10% | 3× | 8.33 | 75 | 83.33 |
| 20% | 3× | 14.29 | 57.14 | 71.43 |
| 10% | 4× | 7.69 | 69.23 | 76.92 |
| 20% | 4× | 12.5 | 50 | 62.5 |

Source: [6] HBM3E ~3×; HBM4E expected close to 4×. Mix and budget are illustrative. Total bits = 100 / [1 + share × (ratio − 1)].

When wafers are the binding constraint, compare contribution per wafer. If each saleable HBM bit requires three times the wafers, it needs three times the contribution per bit to match standard DRAM on this measure. Contribution here is net of volume-dependent costs, including the applicable packaging and testing. A selling-price premium matters only after those costs. If test time becomes the limiting resource, compare qualified stacks and contribution per tester-hour instead.

## 05 Production milestones at three suppliers

Samsung began volume production of HBM4 in February 2026 and shipped HBM4E samples to customers in May. Micron began volume shipments of 36GB HBM4 in calendar Q1 and confirmed sampling HBM4E to multiple customers in December. In its October review of Q3, SK hynix described a ramp in HBM4 shipments. Sampling puts a part in customers’ hands for evaluation; volume shipments establish that products are already being delivered at scale. [4][6][8][9]

### What the three suppliers have disclosed
Unit: Reported milestones as of December 24, 2026

| Supplier | Observed milestone | What to check next |
| --- | --- | --- |
| Samsung | HBM4 in volume production in Feb; HBM4E samples in May | First HBM4E volume shipments |
| SK hynix | HBM4E samples in June; HBM4 shipments ramped in Q3 | Whether Q4 HBM4 volume and revenue both exceeded HBM3E |
| Micron | 36GB HBM4 shipped in volume in Q1; HBM4E sampling disclosed in Dec | Whether HBM4 bits overtake HBM3E in early 2027 |

Source: [9] Samsung, August; [8][14] SK hynix, June/October; [4][6] Micron, March and December. Quarters in this exhibit are calendar quarters.

The pace of a transition also depends on the unit being measured. SK hynix expected HBM4 to overtake HBM3E in both shipment volume and revenue in Q4. Micron expected a crossover in bit shipments in early 2027. Higher prices can bring the revenue crossover forward, while greater capacity per stack can make bits grow faster than stack count. Subsequent results must be tested against each company’s stated measure. [6][8]

Logic bases are another dependency. Samsung attributed improved Q3 foundry sales and earnings partly to higher HBM base-die sales and partly to advanced-node sales. Base-die orders can be an early indication of a stack ramp. When sizing the market, however, upstream base-die sales and downstream finished-stack sales should be reported separately so the same component value is not counted twice. [13]

## 06 Sales contracts and expansion funding

Micron reported close to US$2bn in HBM product revenue for fiscal Q4 2025. For the quarter ended December 3, 2026, it reported about US$46.5bn in DRAM revenue and US$20.909bn from its Cloud Memory Business Unit. That unit includes memory for large hyperscalers and HBM for all data center customers. Product, business-unit and consolidated measures answer different questions; they do not form a time series of HBM sales. [6][10][11]

### Four Micron disclosures and what each covers
Unit: US$bn; FY27 Q1 ended December 3, 2026

| Measure | Period | US$bn | Coverage |
| --- | --- | --- | --- |
| HBM revenue | FY25 Q4 | Nearly 2.0 | HBM products |
| Cloud Memory revenue | FY27 Q1 | 20.909 | Hyperscaler memory and data center HBM |
| DRAM revenue | FY27 Q1 | About 46.5 | DRAM across markets |
| Group revenue | FY27 Q1 | 63.613 | Consolidated |

Source: [11] FY25 Q4 remarks, p. 4; [10] FY27 Q1 segment revenue; [6] DRAM revenue. The measures overlap and are not additive.

Quarterly operating cash flow was US$48.248bn. Micron spent US$13.210bn on property, plant and equipment; government incentives of US$1.446bn and asset-sale proceeds of US$0.031bn reduced net capital spending to US$11.733bn. Adjusted free cash flow was US$36.515bn. Net capex absorbed 24.3% of operating cash. This describes the group’s funding capacity, not an HBM project return: Micron does not disclose capex by segment. [10][12]

### Micron operating cash flow and net capital spending
Unit: US$ million; Micron group, FY27 Q1

| Measure | Amount |
| --- | --- |
| Operating cash flow | 48248 |
| Net capital spending | 11733 |
| Adjusted free cash flow | 36515 |

Source: [12] Cash flow and reconciliation. Net capex shown as a positive outlay; adjusted free cash flow = 48,248 − 11,733.

Funding can arrive before the products. At quarter-end Micron reported US$172bn in remaining performance obligations, with about a quarter expected to become revenue over the following 12 months. This group measure uses committed volumes at minimum pricing. Customers deposited US$13.78bn in the quarter, almost all classified as financing cash flows; the deposits are refundable if minimum purchases are met. Contracts establish demand visibility, cash statements show funding, and product sales establish how much HBM actually sold. [10]

## 07 Outlook: match expansion to delivery evidence

By December 2026, AWS offered commercial HBM4 configurations, and both Micron and SK hynix had reported progress in HBM4 shipments. Higher-density parts were still moving through distinct qualification paths. Micron said its 2027 HBM pricing and volumes were finalized; SK hynix reported long-term contracts covering more than half of total 2027–28 production capacity. The first statement is specific to Micron’s HBM; the second covers SK hynix’s total capacity. A delivery commitment for a particular system still requires qualified parts and a date. [2][3][6][8]

Buyers can track required stacks, available starts and final accepted stacks by specified part each month, and confirm any approved substitute. In the 9,600-stack example, an 85% pass rate leaves 675 stacks unfilled and 95% makes 375 available beyond demand. With the fixed 85% assumption, 795 additional backend slots and 295 additional bases are minimum modeled quantities for the order. Delivery commitments require actual yield across consecutive lots of the same part, reserved customer allocations and appropriate spare capacity.

### Milestones for procurement and expansion
Unit: Milestones, qualified stacks for the same part, or calendar quarters

| Question | Evidence to obtain | Planning consequence |
| --- | --- | --- |
| HBM4 crossover | Supplier crossover; accepted specified part or substitute, customer allocation and delivery date | Crossover prompts verification; raise schedule only after acceptance and confirmed allocation/date |
| 48GB parts or HBM4E | Customer-qualified target part enters volume shipments | Add it to monthly deliverable supply |
| 9,600-stack example | 10,667 slots at 90%; 11,295 slots and bases at 85% | Minimum at fixed 85%: add 795 slots and 295 bases; verify actual pass rate and reservations before commitment |
| Future packaging site | Development and samples, followed by production and deliveries | Count capacity from the relevant lots |

Source: [4][6][8][15] Product and site milestones. The third row is an author scenario; see workbook.

For producers, look for HBM4 crossing its predecessor on the stated measures and for 48GB or HBM4E moving from samples to repeatable deliveries. For buyers, a crossover prompts verification; production plans for the new generation require customer acceptance of the specified part or validated substitute, committed allocation to that customer and delivery dates. Micron plans to invest US$25bn in Marcy, New York, with R&D and a low-volume pilot line in an existing cleanroom by 2028 and the new facility supporting HBM from 2031. If qualification slips while DDR demand holds, uncommitted wafers can remain in standard DRAM. With stack output and qualified demand in place, the expansion budget can follow the bottleneck. [6][8][15]

## Scope and assumptions

The report covers accelerator HBM in commercial AI servers and advanced DRAM sharing wafer capacity, with evidence through December 2026. Capacity and bandwidth follow vendor specifications; decimal GB and TB are distinguished from host memory quoted in TiB. The scenarios cover one part in a single period and use replaceable assumptions on inputs, throughput and yield.

## Sources

[1] NVIDIA. [HGX AI Factory: Components](https://docs.nvidia.com/reference-architectures/hgx-ai-factory/components). 2026-12-24（查阅 / accessed）. Tables 1–2: SXM memory and bandwidth; eight-GPU B300 node..

[2] Amazon Web Services. [Amazon EC2 P7 instance specifications](https://aws.amazon.com/ec2/instance-types/p7/). 2026-12-24（查阅 / accessed）. Product details and specifications: eight-GPU P7-Rubin, 72-GPU P7-VeraRubin and host memory..

[3] Amazon Web Services. [General availability of P7-VeraRubin and P7-Rubin](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/). 2026-12-01. Opening announcement and the eight- and 72-GPU configurations..

[4] Micron. [Volume production of HBM4, SOCAMM2 and Gen6 SSD](https://investors.micron.com/news/press-release/2026/Micron-in-High-Volume-Production-of-HBM4-Designed-for-NVIDIA-Vera-Rubin-PCIe-Gen6-SSD-and-SOCAMM2-03-16-2026/default.aspx). 2026-03-16. First three paragraphs and footnotes 1, 5 and 6: volume 36GB part and 48GB samples..

[5] SK hynix. [Volume production of 12-layer HBM3E](https://news.skhynix.com/en/sk-hynix-begins-volume-production-of-the-world-first-12-layer-hbm3e/). 2024-09-26. Paragraphs on 3GB dies, thinning and warpage control..

[6] Micron. [Fiscal Q1 2027 earnings call: prepared remarks](https://s25.q4cdn.com/621799436/files/doc_financials/2027/q1/Q1FY27-Prepared-Remarks.pdf). 2026-12-17. Technology and product leadership; Data center; Manufacturing expansions; DRAM..

[7] Advantest. [Technical briefing Q&A: testing HBM](https://www.advantest.com/document/en/investors/ir-library/briefing/E_IR_Tech_Briefing_231129_QA.pdf). 2023-11-29. PDF p. 2, wafer testing before and after stacking..

[8] SK hynix. [Third-quarter 2026 financial results](https://news.skhynix.com/en/q3-2026-business-results/). 2026-10-28. Product results; expected HBM4/HBM3E crossover; long-term agreements..

[9] Samsung Electronics. [Memory product milestones and roadmap at FMS 2026](https://news.samsung.com/global/samsung-unveils-next-gen-3d-memory-vision-at-fms-2026-charting-the-future-of-ai-infrastructure). 2026-08-05. HBM technology section: February volume production, May HBM4E sampling..

[10] Micron / SEC. [Form 10-Q for the quarter ended December 3, 2026](https://www.sec.gov/Archives/edgar/data/723125/000072312526000044/mu-20261203.htm). 2026-12-18. Note 13 on contract liabilities and remaining obligations; segment information; MD&A on revenue and cash flows..

[11] Micron. [Fiscal Q4 2025 earnings call: prepared remarks](https://micron.gcs-web.com/static-files/5ea95475-639b-4cfc-91fd-b9b4a2bb5e63). 2025-09-23. PDF p. 4: HBM product revenue of nearly US$2bn for the quarter..

[12] Micron. [Results for the first quarter of fiscal 2027](https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/). 2026-12-17. Cash flow statement and GAAP-to-non-GAAP reconciliation of net capex and adjusted free cash flow..

[13] Samsung Electronics. [Third-quarter 2026 financial results](https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results). 2026-10-29. Foundry Business: growth in HBM base-die sales..

[14] SK hynix. [Shipment of 12-layer HBM4E samples](https://news.skhynix.com/en/sk-hynix-ships-samples-of-12-layer-next-gen-hbm4e-2/). 2026-06-18. Product details: 48GB in a 12-layer stack; samples shipped to major customers..

[15] Micron. [Planned investment in the Marcy advanced packaging site](https://investors.micron.com/news/press-release/2026/Micron-to-Invest-25-Billion-in-Marcy-New-York-for-its-First-U-S--Advanced-Packaging-Site-for-High-Bandwidth-Memory/). 2026-12-17. Highlights and opening paragraphs: planned US$25bn investment, pilot line by 2028 and HBM production support from 2031..

## Image credit

AMD Fiji graphics processor with an early generation of HBM stacks, photographed in 2015.. [C. Spille/pcgameshardware.de](https://commons.wikimedia.org/wiki/File:AMD_Fiji_GPU_package_with_GPU,_HBM_memory_and_interposer.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Scaled proportionally for print; the original image licence applies.
