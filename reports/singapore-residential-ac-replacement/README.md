# 新加坡住宅分体式空调换新：住户存量、年度需求与节电回报

Weltin Shao · 数据截至 2026 年 12 月

关键词：新加坡住宅 · 分体式空调 · 家庭持有率 · 设备换新 · 节电回收期 · 安装产能

[PDF](output/singapore-residential-ac-replacement-report-zh.pdf) · [Excel](output/singapore-residential-ac-replacement-model.xlsx) · [English](README.en.md)

## 01 结论与范围

**三条结论**

- 新加坡约有 122 万户居民家庭拥有空调。这是用 2023 年调查持有率推算的 2025 年规模，并非设备台数。按房型分别计算，结果也在约 122 万户附近。
- 每户主要系统按 12 年更换一次、持有空调家庭中 85% 使用研究范围内的分体机时，每年约有 8.63 万次换新机会。行业统计还包含首次安装，不能用总销量为这个情景“盖章”。
- 多联新机已须符合五勾能效标准，单联新机则可在四勾与五勾之间选择；自费购买时更关键的是同等制冷配置之间的实际差价。按 2026 年第四季度含税管制电价，每年少用 300 千瓦时，五年可少付约 467 新元；如果升级差价超过这个数，五年内不能只靠节电收回。

**方法**　把居民家庭数与全国及分房型持有率配对，分别测算存量，再用行业分体机需求检查年度换新量级。金额均为新元（SGD）。

<!--PAGE-->
## 02 市场的起点是住户，不是室内机数量

2025 年新加坡有 148.71 万户居民家庭，去年为 146.34 万户。<a href="#user-content-ref-1">[1]</a> 两间卧室各有一台室内机，可能共用一台室外机，也可能用两台独立室外机。住户调查只问家中是否有空调，不能把两间卧室算成两套系统。本文限定在受规制的单相非风管分体机，制冷量不超过 17.6 千瓦。<a href="#user-content-ref-10">[10]</a><a href="#user-content-ref-12">[12]</a><a href="#user-content-ref-14">[14]</a> 换新机会是一次家庭主要系统购买决定：不计首次装机、单换室内机、维修与扩容，也不把酒店、办公楼和非居民家庭并入。<a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a>

**按全国持有率推算。** 家庭空调持有率从 2012/13 年的 76.1%、2017/18 年的 79.7% 升至 2023 年的 81.9%。冻结最后一次调查的比率，用 148.71 万户乘以 81.9%，得到约 121.79 万户；它不是 2025 年重新调查的持有率。持有率如果相差 1 个百分点，结果就相差约 1.49 万户。<a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a>

### 不同住房的空调持有情况

单位：%；第三列为 2025 年住户结构，第四列为估算的有空调家庭数量（千户）

| 住宅类型 | 2023 年有空调 | 2025 年住户占比 | 有空调家庭 |
|---|---:|---:|---:|
| 组屋一至二房式 | 32.6 | 7.3 | 35.4 |
| 组屋三房式 | 70.4 | 16.6 | 173.8 |
| 组屋四房式 | 82.3 | 31.2 | 381.9 |
| 组屋五房式与执行组屋 | 89.4 | 22.1 | 293.8 |
| 公寓及其他公寓式住房 | 97.8 | 17.9 | 260.3 |
| 有地住宅 | 98.5 | 4.7 | 68.8 |
| 其他 | 未单列 | 0.2 | 0.0–3.0 |

资料来源：<a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a><a href="#user-content-ref-3">[3]</a>。以未取整户数计算合计；最后一类给出 0%–100% 持有率的机械边界。

按房型重算得到约 121.40 万至 121.70 万户，比直接推算低约 0.09 万至 0.39 万户。两种算法共用一次持有率调查，并非独立抽样验证。四房式组屋的持有率不及公寓，但因住户基数大，估算有空调的家庭多出约 12.15 万户。安装商更值得调查的，是这些大类住宅内的设备年龄与持有结构，而非单纯寻找持有率最高的房型。

<!--PAGE-->
## 03 更换周期决定年需求，行业销量检验量级

目标口径分体式占比和家庭设备年龄没有在上述调查中披露。本文按每个目标家庭的一套主要系统估算，在更新周期稳定、设备年龄较分散时，用“有空调家庭 × 分体式家庭占比 ÷ 换新周期”表示每年的家庭换新机会。该算法不适合据以预测某一个季度。若同期竣工的住宅集中更换，实际订单会更不均匀。<a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a>

