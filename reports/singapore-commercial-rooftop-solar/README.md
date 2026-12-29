# 新加坡工商屋顶光伏：可开发容量、项目回报与安装商订单

作者：Weltin Shao

数据截至 2026 年 12 月

关键词：工商屋顶 · 分布式光伏 · 现场自用 · 余电结算 · 项目现金流 · 安装商

[English](README.en.md) · [下载 PDF](output/singapore-commercial-rooftop-solar-report-zh.pdf) · [Excel 研究模型](output/singapore-commercial-rooftop-solar-model.xlsx)

**三条结论**

- 2026 年第三季度，新加坡私人部门并网光伏容量为 1,540.8 MWp。这是已装容量，包含不同类型场地，不是尚待开发的工商屋顶。

- 在 350 kWp 的假设项目中，设备投资 33.25 万新元、75% 电量现场自用，首年净现金收益为 7.77 万新元。若其他条件不变，自用率低于 54.5%，简单回收期便超过五年。

- 参考情景下，60 个屋顶线索支持约 2.84 MWp 的预期签约容量，但一年最多交付 2 MWp。增加线索前，先确认队伍能否按期完工。

分别核对已装容量、屋顶面积与投标项目；把首年节省电费、余电收入及此后十五年的现金流放入可编辑底表。

## 01 私人部门的已装容量，不能当作新订单

2026 年第三季度末，新加坡并网光伏约 2,442 MWp，其中 1,540.8 MWp 属于私人部门，占 63.1%。能源市场管理局（EMA）按用电主体分类，不按组件装在屋顶、地面还是水面分类。同为工业园区项目，厂房屋顶和空地电站对安装商所需的勘察、业主授权与投标资格并不相同。[1][2]

### 表1　新加坡并网光伏按用电主体分类

单位：MWp；2026 年第三季度末

| 主体 | 装机容量 |
| --- | --- |
| 私人部门 | 1,540.8 |
| 市镇理事会及组屋公共设施 | 583.5 |
| 公共服务机构 | 164.7 |
| 住宅 | 153.3 |

资料来源：[1] EMA 分主体数据；分项比全国取整值更精细。

### 图1　并网容量持续增长，但并未区分场地

单位：MWp；期末装机

![图1　并网容量持续增长，但并未区分场地](assets/chart-1-zh.svg)

资料来源：[2] EMA 季报，第 2 页；取整值。

裕廊集团（JTC）的 SolarRoof 第四期为约 100 座联排工业厂房安装约 17 MWp。第五期在 2025 年 3 月招标，预计 11 MWp，不能算作第四期实绩。另一个裕廊岛项目同时使用空地和五处建筑，更说明“在工业区安装”不等于“工商屋顶采购”。安装商宜先找有共同业主的厂区，再核实是否已被打包招标。[4]

## 02 从可利用面积到一年内能动工的屋顶

新加坡国立大学太阳能研究所（SERIS）基于 2014 年建筑存量制作三维评估，2020 年公布的路线图列出工业屋顶净可利用面积 805.6 万平方米、商业屋顶 165.6 万平方米。“净”已经扣过当时评估的遮挡及其他占用，不能再乘一遍屋顶利用率。这也不是 2026 年尚未安装的空间：既有面板、房屋拆建和后续改造都要按地址重新核实。[3]

### 表2　从历史面积推导采购窗口：三个假设组合

单位：密度为 kWp/平方米；其余为百分比或 MWp

| 输入或结果 | 审慎 | 参考 | 较高 |
| --- | --- | --- | --- |
| 净面积容量密度 | 0.17 | 0.19 | 0.21 |
| 技术容量（含已装，MWp） | 1,651 | 1,845 | 2,040 |
| 未装且未承诺（%） | 12 | 22 | 32 |
| 其中商业可行（%） | 45 | 60 | 75 |
| 其中一年内采购（%） | 10 | 16 | 22 |
| 可服务容量（MWp/年） | 8.9 | 39.0 | 107.7 |

资料来源：[3] 表 5.3；密度与三级筛选比例均为研究情景，见底表 Model。

