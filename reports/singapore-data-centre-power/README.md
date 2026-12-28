# 新加坡数据中心供电：能效与用电成本

作者：Weltin Shao

数据截至 2026 年 12 月

关键词：数据中心 · 电力使用效率 · IT 负载 · 制冷系统 · 批发电价 · 输电容量

[English](README.en.md) · [下载 PDF](output/singapore-data-centre-power-report-zh.pdf) · [主模型](output/sg-datacentre-power-model.xlsx) · [能效投资回收与节省额分配：补充测算（Singapore 工作表）](../../output/energy-infrastructure-scenario-supplement.xlsx)

## 01 新增容量如何转化为用电需求

2026 年 8 月，第二轮数据中心容量申请有四家运营商获暂定分配，合计 200 MW。[3] 其中，吉宝披露，裕廊岛 11 号项目的暂定容量为 50 MW，项目整体预计投资超过 10 亿新元。[11] 在进度表上，这 50 MW 属于上述 200 MW 的一部分；在资金预算中，10 亿新元是整体开发投资的量级。作为另一阶段的例子，同年 2 月，运营商 Nxera 已宣布其大士数据中心开业；新加坡电信的可持续发展报告披露，该项目规模为 58 MW。[7][10] 吉宝的项目体现了获选后待开发的容量，大士项目则代表已经建成并开业的设施。要判断新增需求何时出现在电表上，还需要知道变电接入、分期送电以及租户设备投运的时间。

新加坡能源市场管理局（EMA）披露，截至 2026 年 8 月，全国峰值用电需求为 8.6 GW；到 2031 年，预计为 9.9 至 13.0 GW。除了数据中心，半导体制造和电动交通等行业也会影响峰值，具体增幅取决于各项目投产时间。[4] 对选址而言，全国预测说明电网需要扩建，而决定一个机房能否按时接单的是其接入点能提供多大容量、何时可以送电。比较两个候选场址时，应把当地接入日期和首批客户设备进场日期放在同一张进度表上。

### 新增容量从暂定分配到实际开业

单位：兆瓦（MW）

| 项目 | 容量 | 阶段 |
| --- | --- | --- |
| 第二轮全部项目 | 200 | 四家运营商获暂定分配 |
| 吉宝裕廊岛 11 号 | 50 | 属于上行分配总量 |
| 大士数据中心 | 58 | 已于 2026 年 2 月开业 |

资料来源：[3][7][10][11] EDB / IMDA、Singtel、Keppel。

## 02 满载门槛与全年能效

PUE 是同一期间全站用电量与 IT 设备用电量的比值。全年 PUE 为 1.30，意味着 IT 每用 1 千瓦时，制冷、配电等辅助设施合计再用 0.30 千瓦时。按照这个口径，辅助设施占全站用电约 23%，而不是 30%。这个比例能帮助设施团队定位节能空间；若要衡量服务器完成了多少计算工作，还需另看实际业务产出。

新加坡资讯通信媒体发展局（IMDA）2024 年发布的路线图，目标是在十年内推动全行业在 IT 满载时达到 1.30 或更低的 PUE。第二轮新增容量项目的要求更严格：满载 PUE 不高于 1.25、取得规定的绿色建筑标志白金认证，且新增容量至少 50% 须通过合资格的绿色能源路径供电。[1][2] 能效降低的是每单位 IT 用电所需的辅助电量；能源来源则取决于另行落实的供应安排。项目计划应分别列出节电措施和绿色能源的交付条件。

大士数据中心公布的 1.25 也是满载设计值。[8] 设备陆续上架期间，冷机、水泵和不间断电源仍需维持服务，实际年度 PUE 取决于各负载区间的运行时间。比较场址或设备方案时，可以索取部分负载性能曲线，再用预期的逐时 IT 用电估算全年表现。既有机房也有较轻量的选择：IMDA 汇总的资料显示，机房运行温度每提高 1°C，制冷环节有望节电 2% 至 5%。其披露的本地试点用四个月逐步提高设定温度，累计升温 2°C，并持续检查设备稳定性。[1] 节电规模取决于制冷在全站用电中的比重，试点应同时记录冷机电表、机柜温度和服务中断情况。

### 满载 PUE 的三种含义

单位：全站用电量 ÷ IT 用电量

