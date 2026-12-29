# 新加坡公寓共享充电：设备需求、利用率与投资回收

作者：Weltin Shao

数据截至 2026 年 12 月

关键词：私宅公寓 · 共享充电 · 交流充电桩 · 管理委员会 · 利用率 · 设备采购

[English](README.en.md) · [下载 PDF](output/singapore-condominium-ev-charging-report-zh.pdf) · [Excel 研究模型](output/singapore-condominium-ev-charging-model.xlsx)

**三条结论**

- 2026 年 11 月底，新加坡有 80,323 辆纯电动汽车，占同类汽车存量约 12.4%。新注册汽车中的电动车占比更高，但不能拿新增占比来推算某座公寓夜间会有多少车充电。

- 以约 26.6 万个公寓及其他私人公寓型住宅居民家庭为起点，参考情景得到约 2,443 个共享充电点的总需求当量。扣除已有供给、场地和当年审批限制，一年可服务约 427 个，并非已下订单。

- 在四个接口共用 14.8 kW 的示例中，八年回本要求全场平均每天售电约 72 kWh。满车位不等于满功率：预约、占位和电表数据要一起看。

用陆路交通管理局的汽车存量和充电点统计校验市场边界，再从住户用电量推算充电点需求，以共用功率和售电毛贡献测算场站收支。

## 01 新车增长很快，公寓车位要看存量

2026 年上半年，新加坡约 63% 的新注册汽车是电动车，2025 年约为 45%。这描述当期购车选择。到 2026 年 11 月底，陆路交通管理局（LTA）统计的 648,481 辆汽车中，纯电动汽车有 80,323 辆，占 12.4%；同一表中的插电混动、出租车和商用车分别统计。对公寓管理委员会而言，已入住的车主会在哪充电，比全国新增车辆比例更能判断购桩时机。[1][3]

### 图1　纯电动汽车保有量

单位：辆；不含插电混动、出租车及免税车辆

![图1　纯电动汽车保有量](assets/chart-1-zh.svg)

资料来源：[1] LTA M09，第 1 页，Cars / Electric。

### 表1　充电点总量与公众可使用数量

单位：充电点；发布值有取整

| 日期 | 全岛 | 公众可使用 | 私人使用 |
| --- | --- | --- | --- |
| 2026 年 3 月 | 30,500 | 12,100 | 18,400 |
| 2026 年 4 月 | 31,400 | 12,300 | 19,100 |
| 2026 年 8 月 | 34,700 | 12,600 | 22,100 |

资料来源：[2] 截至 2026 年 8 月 31 日的仪表板，第 2 页。私人使用包括公寓、车队场站及有地住宅。

政府到 2030 年部署 6 万个点的目标，按场所分成公共停车场 4 万和私人场所 2 万。表中是按谁可使用来划分：例如商业商场的公共充电点可以位于私人物业。同样，8 月的 22,100 个私人使用点也不能用来判断私人场所是否已达到 2 万个点的目标，更不能据此估算公寓还有多少订单。组屋住户有另一套公共停车场网络，也不属于私宅管理委员会的采购范围。[2][4][7]

## 02 从住户售电需求换算设备采购量

统计局记录 2025 年居民家庭 148.71 万户，其中 17.9% 住在公寓及其他公寓型住宅，77.2% 住在组屋。两项已取整的统计相乘，前者约 26.6 万户，不是车位数、物业数或私宅充电用户数。我们先估算其中以本地充电为主的纯电动车数，再用每天售电量与单点可承担的服务量换算需配置的接口数。[5]

### 表2　住户需求到一年可服务设备量

单位：百分比、kWh/日及充电点当量；三列皆为假设情景

| 条件或结果 | 审慎 | 参考 | 较高 |
| --- | --- | --- | --- |
| 有纯电动车住户占比（%） | 4 | 8 | 12 |
| 其中以物业充电为主（%） | 45 | 65 | 80 |
| 每车每日在场用量（kWh） | 5 | 6 | 7 |
| 每个点设计日供电量（kWh） | 30 | 34 | 40 |
| 总点数当量（含既有供给） | 799 | 2,443 | 4,472 |
| 未获满足 / 当年可实施 | 30% / 20% | 50% / 35% | 65% / 50% |
| 一年可服务点数当量 | 48 | 427 | 1,453 |

