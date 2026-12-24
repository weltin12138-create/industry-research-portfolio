# 可复算模型 · Financial and operating models

四份 Excel 对应四篇公开研究，不另存一套数字。下载工作簿后，先另存副本，再改输入格，保留公式格和原始披露页。请用支持公式重算的电子表格软件打开；GitHub 的文件预览不计算公式。以下算例均为**作者设定的情景**，不是订单、报价、公司业绩或收益预测。

| 问题 / Model | 工作表、输入与输出 |
|---|---|
| [先进封装材料：客户切换成本与股东回报](../output/company_comparison.xlsx) | 在 `Materials customer cost` 的 B2:C8 输入月投片量、认证覆盖、用料、良率、价格及切换费用，第 14 行输出每片合格晶圆的首年成本。再看 `Materials monthly cash` 和 `Materials equity scenarios` 分析月度资金占用与股权回报。 |
| [国产 AI 芯片：验收、现金流与退出](../output/china_ai_chips_company_comparison.xlsx) | 在 `AI unit economics` 的 B2:D9 调整订单、供货及交付能力、验收率、净售价与成本；第 10、13、14 行分别给出验收量、扣除固定支出后的贡献和盈亏平衡验收量。`AI exit sensitivity` 的 B2:B12 是用于比较融资和退出条件的情景输入。 |
| [半导体国产替代：单位推理成本](../output/semiconductor_substitution_evidence.xlsx) | 在 `情景复算` 的 B:I 输入设备价、折旧年限、年运维、设施功率、有效机时、电价、适配费和达标吞吐；J:M 输出电费、年总成本、全年达标输出和每百万达标词元的成本。先固定任务、质量和时延，再比较两套系统。 |
| [工业人形机器人：工位成本、交付缺口和回款](../output/industrial_humanoid_robots_evidence.xlsx) | 在 `TCO情景复算` 的 C:R 输入班次、需求、设备及运营成本、工时、节拍和验收率；V、W、AC、AD 列分别是实际合格产量、数量缺口、每件成本和需求是否满足。`供应商现金假设` 与 `供应商现金月度复算` 将安装、验收、回款三件事分开计算。 |

### 从输入走到结果 · Four worked checks

1. **材料：认证成本怎样影响首年账单？** 在客户成本表的候选方案中，25,000 片/月 × 80% × 12 个月 × 4 克/片 = 960 公斤/年。以 2,000 元/公斤计，材料采购是 192 万元；加上 12 万元认证费和 8 万元切换损失，首年是 **212 万元**。合格晶圆数为 235,200 片，折合 **9.01 元/合格片**。这是选定材料的成本，不是整片晶圆的制造成本。
2. **芯片：4,800 张验收卡能覆盖固定支出吗？** 8,000 张订单、7,000 张供货能力和 6,000 张安装能力中，安装量先构成瓶颈；80% 验收率对应 4,800 张。每张贡献 12,000 元，合计 5,760 万元，比 6,000 万元固定现金支出少 **240 万元**；盈亏平衡量为 **5,000 张验收卡**。若初始持股 10% 且被两轮融资各稀释 20%，终局持股为 6.4%；5,000 万元投入要回收 3 倍，所需退出股权价值约 **23.44 亿元**。这是静态毛回款倍数计算，非年化回报。
3. **推理：设备便宜，单位成本会怎样？** 首年候选设备采购 90 万元，折旧 3 年，年运维 20 万元，适配费 10 万元，电费 5.76 万元。年总成本 **65.76 万元**，除以 6,000 小时 × 3,600 秒 × 1,500 达标词元/秒，得到 **20.30 元/百万达标输出词元**。同年基准为 15.00 元；候选后续年度不再计首年适配费，降至 17.21 元。底表见[推理成本四组情景](../reports/semiconductor-substitution/data/technical_scenarios.csv)。
4. **工位：用实际合格数还是理论产能？** 单班人工方案年排班 2,000 小时，理论达标产能 127,360 件，需求仅 80,000 件，因此分母为 80,000。10.824 万元年总成本，对应 **1.353 元/合格件**。若产能低于需求，还要查看缺口；只比每件成本会漏掉无法交付的订单。底表见[工位情景表](../reports/industrial-humanoid-robots/data/tco_scenarios.csv)。

**English quick start.** Copy the original workbook; change the assumptions in the input ranges above, not the recorded filings or output formulas. Start with delivered and accepted units when comparing operating economics; use actual receipts when measuring cash. The four examples cover cost per qualified wafer, break-even card acceptance and dilution, inference cost per million qualified output tokens, and cost per accepted factory unit. Values are illustrative, with currencies and physical units as indicated. See the [source-linked datasets](../datasets/README.md) for observations rather than scenarios.

**复核 / Verification.** 在仓库根目录运行 `python models/verify_examples.py`。脚本读取这四个 Excel 的实际输入及对应公式单元格，用独立算式核对上面的结果，并与原情景 CSV 对照。仅需 Python 3.8+，不调用网络，也不修改工作簿。这是指定算例的核验，不是对每个电子表格单元格的审计。
