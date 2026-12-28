# Commercialization Quality of China's Domestic AI Accelerators

[中文](README.md) | **English**

Weltin Shao | Data as of December 2026

Keywords: Semiconductors; Chinese AI chips; AI accelerators; Model inference; Chip commercialization; Equity investment

[Chinese PDF](output/china-ai-chips-report-zh.pdf) · [English PDF](output/china-ai-chips-report-en.pdf) · [Excel](output/china_ai_chips_company_comparison.xlsx) · [Source log](source_log.csv) · [Company comparison](company_comparison.csv) · [Financial data CSV](data/company_financials.csv) · [Supplemental calculations: purchase cost, price thresholds and within-month funding gap](../../output/china-ai-chips-decision-supplement.xlsx)

<a name="section-2"></a><a name="user-content-section-2"></a>

## 01　Market progress and investment implications

**China's AI accelerator suppliers are progressing towards commercial deployment, and some have reached scale. In 2025, Cambricon generated RMB6.497 billion in revenue, up 453.21% year on year, while Biren reported approximately RMB1.035 billion, up 207.2%. As sales have expanded, customer mix, inventory requirements, revenue composition and sources of gross profit have also changed.**

At the end of September 2026, Cambricon's inventory and prepayments had risen by a combined RMB9.021 billion from the previous year-end, while notes payable and accounts payable had increased by RMB5.677 billion. Growth in both sets of balances makes delivery commitments and supplier payment terms central to understanding production funding. Horizon Robotics offers another perspective: in 2025, automotive product solutions accounted for 76.9% of the increase in automotive revenue and 44.6% of the increase in gross profit, whereas licensing and services generated the remaining 55.4% of incremental gross profit. Hardware delivery drove revenue growth, with licensing and services making a greater contribution to additional gross profit.

At Biren, the five largest customers' share of revenue fell from 90.3% to 71.3%, while revenue from its previously largest customer, Customer F, declined by more than 43.58% (about 43.6%). Changes in demand from existing customers can therefore coincide with growth in overall revenue. Taken together, the three companies illustrate why commercialization quality depends on continued customer purchases, the profitability of sales, and arrangements for collecting cash.

This report focuses on growth-stage companies with products that can be tested and are progressing towards scaled deployment. At comparable stages of development, three indicators provide a basis for estimating sales potential, profitability and investment returns: the breadth of independently funded customers, paid repeat purchases by the same customer, and the cost of deploying the product across customers.

**Exhibit 01    Three indicators of growth-stage commercialization｜Suggested evidence to assess**

| Indicator | Evidence favoring progression | Other purchasing activity to distinguish |
| --- | --- | --- |
| Independent customer breadth | At least two end customers with independent procurement budgets, both accepted and paid | More distributors or purchasing entities within the same group |
| Repeat purchases by the same customer | A separate follow-on order from the same end user, delivered, accepted and paid | Installments on the first order, renewal intentions or channel stockholding |
| Cross-customer reuse | Lower adaptation hours and direct deployment cost per unit when the same release is deployed at a second independent customer | Substantial operator rewrites for each new customer; benchmark results alone |

