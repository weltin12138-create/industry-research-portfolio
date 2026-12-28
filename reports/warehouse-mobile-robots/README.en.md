# The Economics of Warehouse Mobile Robots: Picking Throughput, Fleet Utilisation and Payback

Author: Weltin Shao
Keywords: Warehouse mobile robots; Goods-to-person picking; Order-line throughput; Fleet utilisation; Warehouse management systems; Investment payback
Data as of December 2026

[中文](README.md) · [Download PDF](../../output/warehouse-mobile-robots-report-en.pdf) · [Main model workbook](../../output/warehouse-mobile-robots-model.xlsx) · [Supplemental calculations (Decision sheet)](../../output/warehouse-mobile-robots-supplement-r2.xlsx)

## 01 What the robot moves determines what to measure

One grocery order can contain canned food a cart can retrieve and fruit a person still needs to select. At Walmart’s Salem store in 2020, autonomous carts retrieved ambient, chilled and frozen goods; employees checked, bagged and handed over the orders. DHL’s Bornem warehouse in Belgium had a different job: automated forklifts moved the base load of Unilever pallets, with manual forklifts available for peaks. [1][2]

### Three workflows, three points of measurement
Unit: As indicated

| Workflow | Handoff | Primary measure |
| --- | --- | --- |
| Assisted picking | Person picks; robot carries the tote | Correct lines per paid labour-hour |
| Goods to person | Robot presents a tote or rack; person picks | Lines passed to packing per peak hour |
| Pallet movement | Vehicle moves pallets; people handle overflow | On-time pallet moves per shift |

Source: [1][2][3][5]; acceptance measures proposed by the author.

Autonomous mobile robot (AMR) and automated guided vehicle (AGV) describe vehicles. Goods to person describes a workflow: stock travels to a fixed station. [11] The Salem site was buying less walking and searching. Bornem was buying predictable pallet movements. One order may have several lines; one line may contain several units. Pallets do not translate into lines without an order profile. Build the baseline from order details and shift records, separating work the proposed system can actually handle.

At the illustrative site, 36 robots could supply 648 lines per hour, but packing can receive only 600. More robots cannot raise the handoff rate. The separate financial test is a 4.46-year payback on RMB1.8m if 75% of released hours reduce cash spending. Peak handoff records test capacity; rosters and agency invoices test the cash case.

## 02 What the published throughput figures actually measure

In Venlo, the Guess deployment has 127 robots, eight goods-to-person stations and 200 metres of conveyor. GXO and Exotec jointly report 40,000–70,000 pieces processed per day and peak capability of up to 2,200 order lines an hour. Fleet size describes the installation, daily pieces describe physical volume and peak lines describe a short capacity window. Reconciling the last two requires units per line, hours operated and the order mix. [3]

### Comparing installed capacity, peak claims and cumulative activity
Unit: Site-specific

| Project and source | Reported measure | What it establishes |
| --- | --- | --- |
| Guess / GXO + Exotec [3] | 127 robots; 8 stations; up to 2,200 lines/h at peak | Deployment and partner-reported peak capability |
| Decathlon / Exotec [4] | Typically 150–200 robots, 7–13 stations; 3,000–4,000 lines/h | Vendor’s typical installation and design capacity |
| DHL / Locus [5] | 500m network picks; final 100m in 154 days | Cumulative scale of use across the network |

Source: [3] Joint Venlo release; [4] supplier description; [5] partner milestone announcement.

Exotec’s 3,000–4,000 lines an hour for Decathlon is a typical design capacity in a seven-warehouse European programme. DHL and Locus, by contrast, report 500 million cumulative network picks, the last 100 million taking 154 days. One figure helps a buyer question a proposed design; the other demonstrates repeated use. Neither sets the acceptance target for another site. [4][5]

## 03 Finding the bottleneck across the fleet, stations and packing

A goods-to-person cycle includes retrieval, transport and time waiting at the station. A queueing study by Lamballais and colleagues found that station location affects maximum throughput. [6] Time a representative mission from assignment through return, counting waits within that cycle once. Log charging, breakdowns and idle time between missions separately.

Consider 36 robots, available for 90% of scheduled time and picking for 80% of available time. Their product, 72%, is the share of scheduled robot-hours spent in pick cycles, including in-cycle waits; it is not time spent dispatching finished goods. At six minutes and 2.5 lines per cycle, fleet supply is 36 × 0.90 × 0.80 × (60 ÷ 6) × 2.5 = 648 lines/h. Four stations at 180 lines each can handle 720; packing receives only 600. Starting with no backlog, releases of 650 lines/h for two hours leave 100 lines waiting for packing handoff.

