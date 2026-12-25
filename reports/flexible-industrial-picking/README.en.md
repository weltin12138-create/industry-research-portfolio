# Commercialising Flexible Industrial Picking: From Grasp Success to Cost per Accepted Item

Author: Guanqi Shao
Keywords: Flexible grasping; Bin picking; Line feeding; Exception handling; Accepted throughput; Cost per accepted item
Data cutoff: December 24, 2026

## 01 What happens after a successful grasp

In Berkeley’s Dex-Net 4.0 trials, a robot with two different grippers cleared bins containing up to 25 previously unseen objects. The authors reported reliability above 95% and more than 300 successful picks per hour on average. Moving exactly one object to a receptacle counted as success. Retail orders specify which item; an assembly fixture may also require a particular orientation. Those conditions change how many items the cell actually delivers. [1][3][5]

### Three measures, three denominators
Unit: As indicated

| Measure | Numerator / denominator | What it tells the buyer |
| --- | --- | --- |
| First-transfer success | First transfers / assigned requests | How many avoid a retry? |
| Autonomous accepted rate | Items accepted without manual rework / scheduled hours | How much good output reaches the next process? |
| Cost per accepted item | Cell and recovery costs / all finally accepted items | What does completing the job actually cost? |

Source: Author’s definitions; test and operating contexts from [1][3][5].

The analysis begins when a job and its source tote are available and ends at downstream acceptance. For mixed merchandise, acceptance covers item identity, count and package condition. For line feeding, it covers part variant, orientation and hand-off position. Tote transport vehicles are outside the equipment boundary, but a cell waiting for its next tote still consumes scheduled time.

A purchase decision needs two linked records: who completed each request and to what quality, and how scheduled hours and cash labour expense changed. Linking the records makes it possible to decide whether a second station is worth buying.

## 02 How the downstream task shapes the cell

At BMW’s Dingolfing plant, the infeed cell handles left- and right-hand sheet-metal parts. Liebherr describes a check for a second sheet carried along with the first, and an intermediate buffer that allows a tote exchange without delaying each line cycle. Transfer from source to destination takes just over 20 seconds per part. Three days on site followed a full build and tests at the supplier’s plant. An integration estimate therefore needs both off-site and on-site hours. [3]

On a Chinese car-seat assembly line, Scape reports that its partner installed two arms to handle four part sizes: one removes the part, the other orients it, turns it if needed and feeds the line. At Zalando the problem is different: the base and loose lid of a shoebox must stay together before scanning and sorter induction. Both are flexible picking, but production varies by part specification while retail also varies with daily order mix and packaging condition. [4][5]

### What counts as hand-off at three sites
Unit: Site-specific

| Site | Required hand-off | What to verify |
| --- | --- | --- |
| BMW, Germany | Feed one sheet; alternate left/right | Double feeds and minutes of line starvation |
| Seat assembly, China | Four sizes; turn as needed | Measure orientation and changeover by size |
| Zalando, Europe | Pick, scan and induct each item | Lid retention and item-to-sorter match |

Source: [3] Liebherr; [4] Scape; [5] Zalando. Verification items proposed by the author.

For a factory, the useful starting point is units produced between changeovers. For a retailer it is the number of order lines actually contributed by supported SKUs. A technically successful test on an item ordered only a few times a year does little to pay for a cell.

## 03 Different errors need different responses

Eppner and colleagues repeated a shelf-picking challenge in ten runs using the 2015 competition layouts. Out of 120 attempts, 85 retrieved the target item. The robot did retrieve something 95 times, but ten of those objects were wrong. A counter triggered only by an object leaving the shelf would report 79.2% instead of 70.8% correct retrievals. This is a historical competition retest used to illustrate a measurement choice, not a reliability estimate for industrial stations today. [2]

### Where the 35 failed attempts occurred
Unit: Attempts; 120 attempts in total

| Cause of failure | Count |
| --- | --- |
| Recognition error | 13 |
| Bulky item stuck | 9 |
| Imprecise pick on small item | 9 |
| Object displaced on approach | 2 |
| Suction failed on mesh cup | 2 |

Source: [2] Section 4, Table 1. Five categories total 35; the remaining 85 were correct.

A production log also needs to distinguish a genuinely empty tote from a missed or unreachable item. Pickit’s documentation separates a non-empty region with no target detection, possible tool collisions and targets beyond reach. Counting them all as empty bins can hide residual stock. For soft bags or transparent items, NIST’s perception categories provide a basis for separate tests that distinguish a missed detection from loss of grip or incorrect placement. [10][13]