### 三种更新速度

单位：年、%、千户次/年；前两项为情景输入，并非抽样调查值

| 情景 | 属于目标分体机范围的比例 | 换新周期 | 年度换新机会 |
|---|---:|---:|---:|
| 慢更新 | 75% | 15 年 | 60.9 |
| 参考 | 85% | 12 年 | 86.3 |
| 快更新压力测试 | 95% | 9 年 | 128.6 |

资料来源：<a href="#user-content-ref-1">[1]</a><a href="#user-content-ref-2">[2]</a> 住户与持有率；<a href="#user-content-ref-4">[4]</a> 为周期选择提供宽口径参照。周期和分体式占比均可替换。

新加坡温室气体清单把固定式空调的设备寿命设为 7–15 年，涵盖家用机、多联机和冷水机组。<a href="#user-content-ref-4">[4]</a> 因此 12 年是测试假设，不是“新加坡居民通常第 12 年换机”的调查结论。仅把参考周期从 12 年延至 15 年，其他不变，年度机会就从 8.63 万降至 6.90 万户次。

### 全国房间空调需求参照

单位：千台；包括首次购买及换新，不能与家庭换新户次相加

![新加坡房间空调需求按单联和多联分列](assets/chart-1-zh.svg)

资料来源：<a href="#user-content-ref-5">[5]</a> 日本冷冻空调工业会，2025 年 6 月版表 2，新加坡行（历史序列仅至 2024 年）。该行原表曾索引，原网址目前跳转到协会临时站；2022 年分项取整与公布合计差 1 千台。

该协会估计 2024 年新加坡房间空调需求约 10.5 万台，其中单联约 3.5 万台，多联约 7.0 万台。<a href="#user-content-ref-5">[5]</a> 不能把多联机按连接的房间数再乘一次。即使每户次只换一套并假设行业规模没有变化，快更新情景仍高于当年的全部需求，不适合作为备货基准。参考情景相当于旧年份行业总量的约 82%；由于年份、首次购买和非居民买家范围都不同，这不是换新率。尚无单独观测的年度住户换新量可供验证。

<!--PAGE-->
## 04 从全国机会到安装团队的订单

全国换机不等于一家企业可完成的订单。自 2025 年 4 月 1 日起，受规制的新售单联机至少四勾、多联机至少五勾，先前供货的库存有一年豁免。<a href="#user-content-ref-10">[10]</a><a href="#user-content-ref-12">[12]</a><a href="#user-content-ref-14">[14]</a> 先划出实际覆盖的安装范围，再区分多联新品（五勾为合规底线）和单联新品（四勾或五勾）。安装人员不足时，多投放广告也不能交付更多订单。

### 一家安装商的示例，不是行业份额

单位：户次/年；各比例、工班配置与工作天数均为经营情景

| 层级 | 从上一层扣除什么 | 参考结果 |
|---|---|---:|
| 所有家庭分体机换新（TAM） | 不含首次安装与扩容 | 86,270 |
| 可服务的五勾换新（SAM） | 覆盖 80%；其中多联占 60%（均为五勾），余下单联中 50% 选五勾 | 55,213 |
| 不考虑产能的获单机会 | 假设占可服务市场的 2% | 1,104 |
| 产能 | 2 个班组 × 每天 1 单 × 220 天 × 75% 有效排期 | 330 |
| 可实际交付（SOM） | 取获单机会与产能的较小者 | 330 |

资料来源：作者情景模型，Excel“Market”。m 为覆盖客群中的多联换新占比，q 为其中单联选五勾的比例，SAM＝TAM × 覆盖率 × [m＋(1−m)q]。m 和 q 均为假设，不用行业台数推导家庭占比；各层不能相加。

每个班组只要记录报修原因、是否需整套换机、房型、报价、成交情况和实际工时，就能用相同口径替换表中假设。比如成交意向足够而只能完成 330 单时，瓶颈在安装排期；若订单不足 330 单，则应先查有效询盘，而不是先扩编。参考情景中取得 SAM 约 0.60% 即可用满产能；2% 是市场份额假设，不是询价成交率。若 m 取 30%–90%、q 固定 50%，SAM 为 4.49 万–6.56 万户次。只有依据真实询盘才能选经营情景。