### Illustrative site: packing becomes binding at 600 lines per hour
Unit: Order lines per hour

![Illustrative site: packing becomes binding at 600 lines per hour](assets/reviewed-exhibit-01.en.svg)

Source: Author’s scenario; full assumptions in the Capacity worksheet.

Increasing the fleet from 36 to 45 leaves the handoff cap at 600 lines/h. Raising packing capacity alone to 720 lifts handoffs to 648; the fleet becomes binding and peak demand of 650 remains two lines short per hour. An eight-minute rather than six-minute cycle cuts the initial configuration to 486 handoffs/h. Measure both the queue before packing and waits inside the robot mission.

### How the same site responds to four changes
Unit: Lines per hour; one change at a time

| Change from base | Fleet supply | Handoff cap |
| --- | --- | --- |
| 30 robots only | 540 | 540 |
| 45 robots only | 810 | 600 |
| Packing raised to 720/h | 648 | 648 |
| Cycle extended to 8 min | 486 | 486 |

Source: Author’s scenario; completions are the minimum of fleet, stations, packing and released demand.

## 04 Warehouse-system integration and peak acceptance

In April 2026 DHL reported that bespoke integrations with its warehouse management systems (WMS) had typically taken six to eight weeks. A common integration layer allowed a proven connection to be replicated in as little as three hours; the platform was then live at 30 warehouses. [7] Replicating a connection is a much narrower task than slotting goods, training operators and ramping up the whole site.

### Three acceptance tests and the records to retain
Unit: By test scenario

| Test | Evidence | Acceptance basis |
| --- | --- | --- |
| Peak wave | Matched line ID at release, pick, packing receipt/completion and carrier handover | Accepted lines handed to carrier on time; lines outstanding at cutoff |
| Short pick or cancellation | Line status, stock adjustment and operator log | Physical reconciliation; no lost or duplicate shipment |
| Part of fleet unavailable | Time affected, recovery and manual fallback log | Peak service and recovery deadline both met |

Source: [7] provides integration context; tests and acceptance evidence are the author’s proposals.

Link release, pick confirmation, packing receipt and packing completion to the same line identifier; on-time shipment also requires the carrier handover timestamp. A receipt scan proves only arrival at packing. For a shortage or interrupted task, reconcile the line status to prevent missed or duplicate shipment. Replay the latest peak-season mix and reconcile backlog and inventory.

With one hour left after the peak, assume the same order mix, no further downtime and a 600-line/h handoff capacity. Clearing the existing 100-line backlog allows at most 600 − 100 = 500 new releases that hour. Any excess leaves a backlog of new releases minus 500, floored at zero. This tests clearance to packing, not departure of the last truck; also test time to finish packing and hand over to the carrier. Use actual release logs, not the coincidentally equal annual average of 500 lines/h.

## 05 From shorter walks to cash savings

Exotec reports that a picker at Decathlon’s Northampton warehouse went from walking ten kilometres per day to one. [4] Shorter walks can free time for other work. They reduce cash spending only if agency hours, overtime or a planned additional shift genuinely disappear. An employee reassigned to stocktaking is still on the payroll.

### Only part of released labour time becomes cash
Unit: RMB 10,000 per year

![Only part of released labour time becomes cash](assets/reviewed-exhibit-02.en.svg)

Source: Author’s scenario; operating cost is shown as a positive outlay. Net saving is 52.36 less 12.00.

Assume 1.2 million eligible lines per year. Across the same picking and transport labour pool, the manual process completes 55 lines per paid hour and the automated operation 110. That frees about 10,909 hours annually. At a fully avoidable RMB64 per hour and 75% cash realisation, the annual labour saving is RMB523,636. Subtracting RMB120,000 of additional operating cost leaves RMB403,636.

The illustrative RMB1.8m investment comprises RMB1.20m for robots and charging, RMB0.35m for stations and ancillary equipment, and RMB0.25m for integration and training. Simple payback from stable operation is 4.46 years. If the customer commits volume for only three years, RMB589,091 remains unrecovered at expiry. Relocation costs and renewal responsibilities therefore belong in the contract.

## 06 The volume and staffing conditions for a five-year payback