An exception record should retain the job ID, initial fault, retry outcome, waiting time and person who resolved it. A remote confirmation and an on-site worker repositioning a part use different resources. The cell may meanwhile keep running on another bin. Start and end times distinguish labour effort from time that the cell was actually blocked.

## 04 Putting retries, rework and changeovers back on the clock

The illustrative model begins with 1,000 eligible single-item requests assigned to one station. Assume 900 first transfers succeed and each of the remaining 100 gets one retry, of which 60 succeed. The retry rate uses those 100 failures as its denominator; persistent occlusion or a packaging fault makes first-pass reliability a poor substitute. Of 960 transfers, 24 fail hand-off inspection, leaving 936 accepted without manual work. Another 40 requests need a manual pick. The two exception queues are disjoint.

### How 1,000 assigned requests reach acceptance
Unit: Items; illustrative scenario

| Event | Calculation | Result |
| --- | --- | --- |
| First transfer | 1,000 × 90% | 900 |
| Recovered by retry | 100 × 60% | 60 |
| Rejected at hand-off | 960 × 2.5% | 24 |
| Autonomously accepted | 960 − 24 | 936 |
| Manual pick or rework | 40 not transferred + 24 rejected | 64 |

Source: Author’s scenario; see Flow in the workbook.

Assume an attempt averages nine seconds for localisation, motion, release and result checking or failure return. The 1,100 attempts take 165 minutes. Changeovers, maintenance, flow delays and blocked hand-offs account for another 45. The cell therefore delivers 267.4 accepted items per scheduled hour with work available, versus a theoretical 400 attempts from the nine-second cycle. Another 12 minutes of changeover brings the rate down to 253.0 with the same output. Maintenance depends on conditions: the Robotiq manual for this gripper lists monthly cleaning in normal conditions and daily cleaning in dirty conditions. Record the actual lost time on each shift. [11]

### Where station time goes
Unit: Minutes per 1,000 assigned requests

| Station state | Minutes |
| --- | --- |
| Attempts including retries | 165 |
| Changeover and first-piece check | 12 |
| Maintenance | 8 |
| Supply or downstream wait | 15 |
| Blocked hand-offs to operator | 10 |

Source: Author’s scenario. The five mutually exclusive states total 210 minutes.

Exception capacity is part of throughput. At 1.5 labour minutes for each of 40 manual picks and three minutes for each of 24 reworks, the batch needs 132 person-minutes: 2.2 hours of recovery work for every 3.5 cell-hours. A single person covering two identical cells would be at 126% average load before other duties. Backlogs would invalidate the throughput estimate. Measure peak queues and time to attendance before sharing that role across stations.

## 05 From a working pilot to repeat deployment

In March 2026 Zalando said it had deployed the first ten units and decided to expand gradually to up to 50. Its May results separately reported about two million automated picks per month across the European network. The former is evidence of buyer commitment; the latter records operating volume. The release did not allocate the picks by machine or disclose hours and rework. Dividing the monthly total by the first ten units would not produce a valid station rate. [5][6]

Ocado’s FY2025 results reported on-grid robotic picking at ten customer fulfilment centres and about half of volume picked robotically at its most advanced site. The H1 FY2026 count rose to 14 centres. A December company article reported more than 600 picking arms across the network. Site coverage, penetration within one site and network arm count measure different things. They establish use at multiple locations, not profit per arm. [7][8][9]

### Four different commercial signals
Unit: As disclosed

| Reporter and period | Metric | What it establishes |
| --- | --- | --- |
| Zalando, Mar 2026 | First 10 deployed; up to 50 planned | Installed versus planned |
| Zalando, May 2026 release | About 2m picks/month | European network output |
| Ocado, FY25 → H1 FY26 | 10 → 14 centres | Sites with robotic pick |
| Ocado, Dec 2026 | More than 600 arms | Picking arms in the network |

Source: [5][6] Zalando; [7][8][9] Ocado.

For a supplier seeking growth capital, request the second site’s delivery record. Did it reuse the first site’s process, require fewer custom-engineering hours, pass customer acceptance and generate a payment? Expansion ceilings belong in a pipeline. Accepted installations and their cash receipts belong in a separate record.

## 06 Cost per accepted item and the payback threshold

Assume CNY 600,000 in installed capital expenditure, CNY 36,000 a year in software and service, and another CNY 36,000 for fixed on-site coverage and routine work. The cell is scheduled for 3,000 hours and receives 600,000 eligible requests. At the batch rate above it needs 2,100 loaded hours. It delivers 561,600 items autonomously; manual picking or rework completes the other 38,400. Including idle time, the full-year rate is 187.2 autonomously accepted items per scheduled hour, below the 267.4 per loaded hour.