例如，971.2 万平方米乘 0.19 kWp/平方米，得到 1,845 MWp 的历史屋面技术容量。按顺序乘 22%、60%、16%，一年内进入采购窗口的容量约 39 MWp。若现场核实的未装未签约比例从 22% 降至 11%，其余不变，结果便从 39 降至约 19.5 MWp。这个参数比增加一位装机总量小数更值得调查。

现场抽样应将厂房、仓库与商业楼宇分层。每层分别记录样本净可用容量、未安装且未承诺容量、其中商业可行容量及一年内可采购容量（均为 kWp）。三级比率的分母依次为净可用、未装未承诺、商业可行容量，不能按屋顶个数计算。各层按其总体净容量外推、再汇总；已签未并网从开放容量剔除，多屋面一份招标也要去重。没有当前全岛分层清单之前，39 MWp 只用于初筛和安排尽调。

## 03 业主的回报取决于电在何时被用掉

同样一度电，现场消耗时替代的是用电合同中可以避免的电量费用；送上网时得到的是适用结算机制下的出口收入。EMA 说明，增强中央中介计划按半小时批发电价结算；符合简化抵扣机制的用户适用受监管电价减电网费。厂房的固定需量费不能因为装了面板就一并视为节省。[5]

### 表3　同一座 350 kWp 屋顶的三种结果

单位：新元；价格不含税；年一现金为收入及节省减运营支出

| 指标 | 审慎 | 参考 | 较高 |
| --- | --- | --- | --- |
| 自用率（%） | 55 | 75 | 90 |
| 首年发电量（千 kWh） | 385 | 420 | 455 |
| 购电 / 售电价（新元/kWh） | 0.19 / 0.06 | 0.23 / 0.10 | 0.27 / 0.13 |
| 期初投资（新元） | 402,500 | 332,500 | 280,000 |
| 首年净现金（新元） | 43,628 | 77,700 | 112,280 |
| 简单回收期（年） | 9.23 | 4.28 | 2.49 |
| 5 年净现值（新元） | -220,724 | -8,474 | 188,365 |
| 15 年净现值（新元） | -11,885 | 383,054 | 765,081 |

资料来源：[5] 提供结算机制；金额及产量为 Model 的假设与计算，并非成交价。

参考项目首年发电 42 万 kWh，其中 31.5 万 kWh 自用、10.5 万 kWh 出售，分别贡献 72,450 和 10,500 新元；再扣 5,250 新元运维费用，净额 77,700 新元。这里算的是业主自投。若改为第三方投资，业主只得到合同折扣或屋顶租金，而不能同时确认项目净现金。[4][5]

简单回收期按首年现金不变估算；净现值另计年均 0.5% 发电衰减、第八年大修、6% 实际折现率。参考项目若可运行十五年，净现值为 383,054 新元；若只有五年合法使用期且无续租、补偿、残值及拆除费用，尽管简单回收期为 4.28 年，五年净现值仍为负 8,474 新元。审慎情景即使运行十五年也为负 11,885 新元。

## 04 安装商的约束是订单和交付能力的较小值

参考销售团队一年触达 60 个不同屋顶，其中 45% 能报价，30% 报价能中标，平均每单 0.35 MWp。按概率加权得到 8.1 单、2.835 MWp，不代表能实际承接小数个项目。团队安装上限若为 2 MWp，可交付容量就是 2 MWp；按每 kWp 950 新元估算，合同额约 190 万新元，包含设备和安装，不是毛利。

### 表4　一家安装商未来一年的可交付量

单位：情景；均非公司指引

| 经营变量 | 审慎 | 参考 | 较高 |
| --- | --- | --- | --- |
| 可触达屋顶数 | 30 | 60 | 90 |
| 可报价率 / 中标率 | 30% / 20% | 45% / 30% | 55% / 40% |
| 团队交付上限（MWp） | 0.80 | 2.00 | 5.00 |
| 实际可承接（MWp） | 0.36 | 2.00 | 5.00 |

资料来源：研究情景；工作簿 Model 的 leads 至 som。