The site works 300 eight-hour days. Its 1.2m eligible lines average 500 per hour, below the 600-line steady-state limit, yet the peak example still creates a queue. A viable project needs both timely peak fulfilment and enough yearly volume. At 900,000 lines and the same 75% cash realisation, payback lengthens from 4.46 to 6.60 years. At an eight-minute cycle, otherwise unchanged, annual handoff capacity falls to 486 × 300 × 8 = 1,166,400 lines, leaving 33,600 of the 1.20m eligible lines outside the original schedule. Counting only the attainable volume, with the original productivity and 75% cash realisation, gives payback of about 4.63 years before any extra overflow service cost. Serve the remaining 33,600 by separate manual capacity, overtime or expansion; do not credit them to the original configuration. See the accompanying supplemental workbook.

### Payback by eligible volume and share of hours monetised
Unit: Years; columns show cash realisation

| Eligible lines per year | 50% | 75% | 100% |
| --- | --- | --- | --- |
| 0.90m | 12.69 | 6.6 | 4.46 |
| 1.20m | 7.86 | 4.46 | 3.11 |
| 1.32m | 6.82 | 3.95 | 2.78 |

Source: Author’s scenario; pay rate, labour productivity, capital cost and annual operating cost held constant.

Recovering RMB1.8m in five years requires at least RMB360,000 in net annual cash savings. Adding RMB120,000 of recurring operating costs raises the required annual reduction in labour spending to RMB480,000. At 1.20m annual lines, at least 68.75% of released hours must reduce spending. If cash realisation is fixed instead at 75%, the site must handle at least 1.10m lines a year. These are two conditional thresholds for the same target, not independent industry benchmarks. Check one against local rosters and cancellable agency spending, the other against orders.

Locus describes the Makro deployment in Spain as 95 permanent robots plus 28 seasonal units. [8] A site with short peaks can lease the marginal fleet rather than own it year-round. Compare service fees, minimum terms, transfers and installation on the same timeline. Locus did not disclose the contract price, so this case provides a fleet design rather than a reported return.

## 07 When the supplier’s orders turn into revenue and cash

Geekplus reported RMB2,384.8m of new orders in H1 2026, including RMB155.7m of subscription-service orders. Group revenue was RMB1,283.9m, gross profit RMB459.9m and net loss RMB176.5m. [10] A new order can be delivered later, while current sales may come from earlier contracts. Dividing sales by new orders does not give an acceptance rate; subtracting one from the other does not measure the change in backlog.

### Geekplus: order intake, reported results and outstanding receivables
Unit: RMB million

| Measure | H1 2026 or June-end | Comparator and period |
| --- | --- | --- |
| New signed orders | 2384.8 | Up 35.5% year on year |
| Of which: subscription orders | 155.7 | Up over 75% year on year |
| Revenue | 1283.9 | 1,024.7 (H1 2025) |
| Gross profit | 459.9 | 359.9 (H1 2025) |
| Net profit (negative = loss) | -176.5 | −48.0 (H1 2025) |
| Net trade and bill receivables | 1113.5 | 958.2 (Dec 2025) |

Source: [10] Geekplus interim results, pp. 1–3 and 24–25; group figures.

The 2025 audit highlights customer acceptance as an important trigger for recognising robotics-solution sales. Note 4 separately classifies RMB3,050.7m of group revenue as recognised at a point in time and RMB120.3m over time. [9] Revenue timing is an accounting classification. It cannot be substituted for the following half-year’s subscription order intake.

At June 2026, net trade and bill receivables were RMB1,113.5m, against RMB958.2m in December 2025. [10] To track cash conversion, follow each contract cohort through installation, customer sign-off, invoicing and overdue balances. The same milestones help a buyer structure its deposit, performance payment and warranty retention.

## 08 Outlook: repeatable deployments and flexible peak capacity

Exotec reports that the seven-site Decathlon programme shares one software codebase and that Ferrières in France has already added 13 robots. DHL separately reports a common integration platform live in 30 warehouses. [4][7] These are different deployments, but they pose the same purchasing question: how much engineering can the next site avoid repeating?

We expect the strongest candidates for expansion to be customers whose sites share order profiles, whose base load supports steady shifts and whose peaks can be covered by leasing or manual overflow. Under those conditions, the next robots extend a proven workflow to more volume. Persistent packing or replenishment queues and short volume commitments weaken the case for fleet expansion.

### Three forward-looking tests
Unit: Indicator-specific

| Proposition | Leading indicator | Signal to revise the view |
| --- | --- | --- |
| Integration can be reused | Time from go-live to acceptance; engineering hours | Comparable sites still need similar cost and time |
| Flexible peak capacity pays | Seasonal fees, overtime avoided, late lines | Long minimum term or unchanged packing queues |
| Repeat orders improve cash flow | Cohort acceptance, renewals and cash received | Orders grow while overdue balances and lead times rise |