**不能直接报全国销售额。** 2024 年一项新加坡门店与网店调查发现，制冷量不超过 10,000 Btu/h 的单联机样品售价从 800 到 1,674 新元不等。<a href="#user-content-ref-8">[8]</a> 样本早于 2025 年新规，价格不是今天的平均安装合同额，单联报价也不能套到多联户。做金额预算应分开记录设备、拆装、管路和保修，按单联、多联与实际成交户数分别计价，再区分消费者支出和经销商收入。

<!--PAGE-->
## 05 节能溢价：家庭愿意多付多少

到期已决定换机的家庭，比较的是两套**在售、制冷量和服务范围相当**的新方案之间的到户价差。单联可比较四勾和五勾；多联应比较两套合规五勾设备的年度耗电量，而非把五勾本身当作升级。不是拿新机全价除以省电金额。2026 年第四季度新加坡家庭管制电价为每千瓦时 0.3116 新元（含消费税）；选择零售电力合约的家庭应改用自身账单的边际电价。管制价按季调整，把它保持五年是压力测试，不是电价预测。<a href="#user-content-ref-6">[6]</a><a href="#user-content-ref-11">[11]</a>

### 年度节电量如何改变回收期

单位：新元；增量报价示例为 300 新元，不是两款真实商品的价差

| 假设每年少用电 | 年节省 | 差价回收年数 | 五年可接受差价上限 |
|---|---:|---:|---:|
| 150 千瓦时 | 46.74 | 6.42 | 233.70 |
| 300 千瓦时 | 93.48 | 3.21 | 467.40 |
| 500 千瓦时 | 155.80 | 1.93 | 779.00 |

资料来源：<a href="#user-content-ref-6">[6]</a><a href="#user-content-ref-7">[7]</a><a href="#user-content-ref-11">[11]</a>；节电量为敏感性输入，不是只凭“五勾”即可达到的节电量。

![五年内不同年节电量可以覆盖的最高升级差价](assets/chart-2-zh.svg)

资料来源：同上。假设电价固定，不折现，不含维修差额。

同为 300 新元的差价，要在五年回本，至少每年少用约 193 千瓦时。看标签时先比较两套同等服务方案的年耗电量（千瓦时），再乘实际电价；不要直接抄标签上的年度电费。NEA 的空调标签按每天运行 8 小时、待机 16 小时测算。<a href="#user-content-ref-7">[7]</a> 只在周末开冷气的家庭不能把标准差值当作全年实际节省。若设备还能继续使用，提前换新则应另算：今天买新机与今后再买的净成本、原机剩余寿命、维修费用和实际节电量都要比较。

<!--PAGE-->
## 06 购机条件、数据缺口与复核

**哪些价差值得比较。** 气候券限五勾空调等合资格产品，且须在参与商户使用。<a href="#user-content-ref-9">[9]</a><a href="#user-content-ref-13">[13]</a> 登记并居住在组屋的公民或永久居民，以及登记并居住在私人住宅的公民可领取；同一登记地址的不同家庭共享一组最高 400 新元（300＋100），有效至 2027 年 12 月 31 日。资格不等于券余额。工作簿以现金为基准：两款同样可用券，券不减少其差价；仅一款可用券、且没有更好用途时，才按新增抵扣额调整差价，不把全国获券资格当作增量销量。

**换新还是新增。** 询价时应区分首次装机、增配房间、更换单个室内机和整套换新。做年度备货计划，优先获得上一轮安装年份和近期整套换新记录；做户均支出预算，抽取相同制冷量与室内机组合的到户报价；做节电承诺，核实使用时间、设定温度及真实耗电。销量校验和住户存量给出了量级，但没有回答某个品牌下一年会卖出几台。

**研究范围与说明。** 新加坡居民家庭以户主为新加坡公民或永久居民为界。事实按原统计期列示；持有率、分体式占比、更新周期、可覆盖比例、五勾偏好和工班能力承担不同作用。表中的假设不是概率区间。分房型精算使用未四舍五入的中间值；原始统计本身有取整。季电价、使用曲线、安装工时或政策发生变化时，应在 Excel 中替换输入重新计算。

## 资料来源

<a name="user-content-ref-1"></a>