The all-manual baseline assumes 60 accepted items per labour hour at CNY 48/hour, or CNY 0.80 per item. Per request the hybrid process consumes CNY 0.06 in energy and consumables, CNY 0.1056 in manual picking and rework, and CNY 0.048 in rework materials: CNY 0.2136 in total. Fixed costs bring operating cash cost to CNY 0.3336; allocating the investment over five years brings full cost to CNY 0.5336 per accepted item. The denominator includes manual completions and assumes all are ultimately accepted. Recalculate on actual accepted output if they are not.

### The effect of annual volume on cost and payback
Unit: Requests/year; CNY/item, CNY 10,000/year; years

| Annual requests | Full cost/item | Annual savings | Payback |
| --- | --- | --- | --- |
| 300,000 | 0.8536 | 10.392 | 5.77 |
| 450,000 | 0.6403 | 19.188 | 3.13 |
| 600,000 | 0.5336 | 27.984 | 2.14 |
| 800,000 | 0.4536 | 39.712 | 1.51 |

Source: Author’s scenario: manual cost CNY 0.80/item, 100% cash realisation; savings shown in CNY 10,000 per year.

If all baseline labour spending can be removed or avoided, the cell saves CNY 279,840 annually and has a simple payback of 2.14 years. Three-year payback requires at least 463,848 eligible requests each year. If finance can substantiate cash savings on only 75% of baseline labour, payback at 600,000 requests stretches to 3.75 years, and the three-year threshold rises to 703,934. Peak agency labour and overtime that can actually be avoided may matter more than trimming another second from the nominal cycle.

### Cashable labour savings determine payback
Unit: Years; 600,000 eligible requests/year

| Share of baseline labour avoided | Payback |
| --- | --- |
| 100% | 2.14 |
| 75% | 3.75 |
| 50% | 15.06 |

Source: Author’s scenario; 15.06 years is an extrapolation beyond the assumed five-year useful life.

## 07 Buying, subscribing or paying for accepted output

Nomagic describes two structures: monthly leasing of hardware and software with parts, maintenance, upgrades and remote operations, or client-owned hardware with continuing software and service fees. Either may still require people on site. Contracts should assign replenishment, resets, packaging damage and quarantine checks, and specify response times for each party. [12]

At 600,000 requests, suppose a lease replaces the entire capital investment and CNY 36,000 annual service cost, with identical on-site expenses. Over three years, ignoring any terminal resale proceeds, equal cash outlay corresponds to about CNY 19,667 per month. Over five years it falls to CNY 13,000. The intended holding period can change the choice even at identical output.

### Like-for-like prices for equivalent service
Unit: CNY; steady-state illustration

| Comparison basis | Calculation | Equal-outlay price |
| --- | --- | --- |
| Three-year monthly lease | (600,000 ÷ 3 + 36,000) ÷ 12 | 19,667/month |
| Five-year monthly lease | (600,000 ÷ 5 + 36,000) ÷ 12 | 13,000/month |
| Three-year output fee | 236,000 ÷ 561,600 | 0.4202/accepted autonomous item |

Source: Author’s scenario, not a supplier quotation. Contract structures: [12].

If the parties negotiate an output fee instead, dividing the annualised three-year hardware-and-service outlay by 561,600 autonomously accepted items gives a comparison price of about CNY 0.42 per billed item. Charging per attempt could bill the same order twice. Billing only accepted hand-offs, with credits for later-confirmed errors or damage, gives the vendor, warehouse and finance team the same unit of account.

## 08 Outlook: when to authorise the next station

Multi-site use and buyer expansion decisions are already visible in retail and industrial feeding. The best candidate to replicate has stable eligible demand, distinguishable error causes and spare recovery capacity. A station with frequent new SKUs and sparse orders is more likely to need a manual lane. A packaging redesign should trigger batch-level requalification rather than automatic carryover of past results. [3][5][6][8][10]

In the 600,000-request scenario, at least 83.37% of baseline labour must translate into cash savings to meet three-year payback. A two-week pilot cannot establish that annual figure on its own. Check comparable prior periods, peak and off-peak rosters, and agency contracts. The strongest evidence for expansion would be a second station that needs fewer engineering hours yet maintains accepted output on the original shift plan and reduces actual spending.

### Four records to obtain before the next purchase
Unit: Project-specific

| Record | Decision it supports |
| --- | --- |
| 12 months of eligible demand | Replay the order mix by month; the base threshold is 463,848/year. |
| Full-shift hand-off and exception logs | Check accepted output, peak queues and actual operator coverage. |
| Finance-approved roster and payroll | At 600,000 requests, verify at least 83.37% cash realisation. |
| Second-site delivery and receipts | Verify engineering hours, signed acceptance and cash received before expanding. |

