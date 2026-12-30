# 美国公用事业级光伏电站的逆变器更换机会

Weltin Shao · 数据截至 2026 年 12 月

关键词：美国光伏、逆变器、设备更换、投运年份、交流容量、项目采购

[PDF](output/us-utility-scale-pv-inverter-replacement-report-zh.pdf) · [Excel](output/us-utility-scale-pv-inverter-replacement-model.xlsx) · [English](README.en.md)

## 01 先数机组，再看容量

EIA 于 2026 年 9 月 10 日发布 2025 年度最终数据。这是本次更新能取得的最新完整年表，不是 2026 年末的在运清单。EIA 的 1 MW 门槛针对电站内机组铭牌容量之和，而非每个机组。 [\[1\]](https://www.eia.gov/electricity/data/eia860/) [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

| 筛选或核对步骤           | 机组记录数 | 如何处理                                   |
|--------------------------|------------|--------------------------------------------|
| 全年可运行表，有电站代码 | 27,918     | 涵盖各发电技术及多种可运行状态             |
| 技术为光伏发电           | 7,999      | 排除光热、蓄电池等其他技术                 |
| 状态为 OP（商业运行）    | 7,979      | 排除 OA 15 条、OS 5 条；不纳入拟建、退役表 |
| 与光伏补充表按复合键匹配 | 7,979      | 电站代码＋机组编号，一对一且无重复         |

地理范围为美国 50 州及华盛顿特区；筛入的机组均以 PV 为原动机、SUN 为燃料。储能机组不计入，但与储能共址的光伏机组仍计入光伏侧。最终覆盖 7,309 座电站。有 341 条机组记录各自不足 1 MW，合计 165.2 MWac，不应再按机组大小剔除。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

### 三种容量不能互换

模型使用机组铭牌交流容量 152,847.6 MWac。夏季净容量合计 151,910.72 MW，是另一种运行能力指标；光伏表的直流容量有 1 条缺失，均未拿来替代交流容量。相同的 MW 可以由不同数量和规格的逆变器承担。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

## 02 哪一批设备先查

以 2027 年末为观察点，2012–2017 年首次商业投运的 2,477 条机组记录，届时将满 10–15 年。它们占这份 2025 年终在运光伏铭牌容量的 16.0%。年龄指机组，不是逆变器。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

![2012 至 2017 年各投运批次的铭牌交流容量](assets/vintages-zh.svg)

单位：MWac。仅列 2027 年年龄筛选范围内的批次。资料来源：EIA，作者按初始商业投运年汇总。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

NREL 收录的 2024 年研讨会发言中，DEPCOM 的 George Kemper 提到成本模型常采用约 10 年或 15 年的寿命假设；他也指出炎热气候可能缩短寿命。这不是全美国逆变器的故障分布，也不是强制更换期限。 [\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21)

只有把“第几周年更换”当作假设，年龄才能换成年度流量。若统一在第 10 周年，2027 年对应 2017 批次的 5,251.2 MWac；改为第 12 或 15 周年，分别对应 3,419.9 或 1,607.4 MWac。三种口径互斥，不能相加。它们都假设只看首次周期。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21)

## 03 加州与北卡贡献过半

若工作是给运维团队排查优先级，比全美装机量更有用的是各州早期批次的规模。加利福尼亚和北卡罗来纳两州合计 12,590.2 MWac，占 2012–2017 年全国目标批次的 51.3%。这支持优先核对当地机组，但不能推出两州有同样比例的可投标项目。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

![2012–2017 年批次中交流容量最大的六个州](assets/states-zh.svg)

单位：MWac。按 2025 年终仍在运的机组统计；仅展示前六州，比例分母为全部 24,526.9 MWac。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

同样的容量集中度并不等于相同的销售工作量。加州这批容量分布于 544 条机组记录，北卡有 493 条；前者平均每条约 17.0 MWac，后者约 6.8 MWac。机组记录不是买方：一位业主可管理多座电站，同一电站也可分期投运。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

优先级建议：先核对原始设备是否仍在场、原厂是否供货、是否已有框架合同；再把剩余可更换的交流容量交给销售团队。目录用于缩小调查范围，不能替代业主设备台账。

## 04 一个已更换的项目，仍出现在年龄名单里

