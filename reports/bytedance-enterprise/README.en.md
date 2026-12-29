# ByteDance Enterprise Services: How Buyers in Mainland China and Overseas Choose

Author: Weltin Shao

Data as of: December 2026

Keywords: Enterprise software · Feishu and Lark · Volcano Engine · Model services · Digital advertising · Customer renewal

[中文](README.md) · [Download PDF](output/bytedance-enterprise-report-en.pdf) · [Main model workbook](output/bytedance-enterprise-model.xlsx) · [Supplemental calculations (Matured_Orders; Upgrade_Baseline sheets)](../../output/batch12-reader-response-scenarios.xlsx)

## 01 Three distinct business budgets

In mainland China, Wumart moved store-inspection updates from group chats into Feishu forms so head office could consolidate and follow up on them. [4] In Singapore, Lark’s annual pricing schedule states a subscription per employee seat. [2] These facts describe two sides of a collaboration purchase: the store seeks a clearer workflow, while procurement pays a software subscription. ByteDance also offers model and advertising services. Those purchases buy computation and ad delivery, respectively, so the case for repeat spending requires different evidence. [1][5][6][7]

### Three purchasing paths through ByteDance’s enterprise portfolio
Unit: product and billing basis

| Buyer | Product and market example | Return to validate |
| --- | --- | --- |
| Operations / IT | Feishu in mainland China; Lark in Singapore | Workflow time, active users and renewal |
| Technology / product | Volcano Engine and Ark in mainland China | Full cost per accepted task |
| Brand / merchant | Ocean Engine in mainland China; TikTok for Business internationally | Ad cost per incremental retained order |

Source: ByteDance portfolio [1], product documentation [2][5] and advertising platforms [6][7].

These products can appear in one procurement plan without belonging to the same contract. Volcano Engine’s terms name Beijing Volcano Engine Technology Co. and allow designated services to be delivered by affiliates under a particular arrangement. The mainland Ocean Engine site identifies a separate Beijing operator; Lark’s Singapore tax guidance names Lark Technologies Pte. Ltd. A regional buyer should record the contracting entity, currency and tax treatment per product, then reconcile these with its actual order. [6][8][9]

## 02 What a collaboration seat buys

Lark’s Singapore site quotes pre-tax US dollar prices. On annual billing, Basic lists at US\$6 per person per month and Pro at US\$12. For 120 seats held all year, subscriptions alone would cost US\$8,640 or US\$17,280. Google’s public US dollar schedule lists Workspace Business Starter and Business Standard at US\$84 and US\$168 per user per year on a fixed term. Annualising prices makes budgets comparable; storage, approvals, migration requirements and contract deliverables need a separate feature check. [2][3] Both are presented as public international software prices in US dollars, not as a Singapore buyer’s final invoice in local currency.

### Annual list-price cost for 120 seats
Unit: USD/year before tax and implementation

![Annual list-price cost for 120 seats](assets/reviewed-exhibit-01.en.svg)

Source: Lark Singapore annual pricing [2], Google standard USD annual terms [3]; 120 seats are illustrative.

A lower seat price does not guarantee lower cost per user who completes useful work. An organisation might license 120 people but have only 80 regular participants in the workflow. Lark Pro would then cost US\$144 a year per purchased seat and US\$216 per regular participant. For occasional readers, check which permitted access options the plan actually offers before assuming every role needs the most expensive tier.

## 03 Testing renewal value through a store workflow

A Feishu-published Wumart case describes a concrete change. Store managers previously sent inspection photos and updates into group chats, leaving head office to sift through messages. Standardised forms subsequently fed a shared table with progress tracking and reminders for incomplete tasks. The direct change was to the collection and retrieval of information. A buyer can test it by measuring time to close, follow-up messages, missed reports and rework in the same stores before expanding. [4] A Singapore retailer considering a similar workflow would need fresh observations of local tools, responsibilities and working weeks. The USD upgrade scenario below does not borrow staffing or cost assumptions from Wumart.

### How much usable time an upgrade must release
Unit: USD and minutes/person/week; illustrative

| Measure | Value | Method |
| --- | --- | --- |
| Subscription increment | US\$8,640 | 120 seats × 12 months × US\$6 |
| First-year configuration | US\$3,000 | Illustrative one-off |
| Regular users / working weeks | 80 / 48 | Benefits require actual use |
| Realisable share / hourly cost | 50% / US\$25 | Only time productively redeployed counts |
| Steady-state / first-year threshold | 10.8 / 14.55 min | Minutes saved per regular user per week |

Source: Lark list prices [2]; other values are illustrative. See Seats worksheet.

The upgrade premium compares Pro with an organisation already using Basic. If Basic handles inspections, moving the same workflow to Pro generates no additional saving. Identify a Pro-only entitlement or a binding Basic limit, then compare usable Basic and Pro in the same stores to measure upgrade-only time savings. Eight incremental minutes per active user per week frees 512 annual hours; valuing 50% as redeployable at US\$25/hour yields US\$6,400. Sixteen minutes yields US\$12,800 and a US\$1,160 first-year benefit. The 14.55-minute first-year hurdle values redeployable time, not cash payroll savings. Benefits are lower if spending cannot be eliminated or staff time cannot be put to productive use. [2]