Source: Author’s decision tests, based on the scenario and disclosures [3][5][6].

## Scope and assumptions

The unit of analysis is civilian item transfer from a bin to a downstream process at a fixed station. Test results, purchaser disclosures and supplier accounts retain their own scope and date. Illustrative economics are in CNY before tax for a steady-state year, with no residual value or financing cost. Major plant works, large conveyors, ramp losses and common downstream costs are excluded. Compare alternatives at equal service quality; charge any additional central logistics system to the project.

## Sources

[1] J. Mahler et al. / UC Berkeley. [Learning ambidextrous robot grasping policies](https://berkeleyautomation.github.io/dex-net/). 2019-01-16. Dex-Net 4.0; paper abstract and task definition, Science Robotics 4(26), eaau4984, DOI 10.1126/scirobotics.aau4984.

[2] C. Eppner et al. / IJCAI. [Lessons from the Amazon Picking Challenge: Four Aspects of Building Robotic Systems](https://ijcai.org/proceedings/2017/676). 2017. Sections 2 and 4, Table 1: outcome and error categories for 120 attempts.

[3] Liebherr-Verzahntechnik. [Random bin picking for feeding car body parts at BMW Group](https://www.liebherr.com/en-gb/gear-technology-and-automation-systems/information-service/customer-magazine/evotion-22/bmw/bmw-4643196). Evotion / 2022 edition. Design challenges; Automated parts feeding; Advantages of automation; Installation in record time.

[4] Scape Technologies. [Slide Assembly Line for Car Seat Manufacturer](https://scapetechnologies.com/news/new-case-slide-assembly-line-car-seat-manufacturer). 2022-12-12. Case description and The solution; customer not named.

[5] Zalando SE. [Zalando to install up to 50 AI-powered Nomagic robots in its European fulfilment centres](https://corporate.zalando.com/en/technology/zalando-install-50-ai-powered-nomagic-robots-its-european-fulfilment-centres). 2026-03-19. Enhancing the customer & employee experience; Solving the shoebox challenge; A pan-European roll-out.

[6] Zalando SE. [Zalando delivers strong Q1 as artificial intelligence and ABOUT YOU integration drive growth and efficiencies](https://corporate.zalando.com/en/financials/zalando-q1-2026-results). 2026-05-06. Logistics paragraph under Significant AI advances.

[7] Ocado Group plc. [Full Year Results 2025](https://www.ocadogroup.com/investors/results-and-presentations/ocado-group-full-year-results-2025). FY2025. Operational and strategic progress, Re:Imagined rollout.

[8] Ocado Group plc. [Half Year Results 2026](https://www.ocadogroup.com/investors/results-and-presentations/half-year-results-2026). H1 FY2026. Operational and strategic progress, Re:Imagined rollout; 26 weeks ended May 31, 2026.

[9] Ocado Group plc. [Store based automation, turning stores into fulfilment capacity](https://www.ocadogroup.com/newsroom/stories/store-based-automation-turning-stores-into-fulfilment-capacity). 2026-12-01. Opening network description and On-Grid Robotic Pick arm count.

[10] Pickit. [How to check why picking stopped?](https://docs.pickit3d.com/en/3.4/optimize-your-application/robot-programming/faq-why-picking-stopped.html). 2026-12-24（查阅 / accessed）. Release 3.4: stop conditions and snapshots for non-empty regions.

[11] Robotiq. [EPick Vacuum Gripper Instruction Manual, e-Series](https://blog.robotiq.com/hubfs/support-files/EPick_Instruction_Manual_e-Series_PDF_20210709.pdf#page=89). 2021-07-09. Section 7.1, pp. 89–90, Table 7-2: cleaning interval, filter and suction-cup wear.

[12] Nomagic. [Partner with Nomagic](https://nomagic.ai/partners/). 2026-12-24 (accessed). Robot as a Service (RaaS) and CAPEX and SaaS sections.

[13] NIST. [Perception Performance of Robotic Systems](https://www.nist.gov/programs-projects/perception-performance-robotic-systems). 2026-12-24 (accessed). Research Plan: bin picking, lighting, surface features and atypical parts.

## Image credit

“Robot arm picks up cylindrical objects in a factory setting,” photographed in May 2026. This fixed-station handling scene is illustrative and is not one of the case sites.. [Nenad Stojković (Shixart1985)](https://commons.wikimedia.org/wiki/File:Robot_arm_picks_up_cylindrical_objects_in_a_factory_setting.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/).
Scaled proportionally for print; the original image licence applies.
