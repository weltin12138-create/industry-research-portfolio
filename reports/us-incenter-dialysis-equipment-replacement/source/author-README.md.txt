# 美国中心血透设备：登记站位与替换需求

**Weltin Shao**

关键词：血液透析、透析站位、设备存量、更新周期、机构采购、可服务市场

![德国拍摄的血液透析设备](assets/cover.jpg)

**结论：** CMS的Medicare登记清单内，50州和华盛顿特区有6,897家机构申报中心血透，共129,303个站位。按参照条件，该登记范围每年约12,826台设备当量周转；不是全美设备普查或订单。[\[1\]](https://data.cms.gov/provider-data/dataset/23ew-n7w9) [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv)

**方法：** 逐机构核对医保认证编号、服务类型和地区，分开计算单一服务与混合服务机构；再用厂商资料、已授标采购及地方扩建文件检验模型边界。[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2) [\[4\]](https://freseniusmedicalcare.com/content/dam/fresenius-medical-care/global/en/04_media/pdf/publications/2025/FME_Annual_Report_2025_EN.pdf#page=87) [\[5\]](https://api.usaspending.gov/api/v2/awards/CONT_AWD_36C26026F0087_3600_36C10G22D0012_3600/) [\[6\]](https://doh.wa.gov/sites/default/files/legacy/Documents/2300/2021/EvalCN21-67.pdf#page=1)

**更新日期：** 2026年12月。封面实拍：Florian Rettner，德国，2010年，公有领域；仅作设备示意。[\[8\]](https://commons.wikimedia.org/wiki/File:Dialyseger%C3%A4t_5008.jpg)

---

## 7,471条机构记录，哪些属于目标市场？

美国医疗保险和医疗补助服务中心（CMS）发布Medicare登记机构清单。本次文件在2026年10月22日修改，10月28日发布，下次计划更新为2027年1月20日。每个六位认证编号（CCN）仅出现一次；按地址合并会误伤同址不同认证机构，因此保留原编号和地理码。[\[1\]](https://data.cms.gov/provider-data/dataset/23ew-n7w9) [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

| 清单口径 | 机构数 | 申报站位 |
| --- | ---: | ---: |
| 全部地区 | 7,471 | 132,479 |
| 50州及华盛顿特区 | 7,409 | 130,763 |
| 其中：提供中心血透 | 6,897 | 129,303 |
| 其中：不提供中心血透 | 512 | 1,460 |
| 另列：五个美国属地 | 62 | 1,716 |

单位：家、个。前两行不是相加项；属地指美属萨摩亚、关岛、北马里亚纳群岛、波多黎各、美属维尔京群岛。本期62家属地机构均申报提供中心血透。[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv)

### 服务标记与营业状态是两件事

仅保留 Offers in-center hemodialysis = Yes。兼做腹膜透析或居家血透培训者不整家剔除；明确不提供中心血透者，即使申报站位也不纳入。11家标记为 Yes 却填0个站位，保留其机构数，不补设备。站位无空值。此表没有逐日营业状态或停业日期，利润属性也不是营业状态。[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

认证日期可指首次认证或重新认证。它既非设备投产日期，也不等于当前营业证明。测算仅覆盖清单内50州及华盛顿特区机构，不代表未登记或全部联邦机构；不含居家设备、仅住院急性透析设备、耗材或净水系统。站位不是可开班次、利用率或在用机器数；需另查班次、人员排班、停机及设备可用情况。[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

---

## 先看机构分布，再决定找谁核对设备

加州15,046个站位，得州14,145个，佛罗里达州8,985个，三州合计38,176个，占目标机构全部站位的29.5%。得州有701家机构，多于加州的642家，但加州站位更多：设备服务商如果按机构数配备售后团队，与按站位数安排上门维护，会得到不同答案。[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv)

### 站位最多的五个州

![五州机构站位（个）](assets/zh-figure1.svg)

单位：站位；按申报总数排序，含兼营其他服务的机构。资料来源：[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv)。

| 运营机构标签 | 提供中心血透的机构 | 站位 |
| --- | ---: | ---: |
| Fresenius Medical Care | 2,524 | 49,489 |
| DaVita | 2,604 | 48,352 |
| 两者以外 | 1,769 | 31,462 |

两大运营标签合计97,841个站位，占75.7%。这说明核对少数大型运营商的采购周期很重要，不能据此断言其设备品牌、锁约率或替换年份。单个机构站位中位数17；加州 CCN 752564 填254，为最大值，按原表保留。删去该行，本登记样本仍有129,049个站位。[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

---

## 把站位换算成年替换量

CMS列的是机构全部站位，不分站位用途。3,220家仅申报中心血透（另外两项服务均为 No），共有57,803个站位；3,677家兼做腹透或居家血透培训，共有71,500个。参照情景先假设前者全部用于中心血透，后者有90%用于中心血透，再按每个调整后站位1.05台设备当量换算。额外5%仅模拟备机等净影响，不是实测备机率。[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

**年替换当量 =（57,803 + 71,500 × 混合机构中心血透占比）× 每站设备当量 ÷ 周期年数。** 参照情景得到122,153个调整后站位、128,260.65台存量当量。只有在规模稳定、设备年龄分布平滑且到期逐台替换时，除以周期才近似长期年流量。

| 情景 | 混合占比 | 台／站 | 周期（年） | 台当量／年 |
| --- | ---: | ---: | ---: | ---: |
| 长周期 | 80% | 1.00 | 12 | 9,584 |
| 参照 | 90% | 1.05 | 10 | 12,826 |
| 短周期 | 100% | 1.10 | 8 | 17,779 |

Fresenius年报的跨国历史运行数据给出自有透析设备约10年的耐用性估计。企业明确称该研究由内部人员完成、未经外部验证，且可用于竞品比较的数据有限。该估计为10年参照提供依据，不是美国设备强制更换期限；8年与12年、两组比例均由本文设定。[\[4\]](https://freseniusmedicalcare.com/content/dam/fresenius-medical-care/global/en/04_media/pdf/publications/2025/FME_Annual_Report_2025_EN.pdf#page=87)

### 先核验哪个假设？

只改周期、其余保持参照，8年约16,033台／年，12年约10,688台／年。相比之下，混合站位占比上调10个百分点仅增加约751台／年。要缩小范围，优先获取设备启用年份、运行时数与退役记录，而不是继续细化站位小数。

---

## 同一类设备，三种完全不同的采购证据

项目文件中出现“透析设备”不等于有待竞标的替换机会。先看文件是扩建评估、采购请求还是已授标订单，再判断数量和金额是否能进入模型。

### 华盛顿州：扩建许可，不是替换清单

2021年8月，州卫生部门有条件同意 Auburn 项目从12个站位增至14个；169,805美元包括施工、固定和可移动设备、设计工程费用及税款。2026年CMS清单中，同址机构 CCN 502520 申报15个站位。一个是历史项目许可，一个是后来申报的机构总量；差1个站位不能解释为新购或更换1台机器。[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[6\]](https://doh.wa.gov/sites/default/files/legacy/Documents/2300/2021/EvalCN21-67.pdf#page=1)

### 库克县：董事会请求，还不是成交价

2021年7月14日，县医疗系统为Stroger医院透析部门请求一次性采购：15台机器及配套监测夹，总额上限226,492美元。此为审批请求；未指明CMS认证编号、住院或门诊用途、替换还是扩建，也未给夹具/裸机单价或交付凭证。不用总额除以15，也不把这个历史请求列入未来商机。[\[7\]](https://cookcountyhealth.org/wp-content/uploads/Item-IIIC-Contracts-and-Procurement-Items-07-22-21.pdf#page=17)

### 退伍军人事务部：25台已授标，不能再当作新增机会

2025年11月18日签署的订单36C26026F0087记录25台血透机和5件监测夹，承诺支出464,687.50美元，收款方为 Fresenius USA。合同期截至2026年2月19日；记录没有CCN、住院/门诊或替换/扩建归属，也不是逐台验收数据。该批已授标，不计入可争取量；也不能从登记范围周转当量机械减去25台。两份医院/VA文件仅为采购阶段例证，不是本样本实测替换。[\[5\]](https://api.usaspending.gov/api/v2/awards/CONT_AWD_36C26026F0087_3600_36C10G22D0012_3600/)

---

## 从潜在替换量到能交付的订单

### 同一Medicare登记范围的三种稳态情景

![稳态年度设备周转情景](assets/zh-figure2.svg)

单位：台当量／年；按整台显示。三组参数互为替代，不相加，不是统计置信区间。资料来源：[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2) [\[4\]](https://freseniusmedicalcare.com/content/dam/fresenius-medical-care/global/en/04_media/pdf/publications/2025/FME_Annual_Report_2025_EN.pdf#page=87)；参数见模型页。

年周转是CMS Medicare登记清单内50州+DC的物理替换空间（TAM）代理量，不含清单外的设备。它没有扣除延期维修、兼容性、既有框架合同或未拨预算，也没有核实真实机龄。系统性更新、延长服役或关店会让单年需求偏离稳态；全国实际可竞标数量（SAM）与单家供应商可取得数量（SOM）均待核验。

| 虚构客户组合：同一年度、按台数 | 数量 |
| --- | ---: |
| 替换候选（非扩建） | 120 |
| 依次排除：不适配 / 已锁约 / 未拨款 | 20 / 30 / 10 |
| 可投标 SAM：120 − 20 − 30 − 10 | 60 |
| 按35%胜率计算 / 安装产能 / 可交付SOM | 21 / 18 / 18 |

各排除项互不重叠，虚构的30台锁约设备不含上述VA个案。35%是按台数设定的假设，不是历史中标率。安装能力18台要用满，至少需要52台可竞标量（18÷35%后向上取整）。工作簿AccountCase仅接收汇总输入；下一页说明如何先从逐项台账去重、分类，再填入B2:B5。

---

## 采购台账：逐项归类后才能报价

LedgerDemo与fictional-ledger.csv给出完全虚构的示例。每家机构记录名称与CCN（样例DEMO不是有效CCN）、设备序列号或不重叠采购批号及数量、在用或备用状态、投运及预计退役/新增日期、替换或扩建、项目获批日期、适配资格、既约、预算年度与获批状态、投标和交付窗口、对应证据。

| 虚构批号 | 项目/状态 | 台 | 首次归类 |
| --- | ---: | ---: | ---: |
| A01 | 替换/在用 | 20 | 不适配 |
| B01 | 替换/在用 | 30 | 锁约 |
| C01 | 替换/备用 | 10 | 未拨款 |
| D01 | 替换/在用 | 60 | 可投标 |
| A02 | 新增/未投运 | 5 | 另列新增 |

例如D01假设60台在2017年6月投运，2026年四季度通过2027年替换审批与预算，2027年二季度投标、四季度交付；适配且未锁约，60台全部进入开放池。这些日期和凭证名称均为虚构。

先按CCN与序列号核对；同一资产若同时出现在资产表和合同表，只算一次。批次必须可追溯到互不重叠的设备，未核实的机会另列待核验。只汇总目标期替换：120台；依次排20台不适配、30台锁约、10台未拨款，剩60台。另5台新增不进入120。将这四个汇总值依次手填B2:B5；示例台账不会自动驱动模型。

### 报价时统一配置和核算期

对可投标批次，按相同设备功能配置、数量和交付地报价，拆分裸机、附件、安装、培训、维保；明确质保、维护年限、税运费与价格币种（美元）。比较同一期间的总成本，不从历史混装合同反推裸机净价。

---

## 研究范围与资料来源

**研究范围。** 截止2026年12月；范围为CMS Medicare登记清单内50州及DC机构，并非全美完整设备普查。所有实际金额均为历史名义美元。本文不估算全国销售额、不提供临床建议。原始CSV、逐机构字段映射、分州及运营商汇总、参数情景和可编辑图表见同包工作簿与数据文件。

**资料来源：**

[\[1\]](https://data.cms.gov/provider-data/dataset/23ew-n7w9) CMS 数据目录，23ew-n7w9：发布日期及下载入口。

[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) CMS 2026年10月原始CSV，第2至7,472行。CCN 502520 与 752564 分别位于原CSV第5,954及7,352行（含表头）。

[\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2) CMS 透析数据字典，2026年7月版，PDF第2–3页：认证编号、州、运营与服务标记、站位、认证日期。

[\[4\]](https://freseniusmedicalcare.com/content/dam/fresenius-medical-care/global/en/04_media/pdf/publications/2025/FME_Annual_Report_2025_EN.pdf#page=87) Fresenius Medical Care 2025年报，第87页：自有设备的耐用性与研究限制。

[\[5\]](https://api.usaspending.gov/api/v2/awards/CONT_AWD_36C26026F0087_3600_36C10G22D0012_3600/) USAspending，VA订单36C26026F0087：description、total_obligation、date_signed、period_of_performance。

[\[6\]](https://doh.wa.gov/sites/default/files/legacy/Documents/2300/2021/EvalCN21-67.pdf#page=1) 华盛顿州卫生部门，CN21-67，2021年8月12日函第1–2页及评估正文第1页：Auburn扩建项目。

[\[7\]](https://cookcountyhealth.org/wp-content/uploads/Item-IIIC-Contracts-and-Procurement-Items-07-22-21.pdf#page=17) Cook County Health，2021年7月22日采购材料，PDF第17页：H21-76-100董事会审批请求。

[\[8\]](https://commons.wikimedia.org/wiki/File:Dialyseger%C3%A4t_5008.jpg) Florian Rettner，2010年11月5日实拍，德国巴特洪堡。作者将作品置于公有领域，封面等比例缩小。

**复算入口。** 从 Facilities 的 csv_row 找回原表行；ByState 和 Operators 两条汇总独立对账。Scenarios 修改混合站位占比、设备系数、周期；用 LedgerDemo 对照外部明细台账完成去重与分类，再将汇总替换 AccountCase B2:B5；示例台账不自动链接。