## 04 How a model workload turns into an invoice

Volcano Engine is ByteDance’s enterprise technology platform in China; Ark offers access to models. [1] Take one specific tier for online inference with Doubao Seed-1.8: an input of up to 32 thousand tokens and an output longer than 0.2 thousand tokens costs RMB0.80 per million uncached input tokens and RMB8 per million output tokens. A token is a unit of text processed by the model. Shorter outputs, batch jobs and cache hits have different prices, so a quote needs to specify the model, tier and workload. [5]

### Token charges for an illustrative feedback-processing task
Unit: RMB; 100,000 tasks per month

| Component | Per call | Price/million tokens | Monthly cost, no retries |
| --- | --- | --- | --- |
| Uncached input | 10,000 tokens | 0.80 | 800 |
| Output | 500 tokens | 8.00 | 400 |
| Total | One call per task | — | 1,200 |

Source: Specified Ark Seed-1.8 tier [5]; workload and call lengths are illustrative.

Inputs are twenty times longer than outputs in this workload, yet the input bill is only twice the output bill. The lowest advertised input rate can therefore understate the effect of longer answers or multi-step processing. A pilot should record input and output length, retries and final outcomes by task. That reconciles the monthly invoice and shows whether a longer answer actually improves task acceptance.

## 05 Compare models on cost per accepted task

For a business organising after-sales feedback, the output worth buying is an accepted record that the operations team can use. Suppose there are 100,000 tasks a month and 5% need one additional identical-length call. The monthly model bill rises from RMB1,200 to RMB1,260. If 8% of tasks also need four minutes of review, at RMB60 per staff hour the review bill is RMB32,000.

### How human review changes cost per accepted output
Unit: RMB/month, before tax

| Cost item | Assumption or volume | Result |
| --- | --- | --- |
| Model calls | 105,000 × RMB0.012 | 1,260 |
| Human review | 8,000 tasks × 4 min | 32,000 |
| Workflow support and tooling | Assumed monthly fixed cost | 12,000 |
| Total cost / accepted tasks | 45,260 / 95,000 | 0.476 per accepted task |

Source: Named model tariff [5] and illustrative assumptions; acceptance rate is measured per task, not per call.

Holding other assumptions constant, increasing retries from 5% to 15% adds only RMB120 monthly. Moving the human review rate from 8% to 10% adds RMB8,000. For this workload, a model’s ability to reduce review on comparable feedback is therefore more material than a small discount per million tokens. A pilot can use a pre-labelled test set and separately record rework from errors that reach later stages. If material, that cost belongs in the model.

## 06 Advertising buys delivery, not guaranteed sales

Mainland China’s Ocean Engine offers marketplace brand advertising, lead generation and promotion for local merchants. TikTok for Business serves advertisers internationally. TikTok Ads Manager sets separate daily budget thresholds: more than US\$50 when a campaign-level budget is set and more than US\$20 at ad-group level. These are delivery settings, not the price of an impression or a promise of sales. Use local account terms, measurement conventions and invoices for comparisons across markets. [1][6][7]

### Three records can describe the same order
Unit: by transaction party

| Record | Meaning | Use |
| --- | --- | --- |
| Merchant sales record | Goods bought and ultimately retained | Net contribution after product, fulfilment and platform fees |
| Platform ad invoice | Media actually charged to the advertiser | Distinct from spending caps and attributed orders |
| Estimated incremental orders | Extra retained orders versus no campaign | Inform the next budget decision |

Source: Based on Ocean Engine and TikTok documentation [6][7]; incrementality test proposed by the author.

A purchase can be attributed to an ad even when the shopper would have bought anyway. A better test holds back comparable stores or areas, matches offers, promotions, stock and customer mix, then measures the difference after the return window closes. For lead-generation campaigns, join form submissions to qualified leads, visits and actual purchases in order. Otherwise the dashboard may be describing enquiries rather than incremental sales.

## 07 Allocate media budgets against incremental retained orders

For an illustrative Singapore merchant, suppose an actual campaign costs S\$3,000 and each retained order contributes S\$15 after merchandise, fulfilment, payment and platform fees. The campaign needs 200 incremental retained orders to cover media spending. The denominator is neither sales value nor the number of impressions. This local-currency example does not turn TikTok’s US dollar budget thresholds into revenue.

### Three incremental outcomes from the same media spend
Unit: SGD; contribution after S\$3,000 media spending

![Three incremental outcomes from the same media spend](assets/reviewed-exhibit-02.en.svg)

Source: Illustrative assumptions and calculations, Ad_Lift worksheet.

If the dashboard attributes 320 orders, first reconcile them to retained orders after the same refund observation window as the control-adjusted 150 incremental retained orders. Only if all 320 are retained and contribution is S\$15 each does the attributed calculation yield S\$1,800 versus a control-adjusted loss of S\$750, a S\$2,550 gap. If the 320 include immature or returned orders, S\$1,800 is only an upper bound and the gap is not clean attribution bias. Match order maturity, retention definitions and contribution before comparing equivalent periods or regions. See supplemental Matured_Orders.