Sources: [\[1\]](#user-content-ref-1)[\[19\]](#user-content-ref-19)[\[11\]](#user-content-ref-11)[\[20\]](#user-content-ref-20)[\[21\]](#user-content-ref-21). Cambricon Q3 2026 report, PDF pp. 6–7; Biren 2025 annual report customer disclosures and note 5; Horizon Robotics 2025 results announcement, pp. 7–8.

These indicators can be applied across different technical approaches. A growing distributor network, for instance, is best assessed in relation to the underlying end users; separate, paid follow-on purchases reveal continuing demand from the same user. A training platform that has secured two independently ordered, paid expansions from one end customer and can reuse software at other customers may be further along commercially than an inference supplier that has to rewrite operators for each deployment. Project comparisons should therefore consider customer adoption costs together with supplier contribution, working capital and the investment entry price.

The following analysis starts with the economics of customer procurement, then uses Cambricon, Biren and Horizon's public disclosures to examine delivery, repeat purchases, cash flow and sources of profit. An illustrative accelerator-card project connects accepted delivery volumes with financing requirements and investor exit returns, establishing a reproducible basis for assessing growth-stage investments.

<a name="section-4"></a><a name="user-content-section-4"></a>

<a name="section-5"></a><a name="user-content-section-5"></a>

## 02　Customer procurement and switching costs

### Procurement options for a common workload

For enterprise privately deployed text inference, a customer might renew its existing platform, adopt a domestic alternative or rent cloud capacity. Customers typically compare a common model version, numerical precision, input and output context lengths, concurrency and service-latency limits. Under a fixed workload, the 99th-percentile response time and volume of output meeting service requirements provide a measure of actual service capability. Cloud offerings that satisfy the required data-retention and security conditions can be included in the same comparison.

Peak compute performance describes one dimension of hardware capability, whereas the purchasing decision involves the entire system's cost of use. Equipment or service charges, power, operations, migration, parallel operation and expected losses from disruptions all affect the customer's expenditure. Where the existing system must remain in service and adapting a new platform requires substantial engineering, migration expense can offset savings on hardware purchases. Annual costs are therefore an important indicator of a customer's willingness to switch.

**Exhibit 02    Annual cost of privately deployed text inference alternatives｜Illustrative assumptions; Unit: RMB10,000 and RMB per million tokens**

| Item | Incumbent renewal | Domestic alternative | Cloud rental |
| --- | --- | --- | --- |
| Depreciation or rental | 200 | 160 | 330 |
| Electricity | 60 | 55 | Included in rental |
| Routine operations and maintenance | 40 | 40 | 15 |
| Migration and adaptation (year one) | 0 | 45 | 20 |
| Parallel running (incremental) | 0 | 25 | 5 |
| Expected disruption losses | 10 | 15 | 10 |
| Total first-year cost | 310 | 340 | 380 |
| Cost per million qualifying output tokens (RMB) | 25.83 | 28.33 | 31.67 |

Source: Author’s calculations using the assumptions stated in this scenario.

The example compares three alternatives producing 120 billion output tokens per year that meet the service requirements. The incumbent and domestic platforms each use 120 accelerator cards, with equipment renewal expenditure of RMB6.0 million and RMB4.8 million, respectively. Both are depreciated straight-line over three years with zero residual value and are assumed to meet identical performance and service requirements. Cloud capacity is rented to deliver the same output and service. The table compares first-year attributable cost for equipment renewal; for equipment still within its useful life, the relevant comparison is the avoidable cost and disposal value of continuing to use it. Incremental migration, parallel-operation and disruption costs are accounted for separately on a consistent basis. Dividing first-year costs of RMB3.10 million, RMB3.40 million and RMB3.80 million by the same annual output (120,000 million tokens) yields costs of RMB25.83, RMB28.33 and RMB31.67 per million qualifying output tokens. Under the base assumptions, the domestic alternative's unit cost is approximately 9.7% higher than that of the incumbent, showing how first-year migration expenditure influences procurement.

### Procurement price and the switching threshold

Annual attributable cost is RMB2.70 million for the domestic option. Migration and parallel running add RMB0.70 million in year one, bringing its first-year total to RMB3.40 million versus RMB3.10 million for renewal. If qualifying output stays equal, each option’s power, maintenance and expected disruption losses remain at its own Exhibit 02 levels, and switching costs do not recur, three-year cost is RMB3.40m + RMB2.70m + RMB2.70m = RMB8.80 million for the domestic cards, versus RMB3.10m × 3 = RMB9.30 million for renewal. The domestic option saves RMB0.50 million undiscounted even at the original price. These attributable costs include depreciation; the first-year cash budget instead needs equipment purchase payments, their timing and maintenance and retirement obligations. For equipment already in use, compare avoidable future spending and realizable disposal proceeds.

If the customer requires first-year attributable cost to stay at or below RMB3.10 million, combined migration and parallel-operation costs must fall to RMB0.40 million or less, or equivalent savings must be achieved elsewhere. With other assumptions unchanged, reducing equipment purchase expenditure from RMB4.80 million to RMB3.90 million would save RMB0.30 million annually (through lower depreciation). For 120 cards, the corresponding maximum average price is RMB32,500 per card, 18.75% below the original assumption of RMB40,000.

RMB32,500 is a first-year parity threshold, not a price reduction required for savings over three years.

If the customer is willing to pay a first-year premium of up to 10% for independently verifiable supply assurances or similar benefits, the ceiling rises to RMB3.41 million, equivalent to a maximum average card price of RMB40,250. Requests for quotations and actual procurement records can establish how much the purchaser is willing to pay for reliable supply.

For the supplier, manufacturing costs RMB24,000 per card and direct adaptation and support RMB4,000. Cutting the net price from RMB40,000 to the customer’s first-year parity price of RMB32,500 lowers unit contribution from RMB12,000 to RMB4,500, or from 30% to about 13.8% of revenue. This is a gross margin only when the stated direct costs constitute the entire cost of revenue. With the RMB60 million of annual fixed cash costs in Section 06, accepted units required for breakeven rise from 5,000 to 13,334.

International general-purpose platforms also provide reference points for software compatibility and the allocation of contractual costs. NVIDIA and AMD illustrate the value of running widely used models directly and maintaining compatibility through system upgrades. Broadcom and Marvell's custom-chip businesses provide useful examples for assessing who bears development and retape-out expenses. Arm and Synopsys illustrate revenue structures based on licensing technology and maintaining software tools. The appendix presents a broader comparison of business models and consolidated financial performance; accelerator investments should be assessed against relevant segment-level disclosures and project-specific economics.

Sources: [\[13\]](#user-content-ref-13) [\[14\]](#user-content-ref-14) [\[15\]](#user-content-ref-15) [\[16\]](#user-content-ref-16) [\[17\]](#user-content-ref-17) [\[18\]](#user-content-ref-18) Company annual reports and product disclosures. Cost comparisons and thresholds are author calculations.

<a name="section-7"></a><a name="user-content-section-7"></a>

<a name="section-8"></a><a name="user-content-section-8"></a>

## 03　Cambricon: inventory financing and cash collection

### Continuity of customer purchases

In 2025, Cambricon recorded revenue of RMB6.497 billion, an increase of 453.21% year on year. Its five largest customers accounted for 88.66% of annual sales; the third-ranked customer was an existing long-term account, and the other four were new customers that year. Large orders from new customers made a substantial contribution to annual revenue, making continued procurement important to future sales.

**Exhibit 03    Four new major customers accounted for nearly 70% of annual sales｜Cambricon's FY2025 sales by customer group; Unit: RMB million, %**

![Cambricon sales by customer group and share of annual sales](assets/cohort.en.svg)

Sources: [\[1\]](#user-content-ref-1) [Cambricon annual report, p. 26 (revenue)](https://pdf.dfcfw.com/pdf/H2_AN202603121820526132_1.pdf#page=26), [p. 30 (customer sales)](https://pdf.dfcfw.com/pdf/H2_AN202603121820526132_1.pdf#page=30).

The four new major customers accounted for approximately RMB4.522 billion, or 69.6% of annual revenue; the long-term customer among the top five generated approximately RMB1.238 billion, or 19.1%, and other customers generated approximately RMB737 million, or 11.3%. Given the large contribution of the four new accounts, if their purchases decline 30% in the following period while all other customer purchases remain unchanged, sales would fall approximately RMB1.357 billion, equivalent to 20.9% of 2025 revenue. In practice, utilization, subsequent capacity-expansion orders, acceptance and cash receipts should be considered together, with purchasing entities grouped by final end user to assess independent customer demand.

### From net profit to operating cash flow

**Exhibit 04    Inventory had a larger impact on operating cash flow than the gap between profit and cash flow｜Cambricon FY2025 reconciliation of net profit to operating cash flow; Unit: RMB million**

![Cambricon adjustments from consolidated net profit to net operating cash flow](assets/bridge.en.svg)

Sources: [\[1\]](#user-content-ref-1) [Cambricon 2025 annual report, supplementary cash-flow information, pp. 186–187](https://pdf.dfcfw.com/pdf/H2_AN202603121820526132_1.pdf#page=186).

The exhibit presents amounts in RMB millions. The discussion follows the cumulative values along the horizontal axis, using billions for larger totals and millions for smaller adjustments; each step is calculated from the original figures before rounding. In 2025, consolidated net profit started at positive RMB2.058 billion (net profit attributable to shareholders was RMB2.059 billion). First, the RMB3.303 billion negative inventory adjustment reduced the running total to negative RMB1.245 billion, so the orange bar for inventory crosses the zero line from right to left. Operating receivables then reduced the total by RMB326 million, taking it to negative RMB1.571 billion; operating payables increased it by RMB372 million to negative RMB1.199 billion. Finally, the remaining adjustments added RMB701 million, bringing the endpoint to negative RMB498 million, the year's net operating cash outflow. The remaining RMB701 million is calculated as net operating cash flow less consolidated net profit and the signed net amount of the three working-capital movements. It includes approximately RMB189 million of asset and credit impairment, RMB285 million of depreciation and amortization, RMB239 million of share-based payment expense, and a combined negative RMB12 million of disposal, fair-value, financing, investment and deferred-tax adjustments and other movements. Share-based payment expense corresponds to the line headed "Other" in the annual report's supplementary cash-flow disclosure. Inventory is a major source of cash absorption, making stocking levels and the subsequent sales cycle particularly important to cash recovery.

### Q3 2026: funding requirements for supply

**Exhibit 05    Inventory and prepayments expanded alongside amounts payable｜Cambricon consolidated financial statements; Unit: RMB100 million**

| Item | End-2025 | End-Sept 2026 | Increase |
| --- | --- | --- | --- |
| Inventory | 49.44 | 116.65 | 67.21 |
| Prepayments | 7.45 | 30.44 | 23.00 |
| Combined total | 56.88 | 147.09 | 90.21 |
| Notes payable | 3.51 | 49.66 | 46.15 |
| Accounts payable | 7.65 | 18.27 | 10.62 |
| Combined total | 11.16 | 67.93 | 56.77 |

Sources: [\[19\]](#user-content-ref-19) [Cambricon Q3 2026 report, PDF pp. 6–7](https://static.cninfo.com.cn/finalpage/2026-10-24/1225620944.PDF#page=6). Quarterly report unaudited; amounts rounded from reported figures.

On the asset side, by September 2026 inventory had risen RMB6.721 billion and prepayments RMB2.300 billion against the previous year-end, for a combined increase of RMB9.021 billion; inventory was the leading contributor. Meanwhile, notes payable increased RMB4.615 billion and accounts payable RMB1.062 billion, for a combined increase of RMB5.677 billion. Net operating cash flow during January–September 2026 was positive RMB228 million compared with negative RMB29 million in the corresponding period. Changes in asset and liability balances describe stockholding and payment obligations at the reporting date; the cash-flow statement measures actual cash movements over the period. Inventory turnover and which parties finance production are assessed through contracts, inventory records and payment arrangements. As operating cash flow turned positive, matching expanded stockholding to supplier payment arrangements became a significant consideration for the next stage of operations.

Higher payables do not establish that suppliers extended payment terms. That conclusion would require contractual credit periods, a maturity schedule, or comparable payable-turnover data calculated on a consistent purchasing basis.

Stocking arrangements can therefore be examined through order commitments, customer acceptance, subsequent receipts and supplier payment cycles. Where inventory is backed by orders that cannot readily be cancelled, assessment should focus on the acceptance schedule and timing of payment. For inventory awaiting matching orders, resale value, product obsolescence and repackaging costs should be considered. Distinguishing stock reserved for committed orders from inventory carrying disposal risk provides a more useful estimate of production funding requirements.

Sources: [\[1\]](#user-content-ref-1) Annual report pp. 26, 30, 186–187; [\[19\]](#user-content-ref-19) [Q3 report, PDF p. 11, operating cash flow](https://static.cninfo.com.cn/finalpage/2026-10-24/1225620944.PDF#page=11).

<a name="section-13"></a><a name="user-content-section-13"></a>

## 04　Biren: customer mix and revenue recognition

Biren reported revenue of approximately RMB1.035 billion in 2025, up 207.2%. Its five largest customers' contribution decreased from 90.3% in 2024 to 71.3% in 2025, a fall of 19.0 percentage points; the largest customer's contribution decreased from 54.5% to 19.1%, a fall of 35.4 percentage points. As the group's revenue expanded, its mix of purchasing entities also changed considerably, with more revenue coming from customers other than the previous year's largest account.

**Exhibit 06    Revenue from former largest customer F declined substantially｜Biren customer revenue disclosures; Unit: RMB million, %**

| Item | 2024 | 2025 |
| --- | --- | --- |
| Group revenue | 336.803 | 1,034.614 |
| Top-five customer revenue share | 90.3% | 71.3% |
| Largest customer revenue share | 54.5% | 19.1% |
| Customer F revenue | 183.393 | Below 103.4614 |
| Change in Customer F revenue | — | Minimum decline of approximately 43.6% |

Sources: [\[11\]](#user-content-ref-11) [Biren 2025 annual report, PDF p. 45](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200045.pdf#page=45); [\[20\]](#user-content-ref-20) [Chinese annual report, note 5, PDF p. 137](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200046_c.pdf#page=137).

Customer F contributed RMB183.393 million in 2024, but the 2025 annual report indicates that this customer's share of group revenue fell below 10%. On that basis, its 2025 revenue was below RMB103.4614 million, implying a decline exceeding 43.58%. Customers A–E met the individual 10% disclosure threshold in 2025; their corresponding 2024 amounts are shown as dashes. The decline in revenue from the former largest customer coincided with group revenue growth, highlighting the importance of purchases by other accounts. Changes in customer revenue and individual purchasing cycles therefore help assess the stability of the customer base.

Biren's annual report states that revenue for relevant solutions is typically recognized when adaptation is complete, the customer accepts delivery and control transfers. For accelerator suppliers, delivery and acceptance consequently determine the timing of revenue recognition, while actual payments and separate follow-on orders indicate the continuity of demand. To forecast recognized revenue and receipts, the contractual transfer-of-control date and distinct software and maintenance performance obligations can be modelled separately.

In 2025, Biren's R&D expenditure was approximately RMB1.476 billion, and net operating cash outflows amounted to approximately RMB2.137 billion. It listed in Hong Kong on 2 January 2026, raising approximately HKD6.204 billion in net proceeds, of which 85% was earmarked for research and development. The proceeds finance the company's development and R&D; shareholder exit returns, in turn, depend on ownership after successive financing rounds, restrictions on sale, and the price and quantity achievable.

Read alongside Cambricon's customer concentration, Biren shows how revenue from previously large accounts can change during rapid growth. The identity of end users, their purchasing cycles and engineering costs across deployments are central to assessing the durability of that growth. Diligence can start with orders, acceptance and receipts from Customer F and newly disclosed major customers, alongside the adaptation required to deploy the same software version at subsequent customers.

Sources: [\[11\]](#user-content-ref-11) Annual report PDF pp. 44–45, 112, 116; [\[20\]](#user-content-ref-20) [Chinese annual report, note 6, PDF p. 139](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200046_c.pdf#page=139).

<a name="section-9"></a><a name="user-content-section-9"></a>

## 05　Horizon Robotics: sources of revenue and profit growth

Horizon's automotive business earns revenue from automotive product solutions, licensing and services, among other activities. Because pricing, volume-production cycles and service contracts differ from those in the data-center accelerator market, an examination of segment revenue and gross profit within a single company offers a clearer view of how different models affect revenue and profit growth.

**Exhibit 07    Licensing and services generated most of automotive gross profit｜Horizon Robotics' automotive solutions, 2024–2025; Unit: RMB million**

| Business | 2024 revenue | 2025 revenue | 2025 gross profit | Gross-profit increase |
| --- | --- | --- | --- | --- |
| Product solutions | 664.2 | 1,622.3 | 559.9 | 251.8 |
| Licensing and services | 1,647.5 | 1,934.9 | 1,829.4 | 312.9 |

Sources: [\[21\]](#user-content-ref-21) [Horizon Robotics 2025 results announcement, pp. 7–8](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0319/2026031900928_c.pdf#page=7).

In 2025, Horizon's automotive product solutions and licensing and services generated approximately RMB1.622 billion and RMB1.935 billion in revenue, comparable in scale. Their gross profits, however, were approximately RMB560 million and RMB1.829 billion, respectively, illustrating the greater gross profit per unit of revenue delivered by licensing and services.

**Exhibit 08    Different businesses drove incremental revenue and gross profit｜Horizon Robotics' automotive solutions, FY2025 versus FY2024; Contribution (Unit: %); total amounts (Unit: RMB100 million)**

![Contribution to incremental revenue and gross profit in Horizon's automotive solutions](assets/horizon-growth-contribution.en.svg)

Sources: [\[21\]](#user-content-ref-21) [Horizon Robotics 2025 results announcement, pp. 7–8](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0319/2026031900928_c.pdf#page=7); calculated from changes in revenue and gross profit for the two automotive businesses.

In 2025, automotive solutions revenue increased approximately RMB1.245 billion from 2024. Automotive product solutions contributed RMB958 million of incremental revenue, or 76.9%, while licensing and services added RMB287 million, or 23.1%. Meanwhile, automotive gross profit rose approximately RMB565 million: product solutions added approximately RMB252 million (44.6%), and licensing and services approximately RMB313 million (55.4%). Licensing and services also generated 76.6% of the year's total automotive gross profit (RMB1,829.4 million divided by the sum of RMB559.9 million product gross profit and its own gross profit). Product solutions therefore drove revenue growth, while licensing and services provided both the established profit base and a major source of additional profit, making the mix significant to future profit forecasts.

**Exhibit 09    Automotive product and licensing/service gross margins differ substantially｜Horizon Robotics' automotive business, 2024–2025; Unit: %**

![Horizon automotive product solutions and licensing and service gross margins](assets/mix.en.svg)

Sources: [\[21\]](#user-content-ref-21) [Horizon Robotics 2025 results announcement, p. 8](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0319/2026031900928_c.pdf#page=8).

Gross margin on automotive product solutions fell from 46.4% in 2024 to 34.5% in 2025, a decline of 11.9 percentage points, while licensing and services increased from 92.0% to 94.5%, a gain of 2.5 percentage points. Management indicated that some integrated domain controllers included only a small markup on non-core components and manufacturing costs. Excluding that effect, management calculated an adjusted product gross margin of 42.5%. Meanwhile, consolidated gross profit for the year was RMB2.426 billion and R&D expenditure reached RMB5.154 billion. The substantial scale of R&D expenditure relative to group gross profit makes continued gross-profit growth across businesses important to covering research and development.

### H1 2026: blended gross margin held steady as profit sources diverged

**Exhibit 10    Product revenue rose while related gross profit fell; licensing and services drove additional gross profit｜Horizon Robotics' continuing operations; Unit: RMB million, %, percentage points**

| Item | H1 2025 | H1 2026 | Change |
| --- | --- | --- | --- |
| Product solutions revenue | 806.57 | 925.63 | +119.05 |
| Licensing and service revenue | 739.49 | 1,129.36 | +389.86 |
| Combined revenue | 1,546.07 | 2,054.98 | +508.92 |
| Product solutions gross profit | 356.81 | 335.27 | −21.54 |
| Licensing and service gross profit | 663.62 | 1,020.87 | +357.25 |
| Combined gross profit | 1,020.42 | 1,356.14 | +335.71 |
| Blended gross margin | 66.0% | 66.0% | 0.0 percentage points |

Sources: [\[22\]](#user-content-ref-22) [Horizon Robotics 2026 interim report, PDF pp. 11–14](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0930/2026093000842.pdf#page=13).

The 2026 interim report classified D-Robotics as a discontinued operation, so this comparison uses continuing operations in both periods. Combined first-half revenue increased approximately RMB509 million, of which licensing and services contributed approximately RMB390 million, or 76.6%. Product revenue rose approximately RMB119 million, but its gross profit fell approximately RMB22 million. Licensing and service gross profit increased approximately RMB357 million, bringing the combined increase in gross profit to roughly RMB336 million and maintaining the blended gross margin at about 66.0%. Licensing and services thus provided growing support for overall profitability; the mix of license fees, recurring services and shipment-based settlement is central to assessing its durability.

In 2025, Horizon shipped 4.01 million Journey-series hardware units, more than 95% through partners. For similar growth-stage companies, channel inventory, installations in end products and progress on settlement all help assess terminal demand. Where inference suppliers earn revenue from reselling servers, separating that revenue and related expenses allows profit from accelerator activities and server resale to be assessed independently, identifying the contribution of a company's own technology and products to sales growth.

Sources: [\[21\]](#user-content-ref-21) [2025 results announcement, p. 3 (shipments)](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0319/2026031900928_c.pdf#page=3), [p. 6 (consolidated gross profit and R&D)](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0319/2026031900928_c.pdf#page=6), [pp. 8–9 (product gross margins and management adjustment)](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0319/2026031900928_c.pdf#page=8).

<a name="section-10"></a><a name="user-content-section-10"></a>

<a name="section-11"></a><a name="user-content-section-11"></a>

## 06　Card delivery, break-even volume and cash requirements

This section uses an illustrative annual accelerator-card project, with the same candidate-card selling price, manufacturing cost and direct adaptation and support expenditure assumed in Section 02. The relationship between orders, delivery capacity and accepted units connects revenue and annual contribution to cash requirements.

### Deployment capacity and revenue

**Exhibit 11    Accelerator-card deployment and revenue｜Illustrative assumptions; Unit: RMB10,000, RMB10,000/card, cards, %**

| Item | Conservative | Base | Expansion |
| --- | --- | --- | --- |
| Valid orders (cards) | 5,000 | 8,000 | 12,000 |
| Supply capacity (cards) | 4,000 | 7,000 | 10,000 |
| Installation capacity (cards) | 3,500 | 6,000 | 9,000 |
| In-year acceptance rate | 60% | 80% | 90% |
| Accepted units (cards) | 2,100 | 4,800 | 8,100 |
| Net selling price (RMB10,000/card) | 3.6 | 4.0 | 4.0 |
| Annual revenue | 7,560 | 19,200 | 32,400 |

Source: Author’s calculations using the assumptions stated in this scenario.

Annual accepted units equal the minimum of valid orders, supply capacity and installation capacity, multiplied by the in-year acceptance rate and rounded down. For example, installation capacity is 3,500 cards in the conservative case and 9,000 in the expansion case; at acceptance rates of 60% and 90%, respectively, accepted quantities are 2,100 and 8,100, yielding revenue of RMB75.6 million and RMB324 million. The model assumes control transfers upon customer acceptance and uses selling prices excluding VAT. Separate performance obligations are allocated consideration under contract terms, with revenue recognized at the relevant transfer-of-control point or over the period of service performance. Biren's disclosed approach to acceptance provides a practical reference for this type of transaction.

In the base case, valid orders and available supply are 8,000 and 7,000 cards, respectively, while on-site installation capacity is 6,000. With an 80% acceptance rate, 4,800 cards qualify for revenue recognition during the year. At a net price of RMB40,000, subtracting manufacturing costs of RMB24,000 and direct adaptation and support of RMB4,000 yields a contribution of RMB12,000 per card. The accepted units generate annual revenue of RMB192 million and contribution of RMB57.6 million. Against RMB60 million in fixed annual cash expenditure, there is a RMB2.4 million contribution-coverage shortfall. Increased installation and acceptance capacity or lower costs represent alternative paths to covering fixed expenditure.

At the first-year parity price of RMB32,500, none of the three volume cases covers fixed costs. Even at 8,100 expansion-case acceptances, RMB4,500 × 8,100 − RMB60 million leaves a shortfall of RMB23.55 million. Breakeven requires 13,334 acceptances, more than the expansion case’s 12,000 orders, 10,000 cards available for supply or 9,000 installation slots. Orders alone cannot close the gap. Lower direct costs, contract changes such as customer-funded adaptation, or documented increases in supply, installation and acceptance capacity could change the outcome.

### Three independent paths to break-even

**Exhibit 12    Three ways to cover annual fixed expenditure with contribution, all else equal｜Illustrative assumptions; Unit: cards, %, RMB/card**

| Operating lever | Base | Break-even threshold |
| --- | --- | --- |
| Installation capacity (cards) | 6,000 | At least 6,250 cards |
| In-year acceptance rate (6,000 installations) | 80% | At least 83⅓% |
| Direct adaptation and support (RMB/card) | 4,000 | RMB3,500 or less |

Source: Author’s calculations using the assumptions stated in this scenario.

At RMB12,000 contribution per accepted card, 5,000 cards are necessary to cover annual fixed cash expenditure. At an acceptance rate of 80%, this requires at least 6,250 installations; with installation capacity unchanged, the acceptance rate must instead reach 5,000 ÷ 6,000, or 83⅓%; alternatively, with 4,800 accepted cards, contribution per card must rise to RMB12,500, requiring direct adaptation and support costs of no more than RMB3,500 per card. These are distinct operating levers: installation capacity, acceptance efficiency and the cost of repeated deployment.

Raising installation capacity from 6,000 to 7,000 cards with orders, supply, acceptance rate and selling price unchanged adds 800 acceptances, RMB32.0 million of revenue and RMB9.6 million of contribution. After closing the original RMB2.4 million contribution shortfall, this leaves up to RMB7.2 million to cover additional fixed expenditure. Further spending on premises, inventory and procurement prepayments can be evaluated through a monthly cash budget.

If the acceptance rate declines to 60%, only 3,600 cards are accepted that year, increasing the contribution shortfall to RMB16.8 million. Reusing the same software version across customers and reducing actual engineering hours can spread direct deployment costs across sales and reduce break-even volume. The monthly model that follows incorporates hardware payments for cards awaiting acceptance and receipts following acceptance, linking contribution coverage to actual production funding.

### Monthly cash flow: the gap between payments and acceptance

Keeping base-year installation and acceptance at 6,000 and 4,800 cards, assume 500 are installed and 400 accepted each month. The card maker pays its manufacturing supplier 30% of the manufacturing cost a month before installation and the remaining 70% in the installation month; direct adaptation and support costs for the corresponding 400 cards are paid when they are accepted, at RMB1.6 million per month. Customers pay in full the month following acceptance, and fixed cash expenditure is RMB5 million monthly. The other 1,200 cards are installed but await acceptance at year-end; their full manufacturing costs continue to absorb cash, with further acceptance and receipts subject to subsequent operating plans. Customer advances are assumed to be zero.

**Exhibit 13    Cumulative cash reaches its minimum at the end of month 11｜Illustrative assumptions, before financing; Unit: RMB10,000**

| Month | Customer receipts | Manufacturing payments | Adaptation/support + fixed expenditure | Closing cumulative cash |
| --- | --- | --- | --- | --- |
| Month 0 (initial advance) | 0 | 360 | 0 | −360 |
| Month 1 | 0 | 1,200 | 660 | −2,220 |
| Month 2 | 1,600 | 1,200 | 660 | −2,480 |
| Month 3 | 1,600 | 1,200 | 660 | −2,740 |
| Month 4 | 1,600 | 1,200 | 660 | −3,000 |
| Month 5 | 1,600 | 1,200 | 660 | −3,260 |
| Month 6 | 1,600 | 1,200 | 660 | −3,520 |
| Month 7 | 1,600 | 1,200 | 660 | −3,780 |
| Month 8 | 1,600 | 1,200 | 660 | −4,040 |
| Month 9 | 1,600 | 1,200 | 660 | −4,300 |
| Month 10 | 1,600 | 1,200 | 660 | −4,560 |
| Month 11 | 1,600 | 1,200 | 660 | −4,820 |
| Month 12 | 1,600 | 840 | 660 | −4,720 |

Source: Author’s calculations using the assumptions stated in this scenario.

The RMB3.6 million in month 0 is the manufacturing prepayment for the first 500 cards. In month 1, the company pays the manufacturing balance and advance for the following month, alongside RMB6.6 million in adaptation and fixed expenditure; cash from that month's accepted cards arrives in month 2. In months 2–11, monthly receipts of RMB16 million are below combined manufacturing and other costs of RMB18.6 million, reducing cumulative cash by RMB2.6 million per month to negative RMB48.2 million at the end of month 11. Month 12 payments are limited to installation in the current year, reducing manufacturing payments to RMB8.4 million and improving the closing balance to negative RMB47.2 million. This balance comprises the RMB2.4 million annual contribution shortfall, RMB28.8 million of hardware costs tied up in unaccepted cards and RMB16.0 million of receivables arising from December acceptances. With RMB50 million of initial funding, minimum available month-end cash is only RMB1.8 million; if the month's payments precede receipts, the peak intramonth requirement may reach RMB64.2 million in month 11. Hardware awaiting acceptance and receivables absorb a further RMB44.8 million at year-end in this scenario, highlighting the importance of the procurement, acceptance and collection schedule to monthly cash budgeting.

Capacity expenditure and the acceptance schedule determine revenue, while supplier-payment and customer-collection cycles determine the amount of cash advanced by the company. Firm customer commitments, staged acceptance, improved supplier credit terms or customer advances can ease working capital, with the monthly budget then updated against signed orders.

<a name="section-14"></a><a name="user-content-section-14"></a>

## 07　Equity returns and follow-on financing

### The operating scale required to support an exit valuation

Continuing the accelerator-card example, assume a fund invests RMB50 million at a post-money valuation of RMB500 million for an initial 10% stake. Two successive rounds diluting existing holdings by 20% each reduce its stake to 6.4%. If the fund invests only initially, sells its entire holding and receives proceeds in proportion to ownership, a threefold gross return (RMB150 million of proceeds) requires an exit equity value of RMB2.34375 billion.

Using enterprise-value-to-annual-revenue ratios of 5x and 3x as separate valuation sensitivity assumptions, and setting net debt and other non-operating asset adjustments to zero, the target equity value can be translated into the required annual revenue and corresponding number of accepted cards.

**Exhibit 14    A threefold gross return requires substantially greater accepted volumes｜Illustrative assumptions, target equity value RMB2.34375 billion; Unit: RMB100 million, RMB/card, cards, multiples**

| Exit EV/revenue multiple | 5x | 3x |
| --- | --- | --- |
| Required annual revenue (RMB100 million) | 4.6875 | 7.8125 |
| Net selling price (RMB/card) | 40,000 | 40,000 |
| Required acceptances (cards, rounded up) | 11,719 | 19,532 |
| Multiple of 4,800-card base volume | 2.44x | 4.07x |
| Multiple of 8,100-card expansion volume | 1.45x | 2.41x |

Source: Author’s calculations using the assumptions stated in this scenario.

Moving from 4,800 accepted cards in the base year to 8,100 under the expansion scenario represents substantial sales growth. Working backwards from the RMB2.34375 billion target equity value, the 5x case requires annual revenue of RMB468.75 million, equivalent at RMB40,000 per card to 11,719 acceptances, or 2.44 times the base volume of 4,800. The 3x case requires RMB781.25 million in revenue, or 19,532 acceptances, 4.07 times the base level. At a 90% acceptance rate, the 5x case requires annual orders, supply and installation capacity of at least 13,022 cards. A sustainable selling price, viable contribution per card and expanding deliveries together underpin the achievable exit equity value.

### Linking annual deliveries to financing rounds

The multi-year expansion scenario connects financing with monthly procurement, installation and collection. In year one, monthly installations and acceptances are 500 and 400; in year two they rise to 750 and 675; in year three they reach 1,086 and 977 (90% acceptance, rounded down each month). Fixed cash expenditure is RMB5 million per month in years one and two, and rises to RMB10 million in year three's stress scenario. Hardware payment terms, per-card cost and customer credit terms remain unchanged, with initial investment of RMB50 million. New purchases follow each year's installation schedule; receivables from December acceptances are collected in the first month of the following year.

**Exhibit 15    Three-year deployment and follow-on financing scenario｜Illustrative assumptions; Unit: RMB10,000, cards**

| Item | Year 1 | Year 2 | Year 3 |
| --- | --- | --- | --- |
| Installed units (cards) | 6,000 | 9,000 | 13,032 |
| Accepted units (cards) | 4,800 | 8,100 | 11,724 |
| Annual revenue | 19,200 | 32,400 | 46,896 |
| Annual accepted-unit contribution less fixed expenditure | −240 | +3,720 | +2,068.8 |
| Equity injection | 1,300 | 0 | 1,000 |
| Lowest month-end cash (including injections) | 180 | 70 | 20.72 |
| Year-end balance (including advance for next year) | 1,040 | 1,258.08 | 20.72 |

Source: Author’s calculations using the assumptions stated in this scenario.

Under this plan, annual accepted units rise from 4,800 to 8,100 and 11,724, and the corresponding annual revenue from RMB192 million to RMB324 million and RMB468.96 million. Monthly cash continues to be calculated on a rolling basis: opening available cash plus receipts from prior-month acceptances and current financing, less the 70% manufacturing balance for current installations, the 30% advance for next month's installations, direct service expenses for current acceptances and fixed expenditure. The annual gaps between installations and acceptances are 1,200, 900 and 1,308 cards respectively, corresponding to hardware costs still tied up awaiting acceptance. Thus, even with RMB20.688 million of annual accepted-unit contribution remaining after fixed expenditure in year three, financing for expansion must still be assessed through the monthly schedule.

In this scenario, the end of year one requires an RMB5.4 million prepayment for first-month procurement in year two. With initial funding alone, cash would fall RMB12.3 million short in the first month of year two, so the model schedules a RMB13 million equity injection in December of year one. With fixed monthly expenditure rising to RMB10 million in year three and before the second injection, month 35 shows a cash shortfall of RMB9.3112 million. Providing the RMB7.4088 million advance at the end of month 36 for year four's first month increases the month-end shortfall to RMB9.7928 million. The second equity injection of RMB10 million is therefore scheduled at the beginning of year three. The injections are sized to the assumed month-end shortfalls; an actual financing budget also requires a buffer for intramonth timing differences and capital expenditure.

The RMB13 million due in month 12 cannot fund a payment already due in month 11. In the rolling model month 11 opens with RMB4.40 million. If RMB12 million of manufacturing costs and RMB6.60 million of support and fixed costs are paid first, the balance falls to negative RMB14.20 million; only the later RMB16 million customer receipt brings month-end cash back to positive RMB1.80 million. This is one intramonth ordering scenario, not the peak funding need for the three-year horizon. The one-year model stops prepaying for the next year in month 12; the rolling growth model continues. A positive month-end balance does not guarantee the ability to pay on each due date. Check funding settlement dates, committed short-term credit or an agreed change in payment sequence.

After year three reaches the delivery scale required for some exit sensitivities, further production still depends on available operating cash. Maintaining the year-three schedule of 1,086 installations and 977 acceptances a month gives monthly operating cash outflow of RMB892,000. If a payment of RMB7.8192 million is made in month 36 for the next month's production at the same scale, the original funding plan would end the year RMB203,200 short. Improving acceptance efficiency and cash turnover thus becomes important to sustaining production.

Raising the acceptance rate to 95% in years four and five would allow 977 monthly acceptances from 1,029 installations, maintaining annual acceptances of 11,724 and revenue of RMB468.96 million. Year three ends with the RMB7.4088 million prepayment required by this revised schedule. In years four and five, monthly receipts of RMB39.08 million cover manufacturing payments of RMB24.696 million, direct adaptation and support of RMB3.908 million and fixed expenditure of RMB10 million, producing net monthly inflow of RMB476,000. With the same payment terms and expense assumptions and continuing to prepay the next month's production, available cash at the end of year five would be approximately RMB11.6312 million. In this scenario, improving acceptance is central to sustaining cash flow. In practice, reducing advances, adjusting payment terms or obtaining additional financing can also support cash balance, with further fundraising affecting ownership and exit returns.

Assume pre-money valuations of RMB300 million and RMB400 million in the first and second follow-on rounds, respectively, with the fund retaining only the shares from its original investment. Its stake then decreases from 10% to 10% × 3 ÷ 3.13 ≈ 9.58%, and subsequently to 9.58% × 4 ÷ 4.10 ≈ 9.35%. Under this financing and ownership scenario, the exit equity value required for a threefold gross return is approximately RMB1.604125 billion. With zero net debt and non-operating asset adjustments and a net selling price of RMB40,000 per card, a 5x revenue valuation requires revenue of RMB320.825 million and at least 8,021 accepted cards; a 3x valuation requires revenue of approximately RMB534.71 million and at least 13,368 cards. Year five's assumed acceptances of 11,724 exceed the 5x requirement of 8,021, but fall 1,644 cards short of the 3x scenario. Financing prices and exit multiples materially affect the required operating scale. The earlier scenario using two rounds of 20% dilution each is a separate financing sensitivity.

Actual shareholder proceeds at exit depend on net debt, liquidation preferences and distribution priority, any exit discount, tax and carried interest. Returns are calculated using the dates on which sale proceeds are received. Assuming one initial investment and one final receipt, a threefold gross return equates to approximately 24.6% annualized over five years, or 17.0% over seven years. Investment returns thus depend on the achievable exit equity value, the time required to reach operating scale and additional funding in the interim.

<a name="section-12"></a><a name="user-content-section-12"></a>

<a name="section-15"></a><a name="user-content-section-15"></a>

## 08　Investment progression and risk mitigation

Commercialization creates records of customer orders, product delivery, acceptance and payment, reflecting real demand, deployment capability and revenue collection. Changes in balance-sheet items, revenue and cash flow provide preliminary evidence, while order-level and engineering records give a more direct basis for investment screening. For the three progression decisions below, start with the largest and delayed orders from the last two quarters. Confirm recognized revenue and receipts through end-user acceptance and bank transactions, then compare adaptation hours and direct deployment costs per unit at a second independent customer.

**Exhibit 16    Conditions for progressing, staging or pausing investment｜Suggested framework**

| Decision | Conditions | Next step |
| --- | --- | --- |
| Proceed to investment diligence | Independent customers have paid; same customer places a separate follow-on order; cross-customer deployment costs fall | Verify customer switching cost, funding budget and entry return threshold |
| Proceed in stages | Preliminary technical acceptance; limited evidence of paid repeat orders or reuse | Link follow-on funding to verifiable acceptance, cash receipts and engineering-hour targets |
| Pause | Unclear funding, unverified end-user demand, missing supply commitments or entry price above return threshold | Obtain independent evidence or revise contracts, credit terms, delivery milestones and funding terms before reassessing |

Source: Author’s suggested investment criteria.

Projects meeting conditions for independent paying customers, continued repeat purchases and declining deployment cost across accounts can progress to investment diligence after customer switching costs, budgets and the entry price are checked. For projects still validating deployment and only reaching preliminary technical milestones, further funding can be linked to actual acceptance, cash receipt and engineering-hour targets. Firm customer procurement commitments, staged delivery and payments, and supplier credit terms can also help control risk.

If operating projections remain materially below target return requirements or end-user demand, funding arrangements and supplier commitments still require confirmation, an investment can be paused. Reassessing the price and amount of investment, adjusting contracts and procurement credit terms or obtaining delivery evidence aligns investment risk with verifiable operating progress.

<a name="section-6"></a><a name="user-content-section-6"></a>

## Appendix I　Domestic and international peer groups

The study covers 12 Chinese companies or business units, of which 11 have comparable consolidated financial disclosures. Huawei Ascend is a technical reference for Atlas and CANN. Six international companies provide comparisons for accelerators, custom silicon, licensing and design tools. The sample focuses on chip products and related value-chain activities, with the financial analysis based on the 11 Chinese businesses for which consolidated statements are available. Pure algorithm companies and data-center operators are outside the sample.

Domestic peers are grouped for analysis by application: cloud (Cambricon, Hygon and Biren); edge and industrial (Intellifusion, Rockchip and Allwinner); automotive (Horizon Robotics and Black Sesame); and graphics, IP and diversified chips (Jingjia Micro, VeriSilicon and Fudan Microelectronics). Consolidated disclosures encompass multiple businesses, including Hygon's CPUs and DCUs, Jingjia Micro's graphics products, Fudan Microelectronics' other chips and VeriSilicon's design services and IP licensing. Revenue boundaries are defined using each company's actual business scope and separate disclosures of AI activities where available.

**Exhibit 17    Revenue grew broadly among Chinese peers while operating cash flow diverged｜2025 consolidated financial data; Unit: RMB million, %**

| Company | Revenue | YoY revenue growth | Gross margin | Operating cash-flow margin |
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

Sources: [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)[\[3\]](#user-content-ref-3)[\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9)[\[10\]](#user-content-ref-10)[\[11\]](#user-content-ref-11) Company 2025 annual reports; [Financial data table](data/company_financials.csv), [Source log](source_log.csv) (matched by source_id).

Median 2025 revenue growth among the 11 comparable domestic businesses was 54.4%; six reported negative operating cash flow. Hygon, for instance, achieved 56.9% revenue growth with a 14.6% operating cash-flow margin, while Cambricon's revenue grew 453.2% and operating cash-flow margin was negative 7.7%. Consolidated revenue growth and cash generation can diverge considerably, so the measures are best interpreted in conjunction with customer mix, business scope, delivery and collection records. Horizon used RMB2.505 billion of cash in operating activities; after including interest received and deducting income tax paid, net operating cash outflow was RMB2.106 billion. The latter figure is used to calculate its operating cash-flow margin in the table.

**Exhibit 18    Revenue growth, gross margin and operating cash-flow margin of international peers｜Consolidated results for each issuer's fiscal year; Unit: %**

| Company | Fiscal year-end | YoY revenue growth | Gross margin | Operating cash-flow margin |
| --- | --- | --- | --- | --- |
| NVIDIA | 2026-01 | 65.5% | 71.1% | 47.6% |
| AMD | 2025-12 | 34.3% | 49.5% | 22.3% |
| Broadcom | 2025-11 | 23.9% | 67.8% | 43.1% |
| Marvell | 2026-01 | 42.1% | 51.0% | 21.4% |
| Arm | 2026-03 | 22.8% | 97.5% | 31.0% |
| Synopsys | 2025-10 | 15.1% | 77.0% | 21.5% |

Sources: [\[13\]](#user-content-ref-13)[\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15)[\[16\]](#user-content-ref-16)[\[17\]](#user-content-ref-17)[\[18\]](#user-content-ref-18) Consolidated financial statements in company 10-K or 20-F filings; [Financial data table](data/company_financials.csv), [Source log](source_log.csv) (matched by source_id).

Among the international peer groups, NVIDIA's consolidated gross margin was 71.1% and operating cash-flow margin 47.6%, whereas Arm's were 97.5% and 31.0%, respectively. These figures reveal differences in sources of profit and expenditure between an accelerator hardware platform and a technology-licensing business. Gross margin is revenue less cost of revenue, divided by revenue; operating cash-flow margin is consolidated net operating cash flow divided by revenue. Results follow each company's actual fiscal year-end and disclosure scope. Synopsys' operating cash flow includes its discontinued software-integrity business while revenue is stated on a continuing-operations basis; its ratio is retained as a business-structure reference. The source_id in the underlying financial table links to the source log; accompanying files preserve the figures from consolidated statements. Consolidated financial performance informs business-model comparisons; specific accelerator products are evaluated against applicable segment disclosures or project-level cost analysis.

PDF pages for domestic consolidated income statements and cash-flow statements, respectively: Cambricon 102 and 106; Hygon 116 and 120–121; Jingjia Micro 88 and 92; Intellifusion 125 and 128–129; VeriSilicon 184 and 188–189; Fudan Microelectronics 104 and 108–109; Rockchip 83–84 and 86–87; Allwinner 77 and 81; Horizon 140 and 146; Black Sesame management discussion pp. 12 and 16, formal cash-flow statement p. 122; Biren 112 and 116. Printed pages (income and cash flow) in international filings: NVIDIA 51 and 55; AMD 58 and 62; Broadcom 48 and 50; Marvell 65 and 68; Arm 128 and 132; Synopsys 58 and 62.

<a name="section-3"></a><a name="user-content-section-3"></a>

## Appendix II　Estimating compute procurement

**Exhibit 19    Purchasing units and demand validation by customer type｜Cloud training, enterprise inference, devices and automotive**

| Customer/application | Measurement unit | Verifiable purchase/use records | Avoid double counting |
| --- | --- | --- | --- |
| Cloud training clusters | Accepted accelerator cards or systems | Cluster acceptance, expansion orders | Cards included in system price |
| Enterprise inference services | Instances meeting latency requirements | Paid calls and renewals | Customer service revenue and chip sales |
| Device brands and module suppliers | Actual installations | Device shipments and channel stock reduction | Module and chip duplication |
| Automakers and tier-one suppliers | Production models and configuration attach rates | Production schedule and settlement records | Design wins vs. actual sales volumes |

Sources: [\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)[\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6)[\[7\]](#user-content-ref-7)[\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9)[\[10\]](#user-content-ref-10)[\[11\]](#user-content-ref-11)[\[12\]](#user-content-ref-12) Peer annual reports and product materials.

For cloud training clusters, demand can be assessed through accepted cards or systems and subsequent expansion orders. Enterprise inference demand can be assessed through instances meeting service latency targets and paid usage. Device applications depend on installations and shipments, while automotive analysis focuses on vehicles in production and their configuration attach rates. Cambricon's annual report cites IDC's forecast of 1,117.4 EFLOPS of intelligent-computing capacity in China by 2027 (FP16 refers to 16-bit floating-point precision; one EFLOPS equals 10¹⁸ floating-point operations per second). To estimate additional cards, express target FP16 capacity and usable retained capacity after retirements on the same basis, then divide the incremental capacity gap by capacity per card. Actual inference throughput requires separate tokens-per-second testing. Using the appropriate unit, selling price and contractual role in each application distinguishes chips, systems and service revenue.

Sources: [\[1\]](#user-content-ref-1) [Cambricon annual report, p. 15, citing IDC](https://pdf.dfcfw.com/pdf/H2_AN202603121820526132_1.pdf#page=15); [\[2\]](#user-content-ref-2) [\[5\]](#user-content-ref-5) [\[6\]](#user-content-ref-6) [\[7\]](#user-content-ref-7) [\[8\]](#user-content-ref-8) [\[9\]](#user-content-ref-9) [\[10\]](#user-content-ref-10) [\[11\]](#user-content-ref-11) [\[12\]](#user-content-ref-12) Company periodic filings and product materials.

**Exhibit 20    Technical dependencies that affect delivery and cash collection｜From architecture design to field operations**

| Stage | Key constraint | Evidence to obtain | Potential impact |
| --- | --- | --- | --- |
| Architecture and design | IP licenses and tool compatibility | License scope, versions and renewal terms | Limits future product iterations |
| Fabrication and packaging | Yields, memory and packaging allocations | Wafer lots and confirmed lead times | Raises advances and inventory |
| System interconnect | Multi-node communication losses and recovery | Scaling efficiency and disruption records | Affects acceptance and final payments |
| Compilation and migration | Operator fallback and manual adaptation | Code differences and engineering hours | Reduces gross profit on subsequent projects |
| Operations and support | Stability after upgrades | Incident tickets and rollbacks | Raises long-term fulfillment costs |

Sources: [\[2\]](#user-content-ref-2)[\[11\]](#user-content-ref-11)[\[12\]](#user-content-ref-12)[\[13\]](#user-content-ref-13)[\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15)[\[16\]](#user-content-ref-16)[\[17\]](#user-content-ref-17)[\[18\]](#user-content-ref-18) Company product and platform descriptions.

Wafer delivery commitments, yields and production allocations in fabrication and packaging determine supply capacity and affect prepayment and inventory requirements. System interconnect efficiency and recovery from failures influence acceptance and collection of final payments. In compilation, migration and field operations, code differences, engineering hours and incident tickets can then be used to evaluate the reusable work and savings achieved in subsequent deployments.

## Appendix III　Models and diligence checklist

**Exhibit 21    Break-even accepted volume under different adaptation costs｜Illustrative assumptions, constant selling price; Unit: RMB/card, cards**

| Item | High customization | Base | Improved reuse |
| --- | --- | --- | --- |
| Net contract price | 40,000 | 40,000 | 40,000 |
| Hardware and manufacturing | 24,000 | 24,000 | 24,000 |
| Direct adaptation and support | 8,000 | 4,000 | 2,000 |
| Contribution per card | 8,000 | 12,000 | 14,000 |
| Break-even acceptances (cards) | 7,500 | 5,000 | 4,286 |

Source: Author’s calculations using the assumptions stated in this scenario.

With the same net selling price and manufacturing cost, direct adaptation and support costs fall from RMB8,000 per card in the high-customization case to RMB4,000 in the base case and RMB2,000 in the improved-reuse case. Contribution per card rises correspondingly from RMB8,000 to RMB12,000 and RMB14,000. At the same annual fixed expenditure, break-even accepted volume falls from 7,500 cards to 5,000 and 4,286. Improved reuse reduces the required volume by 714 cards relative to the base case, illustrating the effect of engineering savings on operating scale.

**Exhibit 22    Sensitivity of gross investment returns to exit equity value and ownership｜Illustrative assumptions; Unit: RMB million, %, multiples**

| Exit stake | 1,200 | 1,800 | 2,000 | 2,500 | 3,000 |
| --- | --- | --- | --- | --- | --- |
| 5.0% | 1.20x | 1.80x | 2.00x | 2.50x | 3.00x |
| 6.4% | 1.54x | 2.30x | 2.56x | 3.20x | 3.84x |
| 8.0% | 1.92x | 2.88x | 3.20x | 4.00x | 4.80x |
| 10.0% | 2.40x | 3.60x | 4.00x | 5.00x | 6.00x |

Source: Author’s calculations using the assumptions stated in this scenario.

After two financing rounds each diluting existing holdings by 20%, an exit equity value of RMB2 billion produces a 2.56x gross return for a 6.4% stake. In comparison, a final 8.0% stake at the same equity value would generate a 3.20x return. Financing dilution therefore directly affects the original fund's returns. At a 3x gross-return target, the former 6.4% case implies an entry post-money valuation ceiling of approximately RMB427 million, calculated as RMB2 billion × 64% ÷ 3. Financing and exit prices should be assessed on an equity-value basis, with enterprise value adjusted for net debt and non-operating assets before distributing proceeds according to shareholder rights.

**Exhibit 23    Cross-checking customer, engineering and supply records｜Suggested diligence procedure**

| Party to check | Issue to verify | Evidence required | Trigger to pause |
| --- | --- | --- | --- |
| End user | Actual models and workloads | Anonymized utilization logs, acceptance reports | Idle equipment alongside plans for expansion |
| Distributor | Title, return and exchange obligations | Closing inventory, returns and price-adjustment terms | Unconditional channel inventory returns |
| Software team | Software reuse at second customer | Release differences, engineering hours and tickets | Separate development for every deployment |
| Packaging/testing provider and foundry | Lead time and capacity commitment | Actual schedules, yields and advances | Only letters of intent; no binding supply commitment |
| Finance and legal | Timing of transfer of control | Contract side letters, acceptance records and bank transactions | Physical receipt substituted for contractual acceptance |

Sources: [\[11\]](#user-content-ref-11)[\[20\]](#user-content-ref-20) Biren's annual-report disclosures on revenue recognition and customer acceptance; diligence framework prepared by the author.

For example, end-user utilization logs and acceptance records can be reconciled against purchase orders. Distributor inventory, returns and price-adjustment arrangements help clarify channel risks, while software-version differences and engineering records indicate reuse across customers. Contract amendments, acceptance records and bank statements also help distinguish physical receipt from contractual acceptance and installments on an existing order from cash collected on new orders.

**Exhibit 24    Company financing at listing versus investor share-sale proceeds｜Biren's global offering and intended R&D allocation; Unit: HKD/share, shares, HKD100 million, %**

| Item | Disclosed amount | Implications for fund proceeds |
| --- | --- | --- |
| Offer price | HKD19.60/share | Offer price provides a reference at that date |
| Shares issued after over-allotment | 327,573,400 shares | Update fully diluted ownership |
| Net proceeds | 62.036 (HKD100m) | Funds for the issuer |
| Intended for R&D | 52.731 (HKD100m) | 85% of net proceeds; planned allocation |

Sources: [\[11\]](#user-content-ref-11) [Biren annual report, HKEX, PDF p. 44](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200045.pdf#page=44).

Biren's offer price was HKD19.60 per share, with 327,573,400 shares issued following the over-allotment. This issuance affects fully diluted ownership. Of net proceeds of HKD6.2036 billion, HKD5.2731 billion (85%) was intended for R&D. The allocation primarily supports the company's research program, while early shareholders' receipts depend on share-sale conditions, transaction volume and price.

### Research scope and methodology

Based on public information available by December 2026, this study examines growth-stage commercialization rather than ranking individual investments. Consolidated disclosures inform business-model comparisons, not market-share estimates. Customer identity, repeat purchases, collections and software reuse require transaction evidence.

Quarter-end balances are assessed separately from period cash flows. Biren customer disclosures and proposed use of proceeds follow the original reporting basis; Horizon's annual automotive segment and interim continuing operations are considered separately.

Customer costs, procurement, acceptance, financing and exit values are illustrative assumptions, informed by neither proprietary interviews nor performance testing. Contribution uses accepted cards; cash modelling includes unaccepted hardware, prepayments and collection delays without assuming subsequent disposal or recovery. Taxes, incremental capex, actual credit terms and liquidity buffers require further assessment.

The two financing sensitivities are independent; valuation multiples are illustrative. Actual investor proceeds depend on equity sale, net debt, distribution priority and taxes. The analysis is independent and does not constitute an investment recommendation.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [Cambricon — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202603121820526132_1.pdf)  2026-03-13

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [Hygon — 2025 Annual Report](https://pdf.dfcfw.com/pdf/H2_AN202604071821047983_1.pdf)  2026-04-08

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Jingjia Micro — 2025 Annual Report](https://static.cninfo.com.cn/finalpage/2026-04-24/1225166816.PDF)  2026-04-24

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

[9] [Horizon Robotics — 2025 Annual Report](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0430/2026043001830.pdf)  2026-04-30

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Black Sesame — 2025 Annual Report](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0427/2026042701016.pdf)  2026-04-27

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [Biren Technology — 2025 Annual Report](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200045.pdf)  2026-04-22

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

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [Cambricon — Q3 2026 report (unaudited)](https://static.cninfo.com.cn/finalpage/2026-10-24/1225620944.PDF)  2026-10-24

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [Biren — 2025 annual report (Chinese edition)](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200046_c.pdf)  2026-04-22

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [Horizon Robotics — 2025 results announcement (Chinese edition)](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0319/2026031900928_c.pdf)  2026-03-19

<a name="ref-22"></a><a name="user-content-ref-22"></a>

[22] [Horizon Robotics — 2026 interim report](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0930/2026093000842.pdf)  2026-09-30

## Related Exchange Filings

- [Horizon Robotics 2025 results announcement, HKEX (2026-03-19)](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0319/2026031900927.pdf), p. 3 (shipments and partner delivery share), p. 6 (group gross profit and R&D), p. 7 (segment revenue), pp. 8–9 (automotive gross margins and management adjustment).
- [Biren 2025 annual report, HKEX (2026-04-22)](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200045.pdf), printed pp. 43–44 (PDF pp. 44–45), IPO offering and customer concentration.

- [Cambricon Q3 2026 report, CNINFO](https://static.cninfo.com.cn/finalpage/2026-10-24/1225620944.PDF), PDF pp. 6–7, 11, period-end inventory, prepayments, payables and operating cash flow.
- [Biren 2025 annual report (Chinese edition), HKEX](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0422/2026042200046_c.pdf), PDF p. 137 (major customers and revenue), p. 139 (revenue-recognition policy).
- [Horizon Robotics 2026 interim report, HKEX](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0930/2026093000842.pdf), PDF pp. 11–14, continuing-operations revenue and gross profit.


## Image credit

[ROCK 5 Model B](https://commons.wikimedia.org/wiki/File:ROCK_5_Model_B.jpg) · Stang[ · CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped and resized. Single-board computer using China’s Rockchip RK3588 SoC with integrated NPU; edge AI illustration, not a data-center training card.
