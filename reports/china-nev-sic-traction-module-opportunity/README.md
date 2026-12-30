# 中国新能源车主驱碳化硅模块：从新车登记到年度采购机会

Weltin Shao · 数据截至 2026 年 12 月

关键词：新能源汽车、主驱逆变器、碳化硅、功率模块、新车登记、采购空间

[PDF](output/china-nev-sic-traction-module-opportunity-report-zh.pdf) · [Excel](output/china-nev-sic-traction-module-opportunity-model.xlsx) · [English](README.en.md)

## 01 分母为何用登记量

这里问的是：一年内在中国大陆首次登记的新车，带来多少原装主驱模块的装车需求？进口后在大陆登记的新车计入，直接出口、未在大陆登记的车辆不计；既有车辆换件、二手过户也不计。模块采购、整车生产与上牌先后发生，估算是与该批新车对应的配置量，不能视为同年采购入账量。[\[1\]](https://gonganting.yn.gov.cn/zwgk/fdzdgkxx/sjxx/202601/t20260126_3722521.html) [\[5\]](https://www.miit.gov.cn/jgsj/zbys/qcgy/art/2026/art_4c5ed7009d21485da32b2a01abcf2819.html)

| 期间 | 新登记 | 生产 | 厂商销量 | 出口 |
| --- | --- | --- | --- | --- |
| 2025全年 | 12.930 | 16.626 | 16.490 | 2.615 |
| 2025上半年 | 5.622 | — | — | — |
| 2026上半年 | 5.195 | — | — | — |
| 2026年1–11月 | — | 16.618 | 16.461 | 5.174 |

单位：百万辆新能源车。“—”表示本表未采用该指标。资料来源：公安部、工信部（中汽协）。[\[1\]](https://gonganting.yn.gov.cn/zwgk/fdzdgkxx/sjxx/202601/t20260126_3722521.html) [\[3\]](https://gat.hunan.gov.cn/gat/jwgk/zfxxgk/xxgkml/tjsj/202507/t20250716_33740868.html) [\[4\]](https://www.shanghai.gov.cn/nw17239/20260716/d02e2c271c054c8b98ab5069ec2c7a35.html) [\[5\]](https://www.miit.gov.cn/jgsj/zbys/qcgy/art/2026/art_4c5ed7009d21485da32b2a01abcf2819.html) [\[6\]](https://www.miit.gov.cn/gxsj/tjfx/zbgy/qc/art/2026/art_cd92b17515fc4b64a96e7e830a92c299.html)

2025年厂商销量减出口为1,387.5万辆，比登记量多94.5万辆。两套统计对象、进口覆盖与记录时点不同，不能把差额全算作渠道库存。2025年底4,397万辆保有量中有3,022万辆纯电动车；68.74%是车队存量结构，也不是新增登记纯电占比。[\[1\]](https://gonganting.yn.gov.cn/zwgk/fdzdgkxx/sjxx/202601/t20260126_3722521.html) [\[5\]](https://www.miit.gov.cn/jgsj/zbys/qcgy/art/2026/art_4c5ed7009d21485da32b2a01abcf2819.html)

### 2026年的已知部分

2026上半年登记量较去年同期低7.6%。简单翻倍是1,039万辆，若沿用2025年上半年占全年的43.5%，则约1,195万辆。两种算法相差约156万辆，均非全年事实。截至研究更新，未核得更新的全国同口径累计新登记数；12月发布的前11月厂商销量也不能补齐登记。因此主模型仍用完整的2025年，工作簿可另设年度规模系数。[\[1\]](https://gonganting.yn.gov.cn/zwgk/fdzdgkxx/sjxx/202601/t20260126_3722521.html) [\[3\]](https://gat.hunan.gov.cn/gat/jwgk/zfxxgk/xxgkml/tjsj/202507/t20250716_33740868.html) [\[4\]](https://www.shanghai.gov.cn/nw17239/20260716/d02e2c271c054c8b98ab5069ec2c7a35.html) [\[6\]](https://www.miit.gov.cn/gxsj/tjfx/zbgy/qc/art/2026/art_cd92b17515fc4b64a96e7e830a92c299.html)

## 02 数的是逆变器、封装，还是芯片？

主驱逆变器把电池直流电转换为驱动电机的交流电。一套三相功率桥可用一只六单元一体模块，也可用三只半桥模块。这里“一只”指一个物理封装，不是一颗裸片、一个开关或一套电驱总成。若用六颗裸片自制模块，裸片采购与成品模块不能同时计数。[\[9\]](https://www.onsemi.com/download/system-solution-guide/pdf/ssg8219-pd-d.pdf#page=4)

| 公开案例 | 能确认的环节 |
| --- | --- |
| 蔚来 ET7，2021 | 前后双电机、采用SiC模块；未披露每轴封装数。 |
| 安森美与蔚来，2022 | 披露下一代车选用六单元模块；未披露采购数量。 |
| 一汽丰田 bZ5，2025 | 罗姆供应裸片，海姆希科量产供应模块。 |
| 法雷奥，两家中国车厂，2025 | 插混双逆变器项目获合同；平台可用硅、SiC或混合方案。 |

资料来源：整车厂和供应商一手披露。[\[7\]](https://www.nio.com/news/nio-launches-first-autonomous-driving-model-et7) [\[8\]](https://www.onsemi.com/company/newsroom/news-and-insights/nio-selects-high-efficiency-silicon-carbide-traction-power-modules-from-onsemi) [\[10\]](https://micro.rohm.com/en/financial/ir-news-releases/250623_news_en.pdf#page=1) [\[11\]](https://www.valeo.com/en/valeo-is-awarded-contracts-to-supply-its-new-generation-dual-inverter-solution-to-two-leading-chinese-automakers/)

双电机不等于两套SiC主驱，800V也不等于采用SiC。法雷奥案例中，一侧供牵引，另一侧供发电；后者不计。其2025年披露说计划2026年投产，未给出这两家客户的半导体配置或模块数量，不能据此登记SiC实单。罗姆案例相反：披露已出货，但未给数量；既有配套也不是尚可投标的项目。[\[7\]](https://www.nio.com/news/nio-launches-first-autonomous-driving-model-et7) [\[9\]](https://www.onsemi.com/download/system-solution-guide/pdf/ssg8219-pd-d.pdf#page=4) [\[10\]](https://micro.rohm.com/en/financial/ir-news-releases/250623_news_en.pdf#page=1) [\[11\]](https://www.valeo.com/en/valeo-is-awarded-contracts-to-supply-its-new-generation-dual-inverter-solution-to-two-leading-chinese-automakers/)

## 03 从新车到三相功率桥

把纯电动车和插混车（含本模型归入插混的增程式）分开计算：新登记量 × 车型占比 × 该类车中至少有一套合格主驱的比例 × 每辆采用车辆的合格逆变器数，然后相加。合格指牵引电机、全SiC开关、且封装可归入本研究两种结构；不含IGBT、混合硅/SiC桥、分立器件拼装、电源转换器、车载充电机和充电桩。多套封装并联等不属于上述两类的结构、其他或未分类新能源车暂不纳入。

| 情景假设 | 低 | 参考 | 高 |
| --- | --- | --- | --- |
| 纯电 / 插混 / 排除 | 60% / 39% / 1% | 60% / 39% / 1% | 60% / 39% / 1% |
| 纯电采用率 | 10% | 25% | 45% |
| 插混采用率 | 2% | 10% | 20% |
| 每辆采用纯电车的逆变器 | 1.0 | 1.2 | 1.4 |
| 每辆采用插混车的逆变器 | 1.0 | 1.0 | 1.1 |
| 三只半桥方案占比 | 25% | 35% | 50% |

资料来源：作者设计的压力测试；三列为替代情景，不是概率区间。作为对照，2025年厂商销量中，纯电1,062.2万辆、插混586.1万辆，约占64.4%和35.5%。它们含出口；本表60%和39%仅是可替换输入，不是由销量或保有量推导的登记结构。[\[2\]](https://www.mee.gov.cn/hjzl/sthjzk/ydyhjgl/202612/W020261216397304314223.pdf#page=9)

参考情景中，纯电贡献约233万套，插混贡献约50万套，共283万套。每辆采用纯电车1.2套可理解为：若只存在一套和两套两种配置，五分之一装两套。这个比例说明怎么算，不代表已掌握配置清单。[\[1\]](https://gonganting.yn.gov.cn/zwgk/fdzdgkxx/sjxx/202601/t20260126_3722521.html)

### 独立装机统计对照

NE时代统计，2025年新能源乘用车SiC电控装机305万套，占其电控统计18.7%；后者不是新车登记渗透率。2026年上半年该机构按国内乘用车上险统计，功率模块688万套，其中SiC（含混碳）183.7万套；改从电控转为模块计数，且含发电模块、排除整车及零部件出口。[\[13\]](https://www.ne-time.cn/web/article/38000) [\[14\]](https://www.ne-time.cn/web/article/39336)

## 04 封装结构改变“只数”

设合格逆变器为 D，采用三只半桥的逆变器占 h。三相一体模块为 D × (1 − h)，半桥模块为 3 × D × h，实物装车量（TAM）合计 D × (1 + 2h)。若只有裸片或分立器件交易，既不作为成品模块采购，也不因为三相有六个开关就计成六只封装。[\[9\]](https://www.onsemi.com/download/system-solution-guide/pdf/ssg8219-pd-d.pdf#page=4)

### 三个情景的年度实物装车量

![情景比较](assets/zh-fig1.svg)

资料来源：工作簿 Model 第25行；登记量来自[\[1\]](https://gonganting.yn.gov.cn/zwgk/fdzdgkxx/sjxx/202601/t20260126_3722521.html)，封装换算来自[\[9\]](https://www.onsemi.com/download/system-solution-guide/pdf/ssg8219-pd-d.pdf#page=4)。

参考的481万只由约184万只三相一体模块和297万只半桥模块组成，包括外购与自供。低、高情景对应约131万只与1,199万只。它们同时改变采用率、合格逆变器数和半桥占比，反映多项条件叠加，不是对2026年市场成交量的预测。

上述独立装机数据表明已有规模应用，但期间、乘商用覆盖、计数单位、驱动与发电功能以及全SiC定义不同；缺少VIN、轴位与封装物料清单的映射。两期统计仅并列展示，不能据此校准采用率、约束实物只数、年化拼接或推真实采购量。全国同口径采用率仍未知。[\[13\]](https://www.ne-time.cn/web/article/38000) [\[14\]](https://www.ne-time.cn/web/article/39336)

单独把半桥占比从35%改到45%，逆变器仍是283万套，模块数却增加约56.6万只。反过来，在参考封装结构下仅把纯电采用率调高1个百分点，约新增15.8万只。若只能购买一项新数据，优先取得按车型配置和轴位去重的登记量与物料清单；它能同时校准采用率和每车封装数。

## 05 供应商能拿到的部分

2025年已装车的模块不能重新参加原装竞标。另设2027年新车交付情景，假定规模、配置与参考情景相同，并以一家只售三相一体模块的虚构供应商为例。从约184万只未来假设需求中，逐层筛选规格匹配50%、允许外采且未锁定40%、在该交付窗完成认证50%，得到SAM约18.4万只。均为条件假设，不是预测或实际份额。

### 2027假设交付批：从外购机会到可交付量

![情景比较](assets/zh-fig3.svg)

资料来源：作者2027年独立交付情景。单位：千只三相一体模块；各层逐层缩小，不能相加。

若分配到SAM的20%，对应约3.68万只；扣除既有承诺并考虑良率后，当年仅余3万只合格产能，则可交付市场（SOM）为3万只。满产所需分配比例约16.3%。超过这个门槛，争取更多平台不增加当年交付量；先核实封装与终测的有效产能。若无外购机会，SOM便归零，即使全国装车需求不变。

用相同筛选比例，低情景SAM约6.6万只、SOM约1.31万只，此时缺的是获配量而非产能；高情景SAM约30.0万只，SOM仍为3万只。

罗姆2025年6月披露，海姆希科的预计年产能为36万只；这是公司整体模块口径，不能当作bZ5的交付量、今天的空余产能或模型中虚构供应商的产能。[\[10\]](https://micro.rohm.com/en/financial/ir-news-releases/250623_news_en.pdf#page=1)

仅作报价敏感性示范：假设每只三相一体模块不含税净价1,500元，3万只对应4,500万元人民币。不代表真实报价、营业收入或毛利；半桥价格与价值量不同，不以该单价给481万只混合模块估值。

## 06 研究范围与说明

“中国大陆”指本研究采用的公安交管新注册登记统计口径，不按厂商国籍或零部件产地筛选；乘用、商用均随官方年度总数纳入。未按配置拆分的车辆外观、续航或快充功率都不能用来识别主驱采用率。2025完整年度用于基准，2026可核得的半年登记、11个月产销及12月发布资料用于检验口径。[\[1\]](https://gonganting.yn.gov.cn/zwgk/fdzdgkxx/sjxx/202601/t20260126_3722521.html) [\[2\]](https://www.mee.gov.cn/hjzl/sthjzk/ydyhjgl/202612/W020261216397304314223.pdf#page=9) [\[4\]](https://www.shanghai.gov.cn/nw17239/20260716/d02e2c271c054c8b98ab5069ec2c7a35.html) [\[6\]](https://www.miit.gov.cn/gxsj/tjfx/zbgy/qc/art/2026/art_cd92b17515fc4b64a96e7e830a92c299.html)

### 采购决策需要更细的台账

一行记录一个车型年款、配置和轴位：新登记量、采用SiC的牵引轴、每轴封装结构与只数、模块料号、平台是否自制或已排他定点、可投标窗口、认证状态。相同VIN同轴不重复；同一客户的芯片与模块供货不能叠加。自制时只有已识别成品模块才计装车需求，裸片价格不计入独立模块供应商收入。[\[8\]](https://www.onsemi.com/company/newsroom/news-and-insights/nio-selects-high-efficiency-silicon-carbide-traction-power-modules-from-onsemi) [\[9\]](https://www.onsemi.com/download/system-solution-guide/pdf/ssg8219-pd-d.pdf#page=4) [\[10\]](https://micro.rohm.com/en/financial/ir-news-releases/250623_news_en.pdf#page=1) [\[11\]](https://www.valeo.com/en/valeo-is-awarded-contracts-to-supply-its-new-generation-dual-inverter-solution-to-two-leading-chinese-automakers/)

### 把假设替换成可执行的订单

仅将2027年交付批次作为演算对象，实际未来可竞标量未知，各已知平台未定点数量也未知，不按零处理。将目标年度同一平台的排产与上牌错期单列；以同年未分配采购通知、供方批准文件、分配比例和净合格产能替换假设。核对净价是否含税、是否含驱动板与散热器，且属于同一料号、同一年度、同一采购方。所查公开文件没有全国采用率、未定点数量或同口径成交单价，实际全国外采额与任何厂商可得份额仍未知。

复算路径：Raw保留披露单位（整车为万辆，公司预计产能为只/年），Bridge区分登记与产销；Model蓝色单元格为假设，三列互不相加。金额仅用人民币。实物市场用近似量，最后可交付量向下取整。CSV独立提供原始披露数、NE时代独立统计、口径换算、带批次说明的假设和结果。

## 07 资料来源

<a name="user-content-ref-1"></a>

[\[1\]](https://gonganting.yn.gov.cn/zwgk/fdzdgkxx/sjxx/202601/t20260126_3722521.html) **公安部，经云南省公安厅发布**。2026-01-26，“新能源汽车保有量”段，2025年新增与存量。

<a name="user-content-ref-2"></a>

[\[2\]](https://www.mee.gov.cn/hjzl/sthjzk/ydyhjgl/202612/W020261216397304314223.pdf#page=9) **生态环境部，《中国移动源环境管理年报（2026年）》**。2026-12-15；印刷第1–2页／PDF第8–9页：车型销量、保有量和新注册。

<a name="user-content-ref-3"></a>

[\[3\]](https://gat.hunan.gov.cn/gat/jwgk/zfxxgk/xxgkml/tjsj/202507/t20250716_33740868.html) **公安部，经湖南省公安厅发布**。2025-07-16，2025年上半年新增登记段。

<a name="user-content-ref-4"></a>

[\[4\]](https://www.shanghai.gov.cn/nw17239/20260716/d02e2c271c054c8b98ab5069ec2c7a35.html) **公安部统计，上海市政府发布**。2026-07-16，上半年新注册与6月底存量段。

<a name="user-content-ref-5"></a>

[\[5\]](https://www.miit.gov.cn/jgsj/zbys/qcgy/art/2026/art_4c5ed7009d21485da32b2a01abcf2819.html) **工信部，2025年12月汽车工业经济运行情况**。2026-01-14，第二、三节，全年产销和出口；中汽协数据。

<a name="user-content-ref-6"></a>

[\[6\]](https://www.miit.gov.cn/gxsj/tjfx/zbgy/qc/art/2026/art_cd92b17515fc4b64a96e7e830a92c299.html) **工信部，2026年11月汽车工业经济运行情况**。2026-12-10，第二、三节，1–11月产销和出口；中汽协数据。

<a name="user-content-ref-7"></a>

[\[7\]](https://www.nio.com/news/nio-launches-first-autonomous-driving-model-et7) **蔚来，ET7首发披露**。2021-01-09，前后电机及SiC动力系统段。

<a name="user-content-ref-8"></a>

[\[8\]](https://www.onsemi.com/company/newsroom/news-and-insights/nio-selects-high-efficiency-silicon-carbide-traction-power-modules-from-onsemi) **安森美，蔚来下一代车主驱模块定点**。2022-05-11，VE-Trac Direct六单元模块段。

<a name="user-content-ref-9"></a>

[\[9\]](https://www.onsemi.com/download/system-solution-guide/pdf/ssg8219-pd-d.pdf#page=4) **安森美，主驱逆变器应用指南**。文件元数据2025-03-07；PDF第4页，Power Stage三种实现。

<a name="user-content-ref-10"></a>

[\[10\]](https://micro.rohm.com/en/financial/ir-news-releases/250623_news_en.pdf#page=1) **罗姆，一汽丰田bZ5的主驱功率模块**。2025-06-23，PDF第1页前三段及第2页公司简介：裸片、模块、车型和预计产能。

<a name="user-content-ref-11"></a>

[\[11\]](https://www.valeo.com/en/valeo-is-awarded-contracts-to-supply-its-new-generation-dual-inverter-solution-to-two-leading-chinese-automakers/) **法雷奥，中国车厂插混双逆变器合同**。2025-10-20，公司披露和混动平台适配段。

<a name="user-content-ref-12"></a>

[\[12\]](https://commons.wikimedia.org/wiki/File:Nio_ET7_front_view_%282024-11-30%29.jpg) **茅野ふたば，蔚来ET7实拍，Wikimedia Commons**。2024-11-30拍摄，文件说明、作者及许可；CC BY 4.0。

<a name="user-content-ref-13"></a>

[\[13\]](https://www.ne-time.cn/web/article/38000) **NE时代，本土碳化硅产业的2025**。2026-03-02，开篇电控装机数与份额；机构统计。

<a name="user-content-ref-14"></a>

[\[14\]](https://www.ne-time.cn/web/article/39336) **NE时代，2026年H1乘用车功率模块**。2026-08-10，开篇数字及文末计数说明；机构统计。

## 图片来源与许可

[Nio ET7 front view (2024-11-30)](<https://commons.wikimedia.org/wiki/File:Nio_ET7_front_view_%282024-11-30%29.jpg>) · 茅野ふたば · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

2024年蔚来ET7实拍，展示新能源汽车，不证明某一具体逆变器或模块配置。 原始照片未裁剪。