[1] [SingStat · Resident Households](https://www.singstat.gov.sg/find-data/explore-data-themes/households/resident-households/latest-news-data)。2025 年居民家庭数；表列单位为千户。

<a name="user-content-ref-2"></a>

[2] [SingStat · Household Expenditure Survey 2023](https://www.singstat.gov.sg/files/a8aac6d0-0250-4804-bfb0-3712695cdf24.pdf#page=78)。2023 年家庭开支调查，图 5.6、5.8，印刷页 67、69。

<a name="user-content-ref-3"></a>

[3] [SingStat · General Household Survey 2025](https://www.singstat.gov.sg/files/29bce4c5-9d5d-4833-acb9-3ba8742f5adb.pdf#page=1)。2025 年综合家庭调查，住宅分类，第 1 页。

<a name="user-content-ref-4"></a>

[4] [Singapore National Inventory Document 2024](https://unfccc.int/sites/default/files/resource/Singapore%20NID%202024.pdf#page=59)。2024 年国家清单，第 115 页表 112。

<a name="user-content-ref-5"></a>

[5] [JRAIA · Estimates of world AC demand by country](https://www.jraia.or.jp/statistic/250620_World_AC_Demand_2025_j_ver3%28final%29.pdf#page=5)。2025 年 6 月版，第 4 页房间空调表；协会旧链接可能临时跳转。

<a name="user-content-ref-6"></a>

[6] [EMA · Buying at Regulated Tariff](https://www.ema.gov.sg/consumer-information/electricity/buying-electricity/buying-at-regulated-tariff)。2026 年第四季度家庭电价，含税与未税分列。

<a name="user-content-ref-7"></a>

[7] [NEA · The Energy Label](https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/household-sector/the-energy-label)。空调标签年度用电量与标准使用时间。

<a name="user-content-ref-8"></a>

[8] [IIEC for U4E · Retailer Survey of High-Efficiency Room Air Conditioner Models in Singapore](https://united4efficiency.org/wp-content/uploads/2025/03/Singapore-Retailer-Survey-Report-Final.pdf#page=17)。2024 年 10 月新加坡门店与网店调查，第 12 页图 2-11。

<a name="user-content-ref-9"></a>

[9] [NEA/PUB · Enhanced Climate Friendly Households Programme](https://www.climate-friendly-households.gov.sg/where-to-spend/products/)。五勾空调合资格，2026 年 7 月更新。

<a name="user-content-ref-10"></a>

[10] [NEA · Minimum Energy Performance Standards](https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/household-sector/minimum-energy-performance-standards)。家用分体机类别的最低能效要求。

<a name="user-content-ref-11"></a>

[11] [SP Group · Electricity tariff revision](https://www.spgroup.com.sg/about-us/media-resources/news-and-media-releases/Electricity-Tariff-Revision-for-the-Period-1-October-to-31-December-2026)。2026 年 9 月 30 日发布的第四季度电价公告。

<a name="user-content-ref-12"></a>

[12] [NEA · Enhancing Energy Efficiency Requirements of Home Appliances](https://www.nea.gov.sg/media/news/news/index/enhancing-energy-efficiency-requirements-of-home-appliances)。2023 年公告附表 1：2025 年起单联四勾、多联五勾，旧货豁免一年。

<a name="user-content-ref-13"></a>

[13] [NEA/PUB · Climate Voucher Terms and Conditions](https://www.climate-friendly-households.gov.sg/about/terms-cv/)。2026 年 7 月条款第 1–6 项及地址脚注。

<a name="user-content-ref-14"></a>

[14] [NEA · Revised MEPS circular](https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/circulars/circular-requirements-for-regulated-goods-under-the-energy-conservation-act-%28eca%291-with-effect-from-1st-april-2025.pdf#page=5)。适用 2025 年 4 月 1 日起的空调最低能效要求。

封面摄影：[Aaaatu，External units of air conditioners in Singapore](https://commons.wikimedia.org/wiki/File:External_units_of_air_conditioners_in_Singapore.jpg)，摄于 2024 年 2 月 1 日。[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；等比缩小、重新压缩，封面显示作裁切。照片保留原许可，仅用于说明设备形态。

## 图片来源与许可

[External units of air conditioners in Singapore.jpg](<https://commons.wikimedia.org/wiki/File:External_units_of_air_conditioners_in_Singapore.jpg>) · Aaaatu · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

新加坡住宅周边的空调室外机，2024 年拍摄，仅作示意。 等比缩放并重新压缩，封面展示作裁切。照片保留 CC BY-SA 4.0。
