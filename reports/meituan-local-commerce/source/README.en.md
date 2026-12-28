# Meituan Local Commerce: Delivery, In-Store Services and Unit Economics

Author: Weltin Shao

Data as of December 2026

Keywords: Local commerce · On-demand delivery · In-store services · Merchant marketing · Fulfilment cost · Unit contribution

[中文](README.md) · [PDF](output/meituan-local-commerce-report-en.pdf) · [Excel](output/meituan-local-commerce-model.xlsx)

## 01 What drove the recovery in profit

In the third quarter of 2026, Meituan’s Core Local Commerce segment reported RMB78.28 billion of revenue and RMB5.70 billion of operating profit, compared with revenue of RMB67.02 billion and an operating loss of RMB14.07 billion a year earlier. Operating profit improved by RMB19.78 billion against RMB11.26 billion of additional sales. The bridge requires both gross profit and operating expenses, as well as an account of which services contributed the new revenue. [1]

### Core Local Commerce operating bridge

Unit: RMB billion; expenses shown as positive outlays

| Item | Q3 2025 | Q3 2026 | Change |
| --- | --- | --- | --- |
| Revenue | 67.02 | 78.28 | +11.26 |
| Cost of revenue | 47.50 | 47.77 | +0.28 |
| Gross profit | 19.52 | 30.51 | +10.99 |
| Operating expenses | 33.59 | 24.80 | −8.79 |
| Operating profit | −14.07 | 5.70 | +19.78 |

Source: HKEX results, p. 2 [1]; changes calculated before rounding.

Gross profit contributed about 56% of the improvement, while lower operating expenses supplied about 44%. Management attributed the year-on-year turnaround to tighter marketing and operating leverage. The sequential picture was different: revenue rose 9.4% from Q2 2026, while operating profit edged from RMB5.67 billion to RMB5.70 billion and margin slipped from 7.9% to 7.3%. Seasonal promotions and higher incentives for users and couriers absorbed part of the benefit of scale. [1]

### Operating margin of Core Local Commerce

Unit: %

| Metric | Value |
| --- | --- |
| Q3 2025 | -21 |
| Q2 2026 | 7.9 |
| Q3 2026 | 7.3 |

Source: HKEX results, pp. 11 and 15 [1].

Core Local Commerce moved from RMB52.4 billion in operating profit in 2024 to a loss of about RMB6.9 billion in 2025. Following performance through strong and weak seasons will show how much of the latest recovery persists. [2]

## 02 How delivery revenue grew

Core Local Commerce reports delivery services, merchant services, product sales and other revenue separately. Its delivery-service revenue rose by RMB5.84 billion to RMB28.87 billion, accounting for about 51.8% of the increase in segment revenue. Merchant services remained the larger revenue category at RMB43.41 billion and spans several use cases. Delivery-service revenue measures service charges rather than the value of the goods ordered. [1][3]

### Revenue growth by category

Unit: RMB billion; Core Local Commerce segment

| Category | Q3 2025 | Q3 2026 | Increase |
| --- | --- | --- | --- |
| Delivery services | 23.04 | 28.87 | 5.84 |
| Merchant services | 40.13 | 43.41 | 3.28 |
| Product sales | 2.42 | 4.26 | 1.84 |
| Other (including interest) | 1.43 | 1.74 | 0.31 |

Source: HKEX results, pp. 2–3 [1]; differences calculated in RMB thousands before rounding.

Management described a falling mix of low-priced food orders, a year-on-year recovery in industry order value and a broader rollout of dedicated express delivery. Quick commerce expanded the range of use cases, including urgent pharmacy purchases and seasonal gifts. A buyer’s willingness to pay for speed depends on the occasion. At busy times, extra delivery charges may coincide with higher courier incentives; matching revenue and fulfilment costs for the same time slot gives a more useful view. [1][4]

## 03 Why redemption matters for in-store services

Delivery orders culminate in fulfilment. An in-store service often runs from search to purchase or booking, then to a visit and voucher redemption. Meituan reported continued growth in in-store, hotel and travel services and highlighted booking, queue management and membership integration. It reported more than 40 million higher-tier members and joint membership programs with over 2,000 brands. Those counts describe reach. A merchant still needs redemptions and repeat visits to assess whether the platform brought incremental customers. [1][4]

Consider a merchant that spends RMB20,000 on a campaign and records 2,000 valid redemptions. Each incremental redeemed order contributes RMB36 after variable costs and merchant-funded discounts on that order. If customers who would have visited anyway receive no extra merchant discount, or that cost is included in the RMB20,000, at least 556 incremental orders are needed to break even, 27.8% of redemptions. Deduct any extra merchant-funded discounts on existing demand outside the campaign budget from net contribution.