加州 Topaz Solar Farm 在 EIA 年表中的电站代码为 57695。五条机组记录首次于 2013–2014 年投运，按年龄会全部被选中。承包商 RNWBL 却早在 2024 年 9 月 17 日公告已完成其中两个光伏阵列的逆变器更换。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[4\]](https://rnwbl.com/2024/09/17/rnwbl-completes-inverter-replacement-project-enhances-performance-at-topaz-solar-farms/)

| Topaz 的两个证据口径 | 可确认                                               | 不可确认                                         |
|----------------------|------------------------------------------------------|--------------------------------------------------|
| EIA 年终机组表       | 2013 年：2 条、281.0 MWac；2014 年：3 条、304.9 MWac | 不是设备清单，不能视作 585.9 MWac 原机未换       |
| 承包商完工公告       | 两个阵列的逆变器已更换                               | 无法对应到五条机组编号，未披露更换 MW 或合同金额 |

同一项目的两个时间戳可以同时成立：机组继续使用最初的投运年月，部分逆变器已换新。既不能把 585.9 MWac 当作新订单，也不能把整座电站从待核查范围剔除。已完成的区块仅从首次更换机会中排除，不应剔除整座电站；也不属于开放招标。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[4\]](https://rnwbl.com/2024/09/17/rnwbl-completes-inverter-replacement-project-enhances-performance-at-topaz-solar-farms/)

### 业主面临的选择

保修和备件仍可用时，局部维修或翻新可能比整机更换合适；停机损失、技术支持和设备兼容性会改变选择。NREL 的研讨会记录也谈到局部改造与旧设备利用。本文没有确认全国可投标清单或尚未授出的容量。 [\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21)

### 业主核查清单：从设备到询价

- 将阵列或区块对应到 EIA 电站及真实逆变器编号。
- 核实安装或最近更换日期、受影响的交流容量。
- 查故障记录、原厂及备件支持、保修证据。
- 比较同一范围的维修及更换报价与停机损失。
- 核实采购状态：待调查、待询价、已授标或已完成。证据不足则留在待调查清单。

## 05 从容量到可交付量，需要哪些假设

以下仅是 2027 年单年演算：暂将首次更换年龄均匀分布在第 10 至 15 周年，每个整岁占 1/6。24,526.9 ÷ 6 = 4,087.8 MWac/年。这里并非将同一批机组连续六年各换一次；每个机组容量只在其自身首次周期内分摊。 [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21)

| 演算步骤          | 假设或规则                                      | 结果（MWac/年） |
|-------------------|-------------------------------------------------|-----------------|
| 首次周期年度分摊  | 六个年龄均等权重                                | 4,087.8         |
| 需整机更换的容量  | 35%：在年度分摊容量中实现整机更换的联合折减系数 | 1,430.7         |
| 技术和服务可覆盖  | 上述容量的 40%                                  | 572.3           |
| 尚未被合同锁定    | 可覆盖容量的 50%                                | 286.1           |
| 假设中标 → 可交付 | 中标 25%；一年最多交付 50 MWac                  | 71.5 → 50.0     |

35% 以已经分配首次更换年龄权重的容量为分母，同时考虑存续、此前实际完成但权重未反映的更换，以及是否选择整机更换。权重已分配至往年的部分不再扣除；仍存原装设备也不重复乘一个存续折减。

若交付口径按设备供应、拆除与安装合计，暂填 50,000 美元/MWac，则 50 MWac 对应 250 万美元，不含税和停机电量损失。单价只用来试算，不是市场报价。若中标率低于约 17.5%（50 ÷ 286.15），先限制交付的是中标量，而非施工产能。

只把 35% 上调至 45%，整机更换试算就增加 408.8 MWac/年；因此，核对旧机是否还在场比细调单价更值得优先做。实际全国可服务市场（SAM）和公司可获得市场（SOM）均未知。下一步应以业主已核对的设备清单替换 35%，以服务区域、准入条件、授标状态替换 40% 和 50%，并用同一交付范围的书面报价替换占位单价。

## 06 研究范围与资料来源

**复算路径：** 下载 2025 最终年表，将机组表与光伏补充表按电站代码和文本型机组编号对齐；全部 7,979 对的铭牌容量、初始投运年及月一致。按年汇总的是 2025 年末仍在运机组的现有容量，不是各年的历史新增装机。 [\[1\]](https://www.eia.gov/electricity/data/eia860/) [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

**边界：** 观察点固定为目标年年末，月度字段保留在明细中。早于 2012 年的批次可能延后或再次更换，晚于 2017 年的批次也可能提前失效；2026 年以后投运、退役和扩容未动态更新。模型不是全部更换市场的上限或下限。

### 资料来源：

<a name="user-content-ref-1"></a>

[\[1\]](https://www.eia.gov/electricity/data/eia860/) 美国能源信息署，Form EIA-860 年度明细发布页；2025 最终年表，2026 年 9 月 10 日发布。

<a name="user-content-ref-2"></a>

[\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) EIA，2025 最终 ZIP：3_1_Generator、3_3_Solar 的 Operable 页；调查说明 PDF 第 1、12–13 页，电站门槛、铭牌、运行状态和首次投运年月。

<a name="user-content-ref-3"></a>

[\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21) NREL，《2024 Photovoltaic Inverter Reliability Workshop》会议报告，印刷第 12–13 页（PDF 第 21–22 页）；寿命假设为发言人观点。

<a name="user-content-ref-4"></a>

[\[4\]](https://rnwbl.com/2024/09/17/rnwbl-completes-inverter-replacement-project-enhances-performance-at-topaz-solar-farms/) RNWBL，Topaz Solar Farms 项目完工公告，2024 年 9 月 17 日，正文前两段；属承包商披露。

<a name="user-content-ref-5"></a>

[\[5\]](https://commons.wikimedia.org/wiki/File:Giant_photovoltaic_array.jpg) U.S. Air Force / Airman 1st Class Nadine Y. Barclay，内利斯基地实拍，2007 年；美国公有领域作品，Wikimedia Commons 存档。

**配套数据：** Excel 以黄色标记可调假设，带两张原生图表；CSV 提供逐机组数据、年度批次、各州筛选结果、基准情景、来源及字段字典。

## 图片来源与许可

[Giant photovoltaic array](<https://commons.wikimedia.org/wiki/File:Giant_photovoltaic_array.jpg>) · U.S. Air Force / Airman 1st Class Nadine Y. Barclay · [U.S. public domain](https://commons.wikimedia.org/wiki/File:Giant_photovoltaic_array.jpg#Licensing)

美国内华达州内利斯空军基地2007年光伏阵列实拍，仅作场景示意，非Topaz项目照片。 按封面布局裁切展示。