| 对象 | 满载 PUE | 性质 |
| --- | --- | --- |
| 全国路线图 | ≤ 1.30 | 十年行业目标 |
| 第二轮新增项目 | ≤ 1.25 | 项目准入上限 |
| 大士项目 | 1.25 | 运营商公布的设计值 |

资料来源：[1][2][8] IMDA、EDB 和 Nxera。

## 03 同等 IT 用电下，能效能省多少钱

假设 IT 额定功率为 10 MW，全年 8,760 小时，平均电力负载率为 70%，即 IT 电表显示的平均功率为 7 MW；这一负载率衡量用电功率，而非处理器忙碌的时间占比。年 IT 用电量为 6,132 万千瓦时。若全年 PUE 从 1.45 降至 1.25，全站用电量便从 8,891.4 万降至 7,665 万千瓦时。两种方案下，IT 用电相同；减少的 1,226.4 万千瓦时来自辅助设施，约占原全站用电的 13.8%。

按每千瓦时 0.20 新元的假设采购单价，上述节电量对应年采购支出减少 245.28 万新元。若第一步仅能将全年 PUE 从 1.45 降至 1.30，年节电 919.8 万千瓦时，价值 183.96 万新元；再从 1.30 降至 1.25，则另省 306.6 万千瓦时，价值 61.32 万新元。两步的收益可以与各自的施工报价、停机安排并列比较。最后 0.05 的改善是否值得追加投资，取决于它能否以足够低的成本实现。

### IT 负载相同，辅助用电随 PUE 下降

单位：吉瓦时/年（GWh）

![IT 负载相同，辅助用电随 PUE 下降](assets/chart-01.zh.svg)

资料来源：[2] PUE 定义；Weltin Research 情景模型，Model 工作表。

## 04 电价与合同容量如何影响账单

EMA 公布的统一电价（USEP）是批发市场的半小时电能价格。按月均值看，2026 年 1 月为每兆瓦时 118.6 新元，9 月升至 411.7 新元，11 月回落至 255.3 新元。[5][9] 对按市场价结算的电量，应把各半小时的用电量与当期价格相乘；若租户合同采用固定能源单价，则应按约定单价与转付条款核算。批发电价曲线最适合衡量未锁价部分的波动，终端用户支付的金额还取决于合同和输电收费。

### 新加坡月均批发电价，2025 年 1 月至 2026 年 11 月

单位：新元/兆瓦时

![新加坡月均批发电价，2025 年 1 月至 2026 年 11 月](assets/chart-02.zh.svg)

资料来源：[5][9] EMA / EMC；月均统一电价。

SP PowerAssets 自 2026 年 7 月起执行的费率表显示，高压大用户的合同容量费为每千瓦每月 14.21 新元；峰段和谷段的按量输电费分别为每千瓦时 0.74 和 0.08 新分，均不含消费税。[6] 本例预订的 15,000 kW 落在 12,751—25,500 kW 区间，按该档须在同一进线点配置三路或四路 22 kV 服务。[6] 假设每日匀速用电，现行费率按整年计算，则年容量费为 255.78 万新元。峰段为 07:00—23:00，共 16 小时，其余 8 小时为谷段；加权按量费为（0.74 × 16 ＋ 0.08 × 8）÷ 24＝0.52 新分/千瓦时。基准机房的按量输电费约为每年 46.24 万新元；改善能效后降至 39.86 万新元，另省约 6.38 万新元。将能源采购和上述两项输电收费相加，年支出从约 2,080.30 万降为 1,828.64 万新元，合计减少约 251.66 万新元；第 5 节回收期仅采用其中的采购节省 245.28 万新元。

既有合同维持 15 MW 时，容量费不变。对新接入用户，费率文件规定有初始五年约束期，期间不能下调合同容量，并对获准分步增加及约束期后的调整另有规定。[6] 因此，降低峰值最直接的经济价值往往出现在签约之前：若接入方案允许、最繁忙半小时的用电及必要冗余均可满足，少预订 1 MW 按现行费率每年可少付 17.052 万新元。运行中的节电项目应先用电表确认实际峰值余量，再判断合同何时允许作相应调整。

### 固定合同容量下的年度账单

单位：百万新元/年