## 08 Three different renewal decisions

For collaboration software, ask whether the old workflow can actually be retired. Duplicate entry and parallel licences can erase gains; start with a frequent process that has a clear owner. For model services, use one task set and acceptance standard to compare calls, review costs and latency, retaining samples and exports that make switching possible. For advertising, reallocate on shorter cycles, preserve control groups and record stockouts or temporary discounts that could explain an unusual result.

### Minimum evidence for each purchasing decision
Unit: by purchasing decision

| Budget | Approve initial test | Approve expansion |
| --- | --- | --- |
| Collaboration | Define incumbent workflow, seats and setup cost | Usable time released exceeds threshold at established stores |
| Model service | Set workload distribution and quality criteria | Full cost per accepted task beats the alternative |
| Advertising | Set audience, budget and holdout design | Incremental retained contribution covers media spend |

Source: Author’s procurement framework informed by product mechanics [2][5][6][7].

These services can be bought and exited separately. A longer collaboration contract makes exportable documents and workflows important before signing. Published model rates remain sensitive to output length and review rates. Media budgets move quickly, but causal measurement takes time. Assigning a named buyer and review date to each category is more useful than ranking all spending on one undifferentiated scorecard.

## 09 Outlook: where public evidence supports a decision

ByteDance’s enterprise products embody three distinct businesses. Feishu and Lark embed value in repeated employee workflows; renewal depends on whether useful improvements cover the licence premium. Ark divides model capacity into metered calls, but quality and review costs can matter more to a buyer than the API bill. Ocean Engine and TikTok for Business turn content reach into purchasable media, while a merchant’s return depends on incremental retained orders. Digital distribution connects the three; the reason customers pay again differs. [1][2][5][6][7]

Each purchasing decision has its own break-even test. In the examples, a first-year seat upgrade needs 14.55 minutes saved per active user each week; in the mainland model-service pilot, moving the review rate from 8% to 10% adds RMB8,000 per month, versus RMB120 for moving retries from 5% to 15%; in Singapore, S\$3,000 of advertising needs 200 incremental retained orders. Work logs, reviewed samples and holdout orders can therefore update three separate budgets without combining dissimilar currencies or returns.
## Scope and assumptions

This report uses public product terms, list prices and customer cases. Amounts are calculated from the buyer’s perspective; group and product-line revenue are not estimated. Models exclude taxes, financing and currency translation. Mainland model costs are expressed in RMB, Singapore merchant advertising scenarios in SGD, and the international software comparison at published USD list prices.

## Sources

[1] ByteDance. Products & Services. 未标日期 / undated. Lark; Feishu; Volcano Engine; TikTok For Business <https://www.bytedance.com/products-services?locale=en>

[2] Lark Singapore. Pricing Plans. 未标日期 / undated. USD prices excluding tax; annual billing; plan limits <https://www.larksuite.com/en_sg/plans>

[3] Google Workspace. Compare Flexible and Annual/Fixed-Term payment plans. 未标日期 / undated. USD price table, annual/fixed-term and flexible plans <https://knowledge.workspace.google.com/admin/billing/compare-flexible-and-annual-fixed-term-payment-plans>

[4] 飞书 / Feishu. 物美集团通过飞书实现门店精细化管理. 未标日期 / undated. 门店巡检与自动汇总 / Wumart store inspections <https://www.feishu.cn/content/wechat_post_8431>

[5] 火山引擎 / Volcano Engine. 豆包大模型1.8：模型能力与计费说明. 未标日期 / undated. 计费表：在线推理、输入≤32k、输出>0.2k <https://docs.volcengine.com/docs/ark/bytedance-seed-1-8?lang=zh>

[6] 巨量引擎 / Ocean Engine. 营销产品与投放场景. 未标日期 / undated. 商城品牌广告、巨量本地推；页脚运营主体 <https://www.oceanengine.com/products>

[7] TikTok for Business. About budgets for ads in TikTok Ads Manager. 2026-07. Daily budget thresholds for campaign and ad group <https://ads.tiktok.com/help/article/budget?lang=en>

[8] 火山引擎 / Volcano Engine. 产品及服务协议. 2026-11-27. 协议主体及产品服务安排 <https://docs.volcengine.com/docs/legal-agreements/products-and-services-agreement?lang=zh>

[9] Lark. Tax obligations FAQ. 未标日期 / undated. Singapore invoicing and GST <https://www.larksuite.com/hc/en-US/articles/495859761170-tax-obligations-faq>

## Image credit

**People sitting down near table with assorted laptop computers** — Marvin Meyer. Aspect-ratio crop and resizing. Shared workspace and devices, 2018; illustrative, not ByteDance or a customer site.

Original photo page: <https://unsplash.com/photos/people-sitting-down-near-table-with-assorted-laptop-computers-SYTO3xs06fU>

License: [Unsplash License](https://unsplash.com/license).

The photograph and its derivative retain the license above, separately from the research text. Editorial illustration only; no affiliation or endorsement is implied. Used as a licensed illustration for this report; not sold separately or compiled as a competing image service.