### 图2　只改变自用率，五年回收线在哪里

单位：年；其他条件固定为参考情景

![图2　只改变自用率，五年回收线在哪里](assets/chart-2-zh.svg)

资料来源：工作簿 Sensitivity；首年净现金法。虚线为五年目标。

优先核查两个会改变报价的事实：其一，用半小时用电曲线叠加发电曲线，遇到周末停工或换租户时重算；其二，确认屋顶的法律与合同使用期限。以工作簿 remaining（合法可使用年数）和 exitcost（期末拆除复原费）重算合同期净现值；合同须明确节省电费归谁、退出责任由谁承担。自投项目只有在可用年限内达到回报要求后，才进入正式报价。到 2030 年 3 GWp、2035 年 4 GWp 是全岛目标；EMA 已启动屋顶等表面潜力研究更新。若新增量更多来自立面、公共屋顶或水面，工商屋顶承包商并不会按比例受益。[6][7]

## 研究范围与说明

研究对象是新加坡已建工商业屋顶上的并网项目，包括厂房、仓库和商业楼宇。组屋、住宅、地面、水面和建筑立面不进入机会模型。MWp 和 kWp 表示直流铭牌峰值，kWh 表示电量。技术容量包含已有设施，可签项目则分别扣除已安装、承诺、商业不可行与未进入采购窗口的部分。所有金额为不含商品与服务税的新元；三组情景展示联合变动，不代表概率区间。

## 资料来源

[1] [EMA · Grid-connected solar capacity by user type](https://www.ema.gov.sg/resources/statistics/installed-capacity-of-grid-connected-solar-photovoltaic-systems) · updated 2026-12-17 · Q3 2026, summary and linked capacity spreadsheet

[2] [EMA · Singapore Solar Photovoltaic Report](https://www.ema.gov.sg/content/dam/corporate/resources/statistics/files/pdf/EMA-Statistics-Solar-PV-Report-Q32026.pdf.coredownload.pdf) · Q3 2026; linked 2026-12-17 · PDF pp. 2–3, total MWp and installation counts

[3] [SERIS, National University of Singapore · Update of the Solar PV Roadmap for Singapore](https://www.seris.nus.edu.sg/wp-content/uploads/2023/07/Update-of-the-Solar-Roadmap-for-Singapore-March-2020.pdf) · 2020-03 · Table 5.3, PDF p. 29; 2014 building-stock 3D model

[4] [JTC · Sustainability Report FY2024](https://www.jtc.gov.sg/-/media/project/jtc-cx/corpweb/assets/about-jtc/resources/documents/jtc-sustainability-report-fy2024.pdf) · FY2024 report · printed p. 26, SolarRoof Phases 4 and 5

[5] [EMA · Payment Schemes](https://www.ema.gov.sg/consumer-information/solar/payment-schemes) · checked 2026-12-28 · Simplified Credit Treatment and Enhanced Central Intermediary Scheme

[6] [EMA · Five-Year Energy Infrastructure Plan](https://www.ema.gov.sg/news-events/news/media-releases/2026/five-year-infrastructure-plan-to-meet-unpredecented-future-demand) · 2026-10-26 · Solar deployment targets for 2030 and 2035

[7] [EMA · New Initiatives to Boost Solar Deployment](https://www.ema.gov.sg/news-events/news/media-releases/2026/ema-launches-new-initiatives-to-boost-solar-deployment-in-singapore) · 2026-10-27 · paras. 2–4, refreshed SERIS roadmap and grid study

[8] [EMA · Number of grid-connected installations by user type](https://www.ema.gov.sg/resources/statistics/number-of-grid-connected-solar-photovoltaic-installations) · Q3 2026; checked 2026-12-28 · Installations by user type; count, not a cadastral rooftop inventory

## 图片来源

[Solar Panels on Punggol HDB flats.jpg](https://commons.wikimedia.org/wiki/File:Solar_Panels_on_Punggol_HDB_flats.jpg) · Deoma12 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · Scaled to fit; JPEG recompressed and metadata stripped. The used photo retains its original license; no endorsement implied.