| 收费项目 | PUE 1.45 | PUE 1.30 | PUE 1.25 |
| --- | --- | --- | --- |
| 能源采购 | 17.783 | 15.943 | 15.330 |
| 按量输电 | 0.462 | 0.415 | 0.399 |
| 合同容量 | 2.558 | 2.558 | 2.558 |
| 合计 | 20.803 | 18.916 | 18.286 |

资料来源：[6] SP PowerAssets 费率；Weltin Research，Model 工作表。

## 05 负载水平与收益归属如何影响投资回收

对相同的 0.20 点年度 PUE 改善，10 MW 示例机房在 40%、70% 和 90% 的平均 IT 电力负载率下，以每千瓦时 0.20 新元采购能源，一年可分别少付约 140.16 万、245.28 万和 315.36 万新元。若平均负载率维持 70%，但能源单价在 0.15 至 0.30 新元之间，年采购节省额则从 183.96 万变为 367.92 万新元。负载决定可节约多少电，合同价格决定每一度节电的价值。

### 电力负载和采购价格对年节省额的影响

单位：百万新元/年；列为采购单价（新元/千瓦时）

| 平均 IT 负载率 | 0.15 | 0.20 | 0.30 |
| --- | --- | --- | --- |
| 40% | 1.051 | 1.402 | 2.102 |
| 70% | 1.840 | 2.453 | 3.679 |
| 90% | 2.365 | 3.154 | 4.730 |

资料来源：[2] PUE 定义；Weltin Research，Sensitivity 工作表。

再假设改造需投入 600 万新元，每年增加维护支出 20 万新元，且全部能源采购节省额由投资方留存。在全年平均负载率持续为 70% 的情景下，简单回收期约为 2.66 年；持续为 40% 时，约为 4.99 年。若要求五年内回收资金，按相同单价和效率改善幅度，所需平均负载率约为 40%。上述情景分别固定负载水平，用于比较不同运营状态下的投资价值。

在租户按实际电费转付的合同中，节电可能首先体现为租户的账单下降。若全部采购费用均按实际电费转付租户且节省额归租户，业主就没有这项能源采购收益。若投资方只留存 50% 的采购节省额，在 70% 固定负载情景下，每年净收益为 245.28 万 × 50% − 20 万＝102.64 万新元，简单回收期延长至约 5.85 年。若仍要求五年回收，则投资方须留存至少（600 万 ÷ 5 ＋ 20 万）÷ 245.28 万≈57.1% 的采购节省额。实际签约前，应逐项确认改造出资、维护费用分担、节电收益归属及用电结算机制。

### 不同固定 IT 负载下的简单回收期

单位：年；采购价 0.20 新元/千瓦时，投资方留存全部节省额

![不同固定 IT 负载下的简单回收期](assets/chart-03.zh.svg)

资料来源：[2] PUE 定义；Weltin Research，Sensitivity 工作表。

## 06 结论与展望

新加坡数据中心在同一条增长路径上面临两类约束。一类发生在投产前：暂定容量只有经过接入、验收和送电，才能支持客户设备；另一类发生在投产后：租户上架决定 IT 用电量，部分负载能效与合同条款共同决定电费。对新增项目，最有价值的进度更新是每一期可供电的日期、已签客户可承诺的初始功率，以及绿色能源何时开始交付。对既有机房，更有用的是把全年 IT 电表、进线电表和分时账单对齐，找出用电持续偏高的运行区间。

在本研究的 10 MW 情景下，年度 PUE 改善 0.20 点，70% 平均 IT 负载率带来的年采购节省约为 245 万新元；若上架仅达到 40%，则约为 140 万新元。这个差额说明，评估改造时应将租户上架计划和节电收益分配条款放在同一份投资测算中。以各年实际负载测算采购节省额，再乘以投资方约定的留存比例、扣除增量维护费，逐年累计净现金流；首次达到 600 万新元的时点才是该分期情景下的回收时点。随着第二轮项目陆续推进，可以依次跟踪正式接入、实际送电、租户设备投运、年度 PUE 与合资格绿色能源交付。项目披露越接近这些可计量的节点，下一轮成本判断就越可靠。

## 研究范围与说明