### Merchant campaign: the same redemptions, different incremental shares

Unit: Orders and RMB; illustrative assumptions

| Incremental share | Incremental orders | Net campaign contribution |
| --- | --- | --- |
| 20% | 400 | −5,600 |
| 30% | 600 | 1,600 |
| 40% | 800 | 8,800 |

Source: Author scenario. At baseline, net contribution = incremental orders × RMB36 − RMB20,000; treat extra merchant discounts as described above.

Paid orders, redemptions and first-time visits help describe customer journeys. To assess campaign impact, use randomized treatment and holdout groups, or comparable untreated customers matched on prior visit behavior. Over the same period, compare visits and net contribution across all channels. The groups’ changes relative to baseline help establish incremental effects; first-time status describes the customer. Also track later visits without extra subsidies.

## 04 What one delivery order can contribute

On-demand transactions include both food delivery and Instashopping, and merchants may use platform or self-delivery. [1][3] To assess a platform-fulfilled restaurant order, first fix the fulfilment model, then record transaction fees, delivery receipts, courier compensation, user incentives and other direct costs. The economics of this order are narrower than segment gross profit.

### Contribution from one platform-fulfilled order

Unit: RMB per order, except rate; illustrative assumptions

| Item | Base | Definition |
| --- | --- | --- |
| Order value for fee calculation | 35.00 | Basis for transaction fee |
| Merchant transaction fee | 1.75 | 35.00 × 5% |
| Delivery service receipts | 4.50 | Total collected by platform |
| Courier compensation | 4.10 | Includes courier incentives |
| Other variable costs | 0.55 | Processing, support, etc. |
| Platform-funded user promotion | 1.20 | Merchant discount excluded |
| Contribution per order | 0.40 | 1.75 + 4.50 − 4.10 − 0.55 − 1.20 |

Source: Author scenario, not company unit data. Receipts are before the modeled promotion; the platform-funded discount is deducted once.

Before the user promotion, the modeled order leaves RMB1.60 after direct costs. With a RMB1.20 promotion, RMB0.40 remains to cover fixed expenditure. If peak-period courier pay rises by RMB0.50 with receipts unchanged, contribution falls to negative RMB0.10. More orders do not improve the direct contribution of this activity if each additional order remains loss-making.

## 05 From a quarterly rebound to durable earnings

Both revenue growth and lower expenses supported the Q3 return to profitability. Delivery services supplied about half of incremental segment revenue. In-store services connect online discovery to offline visits through booking, ordering and redemption. The activities share users and merchants but depend on different things: delivery requires local fulfilment density, while in-store promotion must produce genuinely incremental visits. Segment margin captures the combined outcome, but capital allocation needs separate operating measures. [1][3]

A delivery operator can compare net receipts, courier cost, on-time delivery and repeat use by neighborhood and time slot to identify contribution-positive orders after incentives step down. A store should first estimate incremental orders across all channels with a comparison group, then calculate net campaign contribution. The 556-order threshold assumes the baseline cost and contribution; account for additional merchant discounts on existing orders if not already included, and recalculate the threshold. Growth is more likely to translate into operating profit where delivery density supports sustained incremental demand.

In the next quarters, track any increase in user and courier incentives alongside order mix. If membership and brand partnerships expand, test whether a redeemed visit leads to repeat business. Segment disclosures can establish the direction of travel; local order cohorts and controlled campaigns can establish whether the next unit of marketing or delivery investment pays off.

## Scope and methodology

The study examines delivery and in-store operations in mainland China. Financials use the disclosed Core Local Commerce segment in RMB. The delivery and merchant promotion models use illustrative inputs, not Meituan unit results.

## Sources

[1] [Results for the three months ended September 30, 2026](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1127/2026112700341.pdf). Meituan / HKEX, 2026-11-27. pp. 1–5, 8–11 and 13–16; Glossary.
[2] [Annual Report 2025](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0424/2026042400179.pdf). Meituan / HKEX, 2026-04-24. Printed pp. 10–12 and 27–30.
[3] [Offering memorandum: business and risks](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1104/2026110400265.pdf). Meituan / HKEX, 2026-11-04. Core Local Commerce: merchant delivery options, printed p. 71 (PDF p. 87); risk factors, printed pp. 20–22.
[4] [2026年第三季度业绩发布](https://www.meituan.com/news/NN261127296001055). Meituan, 2026-11-27. 外卖、闪购、到店业务及商户支持.

## Image credit

Meituan delivery rider at a traffic light in Daqing, China, 2024. TurnOnTheNight (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/). Resized and compressed; cropped to fit the cover display. Photo derivative remains under the same license. https://commons.wikimedia.org/wiki/File:Meituan_food_delivery_worker_waiting_for_green_light_20240426204533.jpg