资料来源：[5] 家庭分母；其他比例与单点供电均为 Model 假设，不是行业实测。

参考情景中，约 21,295 户各有一辆纯电动汽车，65% 主要在物业充电；每辆车每天在家充 6 kWh，合计约 8.31 万 kWh。每点日供 34 kWh，得到约 2,443 个总点数当量。若当中一半需求已有供给、其余需求 35% 能在一年内落实审批、场地及供电条件，增量约为 427 个。住宅有多辆车、租户没有参与调查，都会改变结论。

34 kWh/点/日是规划服务能力假设，不是实测销量。后文四接口站点在 24% 利用率下，平均每点每天仅售电 21.312 kWh；要达到 34 kWh，利用率须约为 38.3%。若采用 21.312 作换算分母，同一日需求对应约 3,897 个总当量和 682 个年度可服务当量，而不是另外产生了消费者。须结合晚间同时充电、预约失败和等候时间决定配置量。

设备商不能直接拿走这 427 个点。若一年接触 50 个不同物业，40% 进入有效报价，30% 中标、每单 4 个点，则约 24 个点；低于团队上限 32 个。以每点设备价 2,000 新元测算，年设备收入 4.8 万新元，不包括布线、平台收入或后续电费。不同物业的续签和分期扩建须逐项去重。

## 03 站点有四个接口，不代表每刻都能供四份功率

以一个已有停车场为例，假设四个 7.4 kW 接口共用 14.8 kW 的站点容量。全年理论可交付电量为 14.8 × 8,760，即 129,648 kWh，而不是按四个满功率接口算出的两倍。利用率定义为全站实际售电量除以这个上限，并非占位的车数、插枪时长或接口名牌功率的利用率。

### 表3　四接口站点的营业现金流与回收期

单位：不含税新元；站点不计补贴

| 项目 | 审慎 | 参考 | 较高 |
| --- | --- | --- | --- |
| 售电 / 购电价（新元/kWh） | 0.42 / 0.26 | 0.45 / 0.24 | 0.48 / 0.22 |
| 初始安装总额（新元） | 25,000 | 20,000 | 16,000 |
| 全站利用率（%） | 12 | 24 | 40 |
| 全年售电（kWh） | 15,558 | 31,116 | 51,859 |
| 运营现金（新元/年） | -526 | 3,350 | 9,787 |
| 简单回收期（年） | 无法回收 | 5.97 | 1.63 |
| 八年回收所需利用率（%） | 35.4 | 20.2 | 13.1 |

资料来源：工作簿 Model。价格、功率分配、成本及利用率均为项目假设。

参考情景每售 1 kWh 收 0.45 新元；以 93% 交付效率购入的电费为 0.24 ÷ 0.93，再扣 0.02 交易费用，每度电贡献约 0.172 新元。售电约 31,116 kWh，扣 2,000 新元固定运维后，全年运营现金约 3,350 新元。初始全场投入 2 万新元，简单回收约 5.97 年。这里是运营商的全站账，不能再加上设备商的 4.8 万新元订单收入。

按上述价格，只要达到约 9.0% 利用率即可覆盖运营费用，但要八年收回资本，需要 20.2%，相当于全站每天约 71.7 kWh，或平均 3.59 次、每次 20 kWh 的充电。两个阈值之间，运营不亏，投资回收仍过慢。

若物业改造另需 1 万新元公共工程费用（假设），全场投资由 2 万升至 3 万新元，其他参数不变，八年回收门槛升至日均 91.6 kWh、25.8% 利用率。同样 24% 利用率下，回收期从 5.97 延长至 8.96 年，不再达到目标。报价须分清原有安装费用、额外配电及其他公共工程，并按实际合同确定 MCST 和运营商分别承担什么；增加接口本身并不能提高共享功率上限。

## 04 什么时候加桩，什么时候先调整使用规则

假设一座公寓的充电位晚间排队，但整月日均售电只有 50 kWh。若主要问题是充满后整晚占位，多装四个接口可能只是多四个被占用的车位。先统计排队时段、已充满占位分钟数、每次交付电量和被拒绝的预约，再比较限时预约、移车规则或扩容。平均用量偏低，也不排除个别时段容量不足。

### 图2　同一费率下，回收期随利用率改变