本报告根据公开资料撰写，范围限于新加坡。批发电价序列截至 2026 年 11 月。机房规模、负载率、年度 PUE、采购价和改造成本均为演示假设。输电测算使用 2026 年 7 月起的费率作全年模拟，未计消费税、其他电力市场及零售费用、无功与超约收费、融资及绿能溢价。固定负载情景按全部采购节省额留存计算简单回收期；第 5 节另设 50% 留存情景，不计其他资金收益。

## 资料来源

[1] IMDA，《[Green Data Centre Roadmap](https://www.imda.gov.sg/-/media/imda/files/how-we-can-help/green-dc-roadmap/green-dc-roadmap.pdf)》，2024-05。定位：pp. 7–8; industry roadmap and Tropical DC case。

[2] EDB / IMDA，《[Launch of second Data Centre – Call for Application](https://www.edb.gov.sg/content/dam/edb-en/about-edb/media-releases/news/launch-of-second-data-centre-call-for-application/Launch%20of%20second%20data%20centre-call%20for%20application.pdf)》，2025-12-01。定位：para. 4, Sustainability (a)(i)–(iii) and (b)。

[3] EDB / IMDA，《[Four data centre proposals selected as part of second Data Centre – Call for Application](https://www.edb.gov.sg/en/about-edb/media-releases-publications/four-data-centre-proposals-selected-as-part-of-second-data-centre.html)》，2026-08-21。定位：opening paragraph, provisional allocation。

[4] EMA，《[Five-Year Energy Infrastructure Plan to Meet Unprecedented Future Demand](https://www.ema.gov.sg/news-events/news/media-releases/2026/five-year-infrastructure-plan-to-meet-unpredecented-future-demand)》，2026-10-26。定位：para. 2 (August 2026 actual peak and 2031 projection)。

[5] EMA / EMC，《[Average Monthly Uniform Singapore Energy Price (USEP), 2005–2026](https://www.ema.gov.sg/content/dam/corporate/resources/statistics/files/pdf/Average%20Monthly%20USEP%20%28as%20of%20Nov%2026%29.pdf.coredownload.pdf)》，2026-12-02。定位：p. 1, 2025 and 2026 rows; through November 2026。

[6] SP PowerAssets，《[Transmission Service Rate Schedule](https://www.spgroup.com.sg/dam/jcr:ed6d35eb-7bb5-450c-8386-b61f0cc13142/Transmission%20Service%20Rate%20Schedule%20(effective%20from%201%20Jul%202026).pdf)》，2026-07-01。定位：section J, table 9 (PDF p. 7); footnote 3 (p. 8); §§3.1–3.3 (pp. 10–13); effective 1 July 2026。

[7] Singtel，《[Nxera opens Singapore’s highest power-density, most energy efficient and multi-tenanted data centre, accelerating AI innovations](https://www.singtel.com/about-us/media-centre/news-releases/nxera-opens-data-centre)》，2026-02-09。定位：announcement, DC Tuas opening and capacity。

[8] Nxera，《[Singapore – DC Tuas](https://www.nxera-dc.com/our-reach/singapore-dc-tuas)》，accessed 2026-12-28。定位：opening description; PUE at full load。

[9] EMA，《[What is Uniform Singapore Energy Price (USEP) and how is it determined? Does EMA regulate the USEP?](https://www.ema.gov.sg/resources/faqs/electricity/electricity-prices/what-is-uniform-singapore-energy-price-usep-and-how-is-it-determined-does-ema-regulate-the-usep)》，2023-07-31。定位：definition of half-hourly wholesale price。

[10] Singtel，《[Singtel Sustainability Report 2026](https://cdn2.singteldigital.com/content/dam/singtel/investorRelations/annualReports/2026/SR26.pdf#page=59)》，FY2026。定位：p. 59, Digital InfraCo, DC Tuas case。

[11] Keppel / SGX，《[Keppel awarded 50 MW new data centre capacity under Singapore’s second Data Centre Call for Application](https://links.sgx.com/1.0.0/corporate-announcements/P2ZU4VTTMMXF1H54/)》，2026-08-21。定位：SGX announcement, attached media statement, p. 1, first two paragraphs。

## 图片来源

PLP2016 · [PLPPowerPlant.jpg](https://commons.wikimedia.org/wiki/File:PLPPowerPlant.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。 新加坡裕廊岛上的发电设施。 图片等比缩小并压缩，未经裁切。