Source: [3][4][7][8][10]; indicators and downside conditions are the author’s assessment.

For the operator, late order lines at peak measure the service gap; correct lines per paid hour measure labour productivity; finance-approved changes to rosters or agency spending measure avoidable cash costs. Each record answers a different purchasing question. For the supplier, track comparable projects from installation to acceptance and then to payment. Aggregate shipments or signed orders cannot replace those records.

## Scope and notes

This report covers picking and pallet movements inside civilian warehouses. Site evidence is attributed to its publisher and retains its original unit. An order line is one item entry on an order and can contain several units. The capacity model uses steady-load averages to screen for bottlenecks. Payback uses uniform pre-tax incremental cash flows without discounting; implementation time, financing, taxes, residual value, incremental sales and uncommitted headcount reductions are excluded. The capacity model ends at handoff to packing, not completion of packing or carrier handover; validate dispatch separately.

## Sources

[1] Walmart. [How Walmart’s Alphabot is Helping to Revolutionize Online Grocery Pickup and Delivery](https://corporate.walmart.com/news/2020/01/08/how-walmarts-alphabot-is-helping-to-revolutionize-online-grocery-pickup-and-delivery). 2020-01-08. Retailer account; opening three paragraphs and hand-picking of fresh items.

[2] DHL Group. [Autonomous Rocla Vehicles for Unilever’s Warehouse Operations](https://group.dhl.com/en/media-relations/press-releases/2022/dhl-supply-chain-deploys-first-commercial-fleet-autonomous-rocla-vehicles-logisnext-solutions-unilevers-warehouse-operations-mainland-europe.html). 2022-03-24. Operator release; highlights and base-load / manual overflow discussion.

[3] GXO Logistics / Exotec. [GXO and Exotec Partner to Advance Fashion Fulfillment for Guess](https://gxo.com/de/news_article/gxo-exotec-guess-fashion-fulfillment-netherlands/). 2026-09-17. Joint operator / supplier release; configuration, daily pieces and peak lines.

[4] Exotec. [Decathlon Scales European Logistics with Exotec’s Skyfleet Multi-Site Automation Program](https://www.exotec.com/en-gb/news/decathlon-automates-seven-sites-with-exotec-skyfleet-program/). 2026-03-24. Supplier release; typical configuration, Northampton walking distance and extra robots at Ferrières.

[5] DHL Group / Locus Robotics. [DHL Supply Chain Passes 500 Million Picks Using Locus AMRs](https://group.dhl.com/en/media-relations/press-releases/2024/dhl-supply-chain-passes-unprecedented-500-million-picks-milestone-using-locus-robotics-autonomous-mobile-robots.html). 2024-06-14. Partner disclosure; 18 May 2024 milestone and time for last 100 million picks.

[6] T. Lamballais, D. Roy, M.B.M. de Koster. [Estimating Performance in a Robotic Mobile Fulfillment System](https://pure.eur.nl/en/publications/estimating-performance-in-a-robotic-mobile-fulfillment-system/). 2017-02-01. Original paper, EJOR 256(3), 976–990; abstract and workstation-location result.

[7] DHL. [Robot Integration Platform: One Layer for Many Robots](https://www.dhl.com/global-en/delivered/innovation/so-many-robots-one-simple-integration-layer.html). 2026-04. Operator account; sections ‘From then to now’ and ‘Faster deployments’.

[8] Locus Robotics. [DHL Makro Boosts Productivity 120% with Locus Robots](https://locusrobotics.com/customers/dhl-makro/). 2026-12-24 访问 / accessed. Supplier case study, ‘The Solution’: 95 permanent and 28 seasonal robots.

[9] Geekplus / HKEX. [Beijing Geekplus Technology: Annual Report 2025](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0423/2026042303218.pdf). 2026-04-23. Printed pp. 87–88, 96 and 119: key audit matter, cash flows, Note 4(a).

[10] Geekplus / HKEX. [Interim Results Announcement for the Six Months Ended June 30, 2026](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0828/2026082803684.pdf). 2026-08-28. pp. 1–3, 24–25: comparative results, new signed orders and receivables.

[11] ISO. [ISO 3691-4:2023: Driverless Industrial Trucks and Their Systems](https://www.iso.org/standard/83545.html). 2023-06. Public abstract, opening and examples of driverless vehicles; terminology only.

## Image credit

Photograph of an Amazon warehouse robot by Geni; resized proportionally without cropping.. [Geni](https://commons.wikimedia.org/wiki/File:Amazon_warehouse_robot_2020.JPG) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Scaled proportionally for print; the original image licence applies.