单位：年；2 万新元期初投资、每年 2,000 新元固定开支

![图2　同一费率下，回收期随利用率改变](assets/chart-2-zh.svg)

资料来源：工作簿 Sensitivity；购售电价、效率固定。虚线为八年目标。

旅客临时补电看重速度，固定住户更在意第二天早上能用车。管理委员会可先收一个完整计费周期的夜间曲线，与居民承诺使用频次对账；在 71.7 kWh 的参考门槛附近，分别重算收费折扣、购电合同到期及额外公共工程（底表 addcapital）；若用量集中在两三晚，还需按时间窗口检查可交付功率。地下停车场还要先确认移动网络能否支持支付及远程运维，实地核实而非采用全楼平均覆盖。[8]

陆路交通管理局的共用充电桩补助只适用于符合条件的私宅公共区域；按住宅车位数 1% 向上取整计算补助点数上限。计划至 2026 年 12 月 31 日或累计支持 3,500 个桩止，以较早者为准。以 140 个住宅车位为例，上限为 2 个，并非四个接口都能获批。没有批准函就先按零补助谈合同。跟踪下一次业主表决、使用数据和实际扩容报价，比把 2030 年全国目标拆给单个物业更有用。[6][7]

## 研究范围与说明

聚焦新加坡既有非有地私人住宅的共享交流充电改造，以分层地契物业管理机构（MCST）或其运营商为采购方。组屋公共停车场、商业快充、车队、独立有地住宅和新楼法定预留不纳入销售测算。一个点指一台可同时为一辆车交付电量的接口；功率受场站合同和调度约束。居民家庭为统计代理，不能覆盖所有非居民租户。所有价格均为不含商品与服务税的新元假设；不计补贴、融资及残值。

## 资料来源

[1] [LTA · Motor vehicle population by type of fuel used](https://www.lta.gov.sg/content/dam/ltagov/who_we_are/statistics_and_publications/statistics/pdf/M09-Vehs_by_Fuel_Type.pdf) · snapshot to 2026-11-30 · M09 p. 1, Cars: Electric and total; excludes tax-exempt and RU plates

[2] [LTA · Electric vehicle dashboard](https://file.go.gov.sg/evdashboard.pdf) · data as of 2026-08-31 · p. 2, No. of EV Charging Points, March–August 2026; categories by accessibility; chart labels rounded

[3] [Singapore Public Sector Outcomes Review · Transport](https://www.spor.gov.sg/transport/) · updated 2026-12-22 · Meeting Singapore’s climate goals; August points and 1H26 new registrations

[4] [Ministry of Transport · Deployment of EV Charging Infrastructure in New Towns](https://www.mot.gov.sg/news-resources/newsroom/deployment-of-ev-charging-infrastructure-in-new-towns/) · 2026-05-06; March count · ministerial reply, para. 1; 2030 targets by premises

[5] [SingStat · Resident households, latest data](https://www.singstat.gov.sg/find-data/explore-data-themes/households/resident-households/latest-news-data) · 2025 survey, checked 2026-12-28 · Number of resident households and distribution by dwelling type

[6] [LTA · Charger Grants](https://www.lta.gov.sg/content/ltagov/en/industry_innovations/technologies/electric_vehicles/charger_grants.html) · scheme terms checked 2026-12-28 · ECCG eligibility, co-funded components and application procedure

[7] [Ministry of Transport · Electric vehicles](https://www.mot.gov.sg/what-we-do/green-transport/electric-vehicles/) · checked 2026-12-28 · EVCA safeguards; condo voting; HDB carpark coverage

[8] [MOT · Telecom coverage gaps in private estates](https://www.mot.gov.sg/news-resources/newsroom/addressing-telecommunications-coverage-gaps-in-private-estates-limiting-electric-vehicle-charger-deployment-and-measures-to-address-connectivity-gaps/) · 2026-10-07 · EV operator deployment considerations and in-building coverage

## 图片来源

[EV Charging Stations in Singapore 20240929 143136.jpg](https://commons.wikimedia.org/wiki/File:EV_Charging_Stations_in_Singapore_20240929_143136.jpg) · ZKang123 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · Scaled to fit; JPEG recompressed and metadata stripped. The used photo retains its original license; no endorsement implied.
