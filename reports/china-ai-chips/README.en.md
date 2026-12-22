# China’s AI Chips and Accelerators / Underwriting deployment, customer acceptance and cash recovery

[中文](README.md)  |  **English**

Guanqi Shao   /   Semiconductor research   /   Data as of 1 December 2026

[中文 PDF](https://github.com/weltin12138-create/industry-research-portfolio/raw/main/output/china-ai-chips-report-zh.pdf) · [English PDF](https://github.com/weltin12138-create/industry-research-portfolio/raw/main/output/china-ai-chips-report-en.pdf) · [Excel](https://github.com/weltin12138-create/industry-research-portfolio/raw/main/output/china_ai_chips_company_comparison.xlsx) · [Source log](source_log.csv) · [Company profiles](company_comparison.csv)

<a name="section-2"></a><a name="user-content-section-2"></a>

## 01　Summary / Prioritise teams that can repeat the first deployment

**Growth funds should prioritise inference and edge projects that reuse a software release and collect follow-on payments. A training platform also needs funding for its next tape-out and proof of cluster delivery.**

### New accounts set the starting point for renewals

Four new customers among Cambricon’s top five generated about 69.6% of annual sales. Build the next year from their installed equipment, accepted deliveries and second orders.

### Product mix changes the valuation base

Horizon Robotics reported 34.5% gross margin on automotive products and 94.5% on licensing and services. Separate third-party hardware, licensing and implementation before testing whether recurring gross profit can fund engineering.

### Financing and liquidity follow different clocks

Biren raised about HK$6.20bn net and earmarked 85% for R&D. Existing shareholders still needed saleable shares, trading depth and an execution window to realise proceeds.

[Market scope](#user-content-section-3) · [Competition](#user-content-section-4) · [Global peers](#user-content-section-5) · [China peers](#user-content-section-6) · [Customer cohorts](#user-content-section-7) · [Cash conversion](#user-content-section-8) · [Revenue mix](#user-content-section-9) · [Delivery model](#user-content-section-10) · [Unit economics](#user-content-section-11) · [Diligence](#user-content-section-12) · [Exit precedent](#user-content-section-13) · [Return threshold](#user-content-section-14) · [Decision rules](#user-content-section-15)

*Sources and notes  [[1]](#user-content-ref-1) [[9]](#user-content-ref-9) [[11]](#user-content-ref-11) Cambricon p. 30, Horizon pp. 11–12 and Biren p. 44. Priorities reflect the author’s judgement.*

<a name="section-3"></a><a name="user-content-section-3"></a>

## 02　Market scope / Identify the share of customer spend a vendor can earn

**A compute budget covers silicon, servers, networking and infrastructure. Establish the contractual seller and unit of sale before removing duplicated layers of spending.**

**Exhibit 01    Four purchasing models and revenue boundaries**

| Customer | Counting unit | Commercial signal | Avoid double counting |
| --- | --- | --- | --- |
| Training cluster | Accepted cards or servers | Cluster acceptance and expansion order | Cards inside system price |
| Inference service | Instances meeting latency targets | Paid usage and renewal | Service billings and chip sales |
| Device or module | Installed units | Sell-through and channel stock | Module and silicon value |
| OEM or Tier 1 | Vehicles and trim fit rate | Production and settlement records | Nominations and actual sales |

### What public disclosures can establish

The China sample comprises 12 businesses with 11 sets of consolidated financials. Hygon sold CPUs alongside DCUs, while Fudan Microelectronics served several markets. Adding the groups would include unrelated silicon and omit undisclosed activities.

Cambricon cited an IDC forecast of 1,117.4 EFLOPS of Chinese AI compute in 2027 at FP16. Estimating purchases requires a separate installed-base and throughput analysis.

> Start cloud estimates with accepted units running a specified model version. For devices and vehicles, work from shipments, fit rates and chip prices.

*Sources and notes  [[1]](#user-content-ref-1) [[2]](#user-content-ref-2) [[5]](#user-content-ref-5) [[6]](#user-content-ref-6) [[7]](#user-content-ref-7) [[8]](#user-content-ref-8) [[9]](#user-content-ref-9) [[10]](#user-content-ref-10) [[11]](#user-content-ref-11) [[12]](#user-content-ref-12) IDC forecast via Cambricon p. 15. The sample does not establish market shares.*

<a name="section-4"></a><a name="user-content-section-4"></a>

## 03　Competition / Compare systems under the same workload

**Training customers pay for completion within a deadline. Inference customers pay for output within a latency constraint. Replicate production conditions in the test design.**

**Exhibit 02    Dependencies from design to deployment**

| Layer | Constraint | Evidence | Deal impact |
| --- | --- | --- | --- |
| Design | IP and tool compatibility | Licence scope and renewal | Roadmap restrictions |
| Production | Yield, memory and packaging | Lot records and delivery dates | Deposits and inventory |
| Interconnect | Scaling and recovery | Scaling curve and outage log | Acceptance risk |
| Software | Fallback and porting | Code differences and labour | Repeat project costs |
| Operations | Stability after updates | Tickets and rollbacks | Service obligations |

### Use different tests for training and inference

Hold model, precision and dataset constant for training. Record time to convergence and rerun cost. For inference, fix context length and concurrency, then measure 99th-percentile latency and compliant output under peak and off-peak load.

> If the next buyer still needs major operators rewritten, include the engineering team in delivery costs and revise scale assumptions.

*Sources and notes  [[2]](#user-content-ref-2) [[11]](#user-content-ref-11) [[12]](#user-content-ref-12) [[13]](#user-content-ref-13) [[14]](#user-content-ref-14) [[15]](#user-content-ref-15) [[16]](#user-content-ref-16) [[17]](#user-content-ref-17) [[18]](#user-content-ref-18) Company platform descriptions. The tests are proposed procedures, not reported benchmark results.*

<a name="section-5"></a><a name="user-content-section-5"></a>

## 04　Global peers / Platform, custom silicon and IP earn different margins

**The reference companies represent compute platforms, custom silicon and design tools. Establish who bears fabrication, inventory and deployment obligations before comparing margins.**

**Exhibit 03    Global consolidated metrics by fiscal year-end**

| Company | FY end | Growth | Gross margin | OCF margin |
| --- | --- | --- | --- | --- |
| NVIDIA | 2026-01 | 65.5% | 71.1% | 47.6% |
| AMD | 2025-12 | 34.3% | 49.5% | 22.3% |
| Broadcom | 2025-11 | 23.9% | 67.8% | 43.1% |
| Marvell | 2026-01 | 42.1% | 51.0% | 21.4% |
| Arm | 2026-03 | 22.8% | 97.5% | 31.0% |
| Synopsys | 2025-10 | 15.1% | 77.0% | 21.5% |

### What can be reused?

NVIDIA and AMD serve as GPU software references. Measure the share of customer models running unchanged and inspect regression tests after driver updates. For custom programmes like those at Broadcom and Marvell, review development payments and responsibility for a respin.

### Licensing has a different cost base

Arm’s group margin approached 98%. A licensing business avoids much of the wafer cost that a chip vendor bears. Synopsys is a reference for tool dependence and sustained engineering expenditure.

> Match business model, recognition point and R&D burden. Group margins cannot establish the margin on a single accelerator.

*Sources and notes  [[13]](#user-content-ref-13) [[14]](#user-content-ref-14) [[15]](#user-content-ref-15) [[16]](#user-content-ref-16) [[17]](#user-content-ref-17) [[18]](#user-content-ref-18) Consolidated 10-K and 20-F filings. Reporting periods differ.*

<a name="section-6"></a><a name="user-content-section-6"></a>

## 05　China peers / Growth and cash diverged across eleven companies

**Median revenue growth reached 54.4% in 2025, yet six companies reported operating cash outflows. Payment terms and inventory cycles change the financing requirement for similar growth.**

**Exhibit 04    Chinese listed companies, FY2025 consolidated results, revenue in RMB m**

| Company | Sales | Growth | Gross margin | OCF margin |
| --- | --- | --- | --- | --- |
| Cambricon | 6,497.2 | 453.2% | 55.2% | -7.7% |
| Hygon | 14,376.9 | 56.9% | 57.8% | 14.6% |
| Jingjia Micro | 720.1 | 54.4% | 47.4% | -7.1% |
| Intellifusion | 1,339.3 | 46.0% | 27.5% | 19.8% |
| VeriSilicon | 3,152.4 | 35.8% | 34.2% | -7.0% |
| Fudan Microelectronics | 3,982.3 | 10.9% | 56.2% | 19.7% |
| Rockchip | 4,402.1 | 40.4% | 41.9% | 24.3% |
| Allwinner | 2,838.0 | 24.0% | 32.9% | 10.0% |
| Horizon Robotics | 3,758.3 | 57.7% | 64.5% | -56.0% |
| Black Sesame | 822.3 | 73.4% | 41.0% | -119.8% |
| Biren Technology | 1,034.6 | 207.2% | 53.8% | -206.6% |

### Select comparables by product and contract

Cambricon, Hygon and Biren inform cloud delivery. Separate Jingjia’s graphics exposure and VeriSilicon’s IP services. Rockchip, Allwinner and Intellifusion address edge or enterprise uses. Horizon and Black Sesame illustrate automotive ramps.

Horizon used RMB2.505bn in operations. After interest received and tax paid, net outflow was RMB2.106bn, the basis used here.

> Huawei Ascend is the twelfth domestic reference. Atlas and CANN illustrate integration, while standalone financials were unavailable for the median.

*Sources and notes  [[1]](#user-content-ref-1) [[2]](#user-content-ref-2) [[3]](#user-content-ref-3) [[4]](#user-content-ref-4) [[5]](#user-content-ref-5) [[6]](#user-content-ref-6) [[7]](#user-content-ref-7) [[8]](#user-content-ref-8) [[9]](#user-content-ref-9) [[10]](#user-content-ref-10) [[11]](#user-content-ref-11) [[12]](#user-content-ref-12) Cash margin equals operating cash flow divided by sales. See Horizon p. 146. The Ascend site is used for terminology.*

<a name="section-7"></a><a name="user-content-section-7"></a>

## 06　Customer cohorts / Four new accounts generated nearly 70% of Cambricon sales

**Cambricon’s revenue rose 453.21% to RMB6.50bn in 2025. Its top five customers accounted for 88.66% of sales. Only the third-ranked customer was a long-standing account.**

**Exhibit 05    FY2025 sales by customer group, RMB m**

![Exhibit 05    FY2025 sales by customer group, RMB m](assets/cohort.en.svg)

### Rebuild the base for repeat purchases

The first, second, fourth and fifth customers generated RMB4.52bn together. A 30% decline in their purchases with all other sales flat would remove RMB1.36bn, or 20.9% of annual sales. This stress test assigns no probability to a decline.

### Concentration can reflect deployment scale

Large buyers can support genuine scale. Trace each purchasing entity to the end user, then review acceptance, utilisation and expansion for that cohort. Multiple resellers may still depend on a single budget.

> Ask whether purchases replaced hardware, expanded a cluster or built channel stock. Each implies a different renewal cycle.

*Sources and notes  [[1]](#user-content-ref-1) Cambricon pp. 26 and 30. The long-term account and other sales are derived by subtraction.*

<a name="section-8"></a><a name="user-content-section-8"></a>

## 07　Cash conversion / Inventory absorbed RMB3.30bn as Cambricon turned profitable

**Consolidated profit reached RMB2.06bn while operating cash flow was negative RMB498m. The inventory adjustment exceeded the entire profit-to-cash gap, making purchasing commitments central to diligence.**

**Exhibit 06    FY2025 net income to operating cash flow, RMB m**

![Exhibit 06    FY2025 net income to operating cash flow, RMB m](assets/bridge.en.svg)

### The reason for inventory matters

Early procurement can protect deliveries and convert to cash after acceptance. Obsolete parts or cancellable orders can turn the same cash outlay into a write-down. The cash flow statement alone cannot distinguish the two.

### Link lots to purchase obligations

Sample the largest wafer lots and oldest finished goods. Match them to binding orders, later deliveries and receipts. For unmatched stock, test resale prices, alternative uses and repackaging costs.

> The bridge uses consolidated profit. Attributable income was RMB2.059bn after accounting for minority interests.

*Sources and notes  [[1]](#user-content-ref-1) Cambricon pp. 26 and 186–187. Other items include impairment, depreciation and amortisation.*

<a name="section-9"></a><a name="user-content-section-9"></a>

## 08　Revenue mix / Why volume growth reduced Horizon’s group margin

**Horizon’s gross profit grew 31.7% in 2025 while consolidated margin fell from 77.3% to 64.5%. Automotive product solutions grew from 27.9% to 43.2% of group sales.**

**Exhibit 07    Automotive gross margins by revenue model (%)**

![Exhibit 07    Automotive gross margins by revenue model (%)](assets/mix.en.svg)

**Exhibit 08    Automotive solutions only, RMB m**

| Business | 2024 sales | 2025 sales | 2025 GP | GP added |
| --- | --- | --- | --- | --- |
| Products | 664.2 | 1,622.3 | 559.9 | 251.8 |
| Licensing and services | 1,647.5 | 1,934.9 | 1,829.4 | 312.9 |

### Separate purchased components from proprietary content

Horizon supplied integrated controllers at a small markup on non-core parts and manufacturing. Management reported a 42.5% product margin excluding that effect and also cited pricing. Retain the reported figure alongside any verified adjustment.

Horizon shipped 4.01m Journey hardware units, over 95% through partners. Verify stock and installations with those partners.

> Licensing and services generated about 76.6% of automotive gross profit. Separate upfront fees from ongoing support and per-unit royalties.

*Sources and notes  [[9]](#user-content-ref-9) Horizon PDF pp. 6 and 11–12. The adjusted margin is management’s measure and is excluded from peer comparisons.*

<a name="section-10"></a><a name="user-content-section-10"></a>

## 09　Delivery model / Build the sales case from units that can pass acceptance

**A framework agreement may span years. Restrict demand to current firm orders and cap deliverable volume at the lowest of orders, supply and site installation capacity.**

**Exhibit 09    Illustrative annual inference-card programme, price excluding VAT**

| Driver | Downside | Base | Expansion |
| --- | --- | --- | --- |
| Firm orders (cards) | 5,000 | 8,000 | 12,000 |
| Supply capacity (cards) | 4,000 | 7,000 | 10,000 |
| Installation capacity (cards) | 3,500 | 6,000 | 9,000 |
| In-year acceptance | 60% | 80% | 90% |
| Accepted units | 2,100 | 4,800 | 8,100 |
| Price (RMB 10,000) | 3.6 | 4.0 | 4.0 |
| Sales (RMB 10,000) | 7,560 | 19,200 | 32,400 |

### Fund the actual bottleneck

Installation constrains the base case. Another 1,000 cards of supply alone add no sales. Expanding site capacity to 7,000 at the same acceptance rate and price adds 800 accepted units and RMB32m of revenue.

> The model assumes transfer at acceptance. Allocate consideration separately if maintenance or software is a distinct obligation.

*Sources and notes  [[11]](#user-content-ref-11) All model inputs are hypothetical. Biren p. 108 illustrates acceptance terms only.*

<a name="section-11"></a><a name="user-content-section-11"></a>

## 10　Unit economics / How much engineering must the next deployment save?

**At 4,800 accepted cards, RMB12,000 per card after hardware and direct support funds RMB57.6m of fixed costs. Custom engineering changes the breakeven volume.**

**Exhibit 10    Delivery cost sensitivity at a fixed price, RMB per card**

| Driver | Bespoke | Base | Higher reuse |
| --- | --- | --- | --- |
| Price | 40,000 | 40,000 | 40,000 |
| Hardware and production | 24,000 | 24,000 | 24,000 |
| Direct porting and support | 8,000 | 4,000 | 2,000 |
| Contribution per unit | 8,000 | 12,000 | 14,000 |
| Breakeven units | 7,500 | 5,000 | 4,286 |

### Set an engineering budget from breakeven

At RMB60m of annual fixed cash costs, 4,800 units require RMB12,500 each. This caps direct support at RMB3,500, 12.5% below base. Reconcile engineer time to tickets and exclude labour already charged to fixed R&D.

### If acceptance slips

A fall from 80% to 60% acceptance removes 1,200 units. At base contribution the annual shortfall widens from RMB2.4m to RMB16.8m before inventory and collection delays.

> Test reuse with time records for the second customer. Defer savings if a separate code branch remains necessary.

*Sources and notes   Author calculation. Breakeven rounds up and excludes taxes, capital spending and working capital.*

<a name="section-12"></a><a name="user-content-section-12"></a>

## 11　Diligence / Work back from acceptance to orders and reuse

**Select the largest order from the last two quarters and one delayed order. Follow the same serial numbers through deployment, acceptance, invoicing and cash receipt to test both revenue quality and cycle length.**

**Exhibit 11    Checks across buyers, suppliers and engineers**

| Contact | Question | Evidence | Pause if |
| --- | --- | --- | --- |
| End user | Which workloads run? | Usage logs and sign-off | Expansion despite idle units |
| Distributor | Who carries inventory risk? | Stock, returns and rebates | Unrestricted returns |
| Software | What transferred? | Releases and time sheets | New codebase per buyer |
| Supplier | Is capacity committed? | Schedules, yield and deposits | Non-binding allocation |
| Finance | When does control pass? | Side letters and receipts | Shipment replaces acceptance |

### When concentration declines

Biren’s top-five share fell from 90.3% to 71.3% and its largest account fell from 54.5% to 19.1%. Check whether distinct buyers share an end user and whether new projects have produced second payments.

> For automotive designs, verify model, trim, production schedule and cancellation terms. Keep unscheduled nominations in the pipeline.

*Sources and notes  [[9]](#user-content-ref-9) [[10]](#user-content-ref-10) [[11]](#user-content-ref-11) Biren pp. 45 and 108. Procedures are proposed. No private interviews were conducted.*

<a name="section-13"></a><a name="user-content-section-13"></a>

## 12　Exit precedent / Biren’s flotation funded the company first

**Biren listed in Hong Kong on 2 January 2026. The offering financed development. Reconstruct post-offer ownership and sale restrictions before estimating liquidity for earlier investors.**

**Exhibit 12    Global offering and planned R&D allocation**

| Item | Disclosed amount | Implication for proceeds |
| --- | --- | --- |
| Offer price | HK$19.60 per share | Reference price at issuance |
| New shares after overallotment | 327,573,400 | Refresh fully diluted ownership |
| Net proceeds | HK$6,203.6m | Funds received by issuer |
| Planned R&D | HK$5,273.1m | 85% of net proceeds, planned |

### How many rounds precede liquidity?

In 2025 Biren reported RMB1.035bn of sales, RMB1.476bn of R&D expense and RMB2.137bn of operating outflow. For a new deal, model tape-out, supplier deposits and receipts monthly to find peak financing needs.

### Prepare an alternative route

If listing is delayed, test strategic interest in the compiler, workload or customer access. Review IP transfer rights, team retention and customer change-of-control clauses.

> Recognise proceeds on sale and stress both price and trading volume after lock-up.

*Sources and notes  [[11]](#user-content-ref-11) Biren PDF pp. 44, 112 and 116. The proceeds are in HKD and operating results in RMB.*

<a name="section-14"></a><a name="user-content-section-14"></a>

## 13　Return threshold / What exit value returns 3x after two funding rounds?

**An illustrative RMB50m investment at RMB500m post-money buys 10%. Two rounds of 20% dilution leave 6.4%. A full sale requires RMB2.344bn of equity value to return three times cost.**

**Exhibit 13    Gross multiples across ownership and exit equity values (RMB m)**

| Exit stake | 1,200 | 1,800 | 2,000 | 2,500 | 3,000 |
| --- | --- | --- | --- | --- | --- |
| 5.0% | 1.20x | 1.80x | 2.00x | 2.50x | 3.00x |
| 6.4% | 1.54x | 2.30x | 2.56x | 3.20x | 3.84x |
| 8.0% | 1.92x | 2.88x | 3.20x | 4.00x | 4.80x |
| 10.0% | 2.40x | 3.60x | 4.00x | 5.00x | 6.00x |

### Backsolve the entry ceiling

At RMB2bn of exit equity, 6.4% yields RMB128m or 2.56x. A 3x target with the same dilution caps entry post-money at RMB427m, calculated as RMB2bn times 64% retention divided by three.

### The cost of waiting

With a single investment and a single distribution, 3x implies 24.6% annualised over five years and 17.0% over seven. Use dated cash flows for staged proceeds. Separately model preferences, debt, tax, fees and carry.

> The matrix starts with equity value. Convert enterprise value by deducting net debt and adjusting for non-operating assets before the distribution waterfall.

*Sources and notes   Illustrative assumptions without follow-on cheques. Gross multiple equals realised proceeds divided by cost. The 3x hurdle is illustrative.*

<a name="section-15"></a><a name="user-content-section-15"></a>

## 14　Decision rules / Which teams merit a second diligence round?

**Prioritise paying customers, reusable software and credible supply. Where performance is proven but scaled acceptance is pending, tie funding to a specific deployment milestone.**

**Exhibit 14    Decision thresholds for screening**

| Decision | Evidence | Action |
| --- | --- | --- |
| Advance | Two independent paid deployments and lower repeat cost | Retest the workload, speak with buyers and size liquidity |
| Stage funding | Technical test passed, first production acceptance pending | Tie the tranche to stability, sign-off and payment |
| Monitor | Custom development dominates | Request release differences and hours for the next client |
| Pause | End use unverified or supply unsecured | Seek corroboration and rebuild the cash plan |

### What would change the priority?

A training platform could move ahead of a narrow inference vendor if it proves multi-client software reuse and secures the next production run. Strip out third-party hardware if inference sales depend on server resale.

### Scope and disclosures

Coverage includes 12 Chinese businesses and six global references. Pure software algorithms and data centre operators are excluded. Financial periods follow issuer year-ends. Cutoff 1 December 2026. Public research only. No investment advice.

*Sources and notes   These are proposed screening rules. Scenarios contain no private company operating data.*

## Sources and reading notes

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [Cambricon — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202603121820526132_1.pdf)  2026-03-13

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [Hygon — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202604071821047983_1.pdf)  2026-04-08

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Jingjia Micro — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202604231821510557_1.pdf)  2026-04-24

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Intellifusion — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202604281821695041_1.pdf)  2026-04-29

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [VeriSilicon — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202603301820870942_1.pdf)  2026-03-31

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [Fudan Microelectronics — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202603271820814306_1.pdf)  2026-03-28

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [Rockchip — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202604141821197102_1.pdf)  2026-04-15

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [Allwinner — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202603261820773313_1.pdf)  2026-03-27

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [Horizon Robotics — 2025 Annual Report](https://ir-upload.realxen.net/iis/9660/uploads/iis/2026/12139155-0.PDF)  2026-04-30

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Black Sesame — 2025 Annual Report](https://ir.blacksesame.com/files/en/202605071011-0.PDF)  2026-05-07

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Biren Technology — 2025 Annual Report](https://ir.birentech.com/media/jypbrca2/2025-annual-report.pdf)  2026-03-30

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Huawei — Ascend Community](https://www.hiascend.com/en/)

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [NVIDIA — 10-K  / January 25 2026](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm)  2026-02-25

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [AMD — 10-K  / December 27 2025](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm)  2026-02-04

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [Broadcom — 10-K  / November 2 2025](https://www.sec.gov/Archives/edgar/data/1730168/000173016825000121/avgo-20251102.htm)  2025-12-18

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [Marvell — 10-K  / January 31 2026](https://www.sec.gov/Archives/edgar/data/1835632/000183563226000011/mrvl-20260131.htm)  2026-03-11

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [Arm — 20-F  / March 31 2026](https://www.sec.gov/Archives/edgar/data/1973239/000197323926000097/arm-20260331.htm)  2026-05-26

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [Synopsys — 10-K  / October 31 2025](https://www.sec.gov/Archives/edgar/data/883241/000088324125000028/snps-20251031.htm)  2025-12-22
