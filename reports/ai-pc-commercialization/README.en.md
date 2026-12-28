# AI PC Replacement Demand and On-Device AI Commercialization

Weltin Shao　｜　Data as of December 2026

Keywords: AI PCs, PC replacement, on-device inference, neural processing units, hybrid AI, PC profitability

[中文](README.md) · [Download PDF](output/ai-pc-commercialization-report-en.pdf) · [Main model Excel](output/ai_pc_commercialization_evidence.xlsx) · [Supplemental calculations: premium shipments and on-device inference labor cost](../../output/ai-pc-commercialization-decision-supplement.xlsx) · [Source log](source_log.csv)

## 01　Volume and pricing in the PC market

The global personal computer market recovered in 2025. Gartner's preliminary figures showed annual shipment growth of 9.1%, supported in part by Windows 11 upgrades, enterprise device renewal and recovering consumer demand. In 2026, rising costs for memory and other components changed purchasing behavior among channel partners and customers. Worldwide PC shipments reached approximately 62.8 million in the first quarter, up 4% year on year, then fell to 55.351 million in the third quarter, down 22.4%. Over the same period, Lenovo reported growth in AI PC shipments and revenue, while HP increased Personal Systems revenue despite falling unit volume.[\[1\]](#user-content-ref-1)[\[2\]](#user-content-ref-2)[\[3\]](#user-content-ref-3)[\[12\]](#user-content-ref-12)[\[13\]](#user-content-ref-13)

**Exhibit 01    PC shipments by major global vendor｜Gartner preliminary channel sell-in estimates; Unit: thousand units**

![PC shipments by major global vendor](assets/pc-shipments.en.svg)

Sources: [\[1\]](#user-content-ref-1) Gartner, October 12, 2026, Table 1 (the published 2025 Other category does not reconcile with the total; the exhibit shows the six named vendors).

Gartner covers desktop and notebook PCs running Windows, macOS and Chrome OS, measuring shipments into distribution channels. All six leading vendors recorded volume declines in the third quarter of 2026: Lenovo, HP and Dell shipments fell 22.4%, 30.9% and 25.4%, respectively, while Apple's shipments fell 7.1%. Gartner attributed the market shift to higher device prices following component cost increases, reduced availability of inexpensive configurations and business spending focused on selected high-performance devices.[\[1\]](#user-content-ref-1)

PC unit volume, revenue and product mix depend on different factors. Conventional replacement demand reflects device age, security updates, budgets and equipment prices. Additional demand for on-device AI depends on whether a device can perform everyday tasks that previously required manual work or cloud processing. Drawing on public shipment estimates, corporate financial results and technical specifications, this report examines replacement demand, the commercial progress of AI PCs, device manufacturers' profitability and the purchasing economics of local and cloud inference.

### Regional demand and price bands

**Exhibit 02    PC market trends in mainland China and the United States｜Omdia research estimates; Unit: million units, %**

| Region and metric | Period | Shipments or share | YoY |
| --- | --- | ---: | ---: |
| Mainland China PCs | 2026Q2 | 11.4 | +11% |
| Mainland China desktops | 2026Q2 | 4.3 | +42% |
| Mainland China notebooks | 2026Q2 | 7.1 | −2% |
| Mainland China desktops | 2026Q3 | 3.0 | −9% |
| Mainland China notebooks | 2026Q3 | 7.3 | −9% |
| US PCs (excluding tablets) | 2026Q3 | 15.3 | −13.6% |
| Mainland China shipments below USD 500 (Omdia price-band definition) | 2026Q3 | 15% | — |
| Share of US PCs priced at USD 1,500 or above | 2025Q3 → 2026Q3 | 15.0% → 27.0% | — |

Sources: [\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5)[\[6\]](#user-content-ref-6) Omdia, September 22, December 9 and December 21, 2026.

Mainland China's second-quarter shipments of 11.4 million PCs were supported primarily by commercial renewal demand. Commercial shipments grew 29% year on year, while consumer shipments declined 2%. Third-quarter desktop and notebook shipments reached 3.0 million and 7.3 million, respectively, both down 9%. Omdia also reported 7% growth in public-sector shipments, a 7% decline in enterprise shipments and declines of up to 20% among small and medium-sized businesses. Procurement budgets and refresh cycles therefore differ across customers: public-sector projects can sustain orders for specified configurations, whereas smaller businesses and consumers are particularly sensitive to rising initial purchase costs.[\[4\]](#user-content-ref-4)[\[5\]](#user-content-ref-5)

In the US, the USD 1,500-and-above band rose from 15% of shipments in Q3 2025 to 27% in Q3 2026, while shipments below USD 700 fell 28.7%. The same Omdia release puts current US PC shipments, excluding tablets, at 15.3 million, down 13.6% year on year. Using its rounded inputs, premium-band volumes were approximately 15.3/(1−13.6%)×15% = 2.66 million a year earlier and 15.3×27% = 4.13 million currently, or about 55.5% growth. These are approximate channel shipments, not retail sell-through. Rising prices from cost pressures, supply constraints and changing product mix may contribute alongside demand for better configurations. Assess sustainability through like-for-like transaction prices, post-discount contribution and customers’ willingness to pay separately for AI functions.[\[6\]](#user-content-ref-6)

**Exhibit 03    Worldwide PC shipment outlook｜IDC November 2026 forecast; Unit: million units, %**

| Period | Forecast shipments | Forecast YoY |
| --- | ---: | ---: |
| 2026 | 255 | −13.9% |
| 2027 | 227 | −11.2% |

Sources: [\[7\]](#user-content-ref-7) IDC Worldwide Quarterly Personal Computing Device Tracker, November 2026 forecast.

IDC covers desktops, notebooks and workstations in this forecast. Calendar 2026 has not yet finished; the figures for both years represent forecasts. Three variables deserve particular attention when assessing future replacement demand: whether component prices ease, whether less expensive configurations become available again, and how long companies take to absorb inventory purchased ahead of price increases. AI PCs can compete for targeted procurement budgets, while overall market volume remains exposed to these broader conditions.

## 02　Windows refresh cycles and procurement decisions

Windows 10 reached the end of regular support for the relevant mainstream versions on October 14, 2025. Reduced access to security fixes and changing enterprise application requirements encourage replacement of some devices. Eligible older hardware can also upgrade to Windows 11 directly or enroll in Extended Security Updates (ESU). As of the report cutoff, Microsoft's consumer program provides security updates through October 12, 2027 for eligible enrolled personal-use devices. Commercial licenses follow separate terms: standard volume licensing starts at USD 61 per device for Year 1, doubles in each subsequent year and is available for up to three years. Customers first enrolling in Year 2 must also purchase Year 1.[\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9)

**Exhibit 04    Operating-system migration options｜Microsoft requirements and standard ESU pricing; Unit: USD/device, GB, TOPS**

| Option | Eligibility or published requirement | Procurement implications |
| --- | --- | --- |
| Keep device and upgrade to Windows 11 | Compatible processor, at least 4 GB memory, 64 GB storage, TPM 2.0 and other requirements | Retain existing hardware; verify applications and drivers |
| Consumer ESU | Eligible and enrolled; US one-time paid option of USD 30, with other enrollment options | Plan renewal within the limited security-update window |
| Commercial ESU | Standard licensing: USD 61, 122 and 244 in Years 1, 2 and 3; USD 427 cumulative | Compare deferred replacement costs for legacy application users |
| New conventional Windows 11 PC | Meets Windows 11 requirements and actual business needs | Renew hardware lifespan and compatibility |
| Copilot+ PC | NPU 40+ TOPS, 16 GB memory, 256 GB storage and other eligibility | Add specific local AI capability during conventional replacement |

Sources: [\[8\]](#user-content-ref-8)[\[9\]](#user-content-ref-9)[\[10\]](#user-content-ref-10) Microsoft ESU and Windows 11 specifications. Commercial fees refer to standard volume licensing; particular virtualization arrangements have separate provisions.

The cumulative USD 427 commercial ESU fee covers security-update licenses. Companies must also pay for maintenance, application compatibility and ongoing device administration. For a business that has already paid for the second year and still needs to retain devices, the relevant forward budget includes the additional USD 244 in Year 3, rather than charging the full USD 427 again. A device that can upgrade directly to Windows 11 may continue to perform its existing daily work. Operating-system migration principally addresses security and compatibility; additional AI functionality should be assessed against separate workload requirements.

Microsoft Copilot+ PC is a Windows 11 device category defined by specific hardware eligibility. IDC employs a broader AI PC taxonomy centered on integrated acceleration for efficient local AI execution. IDC's AI-enabled PC forecast segments devices into NPU-only, high-performance discrete GPU-only, and combined NPU-plus-GPU groups. AI PC shipment statistics thus encompass multiple hardware types with different degrees of software support. This report retains each publisher's original classification and assesses enterprise procurement against functionality, sustained usage and measurable benefits.[\[10\]](#user-content-ref-10)[\[11\]](#user-content-ref-11)

## 03　Lenovo's commercial progress in AI PCs

For the second quarter of FY2026/27, ended September 30, 2026, Lenovo disclosed figures for AI PCs, premium PCs with average selling prices of USD 800 or above, and its Intelligent Devices Group (IDG). AI PC shipments rose from 6.4 million to 7.6 million year on year; their share of Lenovo's own PC shipments increased from 33.0% to 50.7%. AI PC revenue grew 48% and Lenovo held 25.2% of worldwide AI PC shipments by unit. Lenovo cites IDC data updated as of November 17, 2026 for these figures.[\[12\]](#user-content-ref-12)

**Exhibit 05    Lenovo AI PC and premium PC shipment mix｜Categories reported separately and may overlap; Unit: million units, %**

![Lenovo AI PC and premium PC shipment mix](assets/lenovo-mix.en.svg)

Sources: [\[12\]](#user-content-ref-12) Lenovo Q2 FY2026/27 results presentation, p. 19.

AI PC shipments increased by 1.2 million units, approximately 18.8%, alongside the 48% increase in revenue. Both absolute volume and the share of Lenovo's device portfolio rose for this configuration category despite a challenging PC market. To isolate a premium for AI functionality itself, the next step is to examine actual selling prices for comparable products of the same brand with similar CPU, memory, display and battery specifications, and verify separately attributable AI software subscriptions or service revenue.

Premium PC shipments moved from 9.6 million units to 9.5 million, while their share rose from 49.6% to 63.1%. The contrasting directions show how a shift in mix allowed Lenovo to maintain the scale of higher-priced shipments despite lower volume for other configurations. Premium PC revenue grew 22.3%, highlighting the role of mix and pricing in revenue growth. AI PC and premium PC categories can overlap; the reported volumes and revenue growth rates measure each category separately.[\[12\]](#user-content-ref-12)

**Exhibit 06    Lenovo Intelligent Devices Group performance｜IDG segment; Unit: USD million, %**

| Metric | Q2 FY2025/26 | Q2 FY2026/27 |
| --- | ---: | ---: |
| IDG revenue | 15,107 | 17,365 |
| IDG operating profit | 1,101 | 1,226 |
| IDG operating margin | 7.3% | 7.1% |

Sources: [\[12\]](#user-content-ref-12) Lenovo results presentation, p. 18.

IDG revenue and operating profit increased approximately 15% and 11%, respectively, while operating margin slipped 0.2 percentage points. IDG includes PCs, smartphones, other devices and related businesses, so revenue, costs and profits across those activities contribute to segment results. The available segment figures establish that operating profit increased across the devices business. Quantifying the separate contribution of AI PCs requires product-level costs, support obligations and channel transactions. For component suppliers, Lenovo's growing AI PC shipments provide an observed reference for order volumes; for on-device application developers, the next step is to establish active use and subsequent customer purchases.

## 04　Device manufacturer profitability and pricing

Lenovo's Intelligent Devices Group, HP's Personal Systems (PS) business and Dell's Client Solutions Group (CSG) are disclosed operating segments. HP and Dell report commercial and consumer revenue separately, allowing examination of the composition of purchasing demand. Reporting periods and segment boundaries differ, so each company's latest quarter is compared with its own prior-year quarter.

**Exhibit 07    Three device-related segments in their latest fiscal quarters｜Company-reported definitions; Unit: USD million, %**

| Company and segment metric | Prior-year quarter | Latest quarter |
| --- | ---: | ---: |
| Lenovo IDG revenue | 15,107 | 17,365 |
| Lenovo IDG operating profit | 1,101 | 1,226 |
| Lenovo IDG operating margin | 7.3% | 7.1% |
| HP PS revenue | 10,353 | 11,751 |
| HP Commercial PS revenue | 6,971 | 8,601 |
| HP Consumer PS revenue | 3,382 | 3,150 |
| HP PS earnings from operations | 597 | 349 |
| HP PS operating margin | 5.8% | 3.0% |
| Dell CSG revenue | 12,478 | 12,886 |
| Dell Commercial CSG revenue | 10,621 | 11,300 |
| Dell Consumer CSG revenue | 1,857 | 1,586 |
| Dell CSG operating income | 748 | 704 |
| Dell CSG operating margin | 6.0% | 5.5% |

Sources: [\[12\]](#user-content-ref-12)[\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15)[\[25\]](#user-content-ref-25) Quarters ended September 30, October 31 and October 30, 2026 for Lenovo, HP and Dell respectively, with their corresponding prior-year periods.

HP's commercial PS revenue increased USD 1.630 billion in the latest quarter and consumer PS revenue declined USD 232 million, producing a USD 1.398 billion increase in segment revenue. However, operating earnings fell from USD 597 million to USD 349 million as cost and expense changes affected the profitability of additional sales. Dell's commercial CSG revenue increased USD 679 million, consumer CSG revenue decreased USD 271 million and segment revenue rose USD 408 million. Segment operating income decreased USD 44 million. In both cases commercial purchases of equipment and related services supported revenue growth, while the profitability of higher device prices depended on cost management.[\[14\]](#user-content-ref-14)[\[15\]](#user-content-ref-15)

### HP's full-year pricing, volume and gross profit

**Exhibit 08    HP Personal Systems costs and profit｜Fiscal years ended October 31; Unit: USD million, %**

| Metric | FY2025 | FY2026 |
| --- | ---: | ---: |
| Revenue | 38,532 | 43,982 |
| Cost of revenue | 32,877 | 38,277 |
| Gross profit (calculated) | 5,655 | 5,705 |
| Gross margin (calculated) | 14.68% | 12.97% |
| Operating expenses | 3,601 | 3,778 |
| Earnings from operations | 2,054 | 1,927 |
| Operating margin | 5.3% | 4.4% |

Sources: [\[13\]](#user-content-ref-13) HP FY2026 Form 10-K, p. 37 and Note 2 to the consolidated financial statements. Gross profit equals segment revenue less cost of revenue.

Full-year Personal Systems revenue increased USD 5.450 billion. Commercial revenue grew from USD 27.438 billion to USD 32.176 billion, accounting for approximately 86.9% of the increase. Cost of revenue rose USD 5.400 billion, leaving only USD 50 million of incremental gross profit. Operating expenses increased USD 177 million, and operating earnings consequently declined USD 127 million. Gross margin fell from 14.68% to 12.97%. The annual report attributes gross-margin compression mainly to higher commodity costs, partially offset by pricing actions and favorable currency movements. Higher average selling prices can support revenue, while the retained profit depends on how memory, storage, displays, processors and after-sales costs change.[\[13\]](#user-content-ref-13)

**Exhibit 09    HP Personal Systems volume and pricing changes｜FY2026 vs. FY2025, company reported; Unit: %**

| Business | Unit volume YoY | Average selling price YoY | Revenue YoY |
| --- | ---: | ---: | ---: |
| Total PS | −10.9% | +28.3% | +14.1% |
| Commercial PS | −9.6% | +30.0% | +17.3% |
| Consumer PS | −12.9% | +22.4% | +6.4% |

Sources: [\[13\]](#user-content-ref-13) HP FY2026 Form 10-K, p. 37.

HP attributes its higher average selling prices primarily to pricing actions in response to commodity costs, product-mix changes and favorable currency effects. Commercial average selling prices increased 30%, with favorable mix changes toward premium products contributing; consumer average selling prices increased 22.4%, partly offset by unfavorable mix shifts. Premium device economics therefore need to be assessed against three types of evidence: inclusion in targeted purchasing programs, revenue sufficient to cover hardware costs, and repeat purchases or recurring services. Revenue growth driven by price increases alone offers limited evidence of lasting competitive advantage.

## 05　On-device hardware and actual workloads

A neural processing unit (NPU) accelerates selected neural-network computations. CPUs, GPUs and NPUs can handle different tasks, while the effective capacity of local models depends on memory capacity and bandwidth, software runtimes, model compression and thermal management. For smaller language models, a sufficiently equipped device with compatible software can handle text generation and summarization locally. Larger models or workflows requiring complex external tools can be routed to cloud resources where data permissions allow.

**Exhibit 10    Published specifications of selected on-device AI platforms｜Manufacturer specifications, not measured task performance; Unit: TOPS, GB**

| Platform or category | Advertised NPU peak or threshold | Other configuration or conditions |
| --- | ---: | --- |
| Copilot+ PC eligibility | 40+ | Minimum 16 GB memory, 256 GB storage |
| Intel Core Ultra Series 3 top SKUs | Up to 50 | Configuration varies by SKU |
| AMD Ryzen AI Max+ 395 | Up to 50 | Up to 128 GB system memory, device configurations vary |
| Qualcomm Snapdragon X2E-78-100 | 80 | Actual capability depends on laptop configuration and software support |

Sources: [\[10\]](#user-content-ref-10)[\[22\]](#user-content-ref-22)[\[23\]](#user-content-ref-23)[\[24\]](#user-content-ref-24) Microsoft, Intel, AMD and Qualcomm specifications.

TOPS means trillions of operations per second. Nominal figures indicate the scope of hardware acceleration. For actual workloads, buyers should measure time to first token, generation speed and sustained power consumption using a specified model, numerical precision, input length and output quality standard. Larger shared memory can accommodate additional model weights and context; operating systems, other applications, intermediate model data and caches require memory as well. Consequently, installed memory and software compatibility are as important to deployment as nominal NPU performance.

Microsoft's Windows AI APIs use locally executed models on supported devices for functions including language, speech and visual processing; required Windows builds, SDKs and GPU or NPU support differ by API. In addition to meeting platform eligibility, developers must handle model downloads and updates, device compatibility and failures. Reusing an application across device models and hardware generations offers more scalable economics than developing a separate implementation for every new device.[\[16\]](#user-content-ref-16)

### From product demonstrations to user workflows

**Exhibit 11    Acceptance criteria for on-device workflows**

| Workflow | Technical verification | Commercial metrics |
| --- | --- | --- |
| Document summarization and structured extraction | Completeness of key information, error rates, first-response and sustained generation speeds | Accepted tasks per user per workday, review and rework time |
| Offline meeting transcription and translation | Recognition and translation quality under consistent language, noise and vocabulary, power use | Meeting hours actually processed, editing time, battery runtime |
| Local search and document retrieval | File permissions, index coverage, response time, verifiable references | Time to find accurate information, task completion rate |
| Multi-tool and agentic workflow | End-to-end duration and success under common tool interfaces, objectives and permissions | Manual interventions, verified time saved, renewals |

Source: Author's analytical framework

In December 2026, MLCommons released MLPerf Client v2.5, incorporating Qwen3 8B and Phi-4 Mini Instruct into baseline language-model tests and extending workflows such as local document retrieval, data analysis and tool use. It reports responsiveness and throughput, and agentic tests also report complete task time and tool execution durations. Separate offline accuracy tests qualify acceleration paths for the benchmark. Procurement teams can then test representative business documents, meetings or workflows of their own, measuring acceptance rates, latency and energy per completed task to connect hardware capabilities with actual costs.[\[18\]](#user-content-ref-18)[\[19\]](#user-content-ref-19)

Microsoft published a customer case for Levi Strauss & Co., reporting that 400 Surface Copilot+ PCs had already been deployed. Employees also used Microsoft 365 Copilot to retrieve information and create presentations. This case demonstrates how device renewal, endpoint management and AI software can enter workplace environments together. Evaluating the separate value of on-device AI requires information on actual feature usage, the proportion processed locally, completion time relative to the earlier cloud workflow and configurations chosen in subsequent purchases.[\[20\]](#user-content-ref-20)

Local execution also involves governance of data. Recall, for example, uses screen snapshots for retrieval. Microsoft enables administrators to control its availability on managed devices and lets users opt in to snapshot saving; relevant information is protected by security mechanisms. Before launch, companies should define what data may be recorded, retention periods, access permissions and which tasks may be submitted to cloud services. In offline or sensitive-information settings, these requirements can themselves shape procurement. Where authorized cloud use is acceptable, combining local and cloud resources can balance device constraints and model capability.[\[17\]](#user-content-ref-17)

## 06　Local and cloud inference economics

The following scenario compares the cost of buying a conventional PC during a planned device refresh and using a cloud API against the cost of buying a PC with incremental AI capability, running requests locally first and sending requests that fail to qualify to the cloud. Both routes must first meet the same task-quality, response-time and data-permission criteria. The workload and test conditions are author assumptions.

Two independent cloud-price scenarios use OpenAI's published Standard short-context, uncached-input rates as of December 24, 2026. GPT-6 Luna costs USD 0.10 per million input tokens and USD 0.50 per million output tokens; GPT-6.1 Terra costs USD 1 and USD 5, respectively. Each model requires separate quality acceptance. The price scenarios illustrate how different cloud fees affect the economics of on-device execution.[\[21\]](#user-content-ref-21)

Assume a three-year device life, with 240 workdays per year. At a planned refresh, an AI-capable configuration costs USD 200 more than a conventional device, adds USD 30 in initial software deployment and adds USD 20 in annual support for three years. Total incremental fixed cost is therefore USD 290. Each task comprises 3,000 uncached input tokens and 700 billable output tokens, including billable reasoning tokens. Each local attempt lasts 30 seconds, consumes an incremental average of 20 watts, and electricity costs USD 0.20/kWh. Every task is attempted locally; 80% are assumed to satisfy quality and latency criteria, and the remaining 20% receive one complete authorized cloud request. Both routes are assumed to finish the same number of accepted tasks.

Let d denote accepted tasks per workday and N = 720d denote total three-year tasks. Cloud cost per request p = (3,000 × input rate + 700 × output rate) / 1,000,000. Electricity per local attempt e = 20 / 1,000 × 30 / 3,600 × 0.20, approximately USD 0.00003333. If q is local acceptance rate, three-year all-cloud direct cost is Np, and hybrid direct cost is 290 + N[e + (1 − q)p]. Electricity consumed by failed local attempts and the fees for fallback requests are both counted. Current published API rates are held constant solely for the scenario.

**Exhibit 12    All-cloud and hybrid inference costs by use frequency｜Author's three-year scenario; Unit: USD/device**

![All-cloud and hybrid inference costs](assets/inference-tco.en.svg)

Sources: [\[21\]](#user-content-ref-21) published API rates; device, deployment, usage and electricity figures are author assumptions. The panels have different vertical scales; compare the actual USD amounts.

At the Luna rate, each cloud request costs USD 0.00065. With 100 tasks per workday, or 72,000 tasks over three years, all-cloud costs USD 46.80 and the hybrid solution costs USD 301.76. At 300 tasks per day, costs are USD 140.40 and USD 325.28, respectively. At the Terra rate, each cloud request costs USD 0.0065. At 100 tasks per day, all-cloud costs USD 468 and hybrid costs USD 386, saving USD 82. At 300 tasks per day, the costs are USD 1,404 and USD 578, saving USD 826. Inexpensive cloud service limits the device premium recoverable through API savings alone; frequent, expensive cloud tasks that can be completed locally offer greater potential direct savings.

With q = 80%, if qp exceeds e, the variable saving per accepted task is qp − e. Break-even daily task volume equals 290 / [720(qp − e)], rounded up. The Luna and Terra pricing scenarios require approximately 828 and 78 tasks per workday, respectively. At 30 seconds per local attempt, 828 attempts require approximately 6.9 hours, before additional work, review or fallback time. Actual device availability and qualified task demand determine whether this volume is achievable even when the cost calculation reaches break-even.

**Exhibit 13    Local acceptance rate and headroom for a hardware premium｜Author's scenario, Terra pricing, 100 tasks per day; Unit: %, USD/device**

| Local acceptance rate | Three-year all-cloud cost | Three-year hybrid cost | Hybrid savings | Maximum recoverable hardware premium |
| ---: | ---: | ---: | ---: | ---: |
| 40% | 468.00 | 573.20 | −105.20 | 94.80 |
| 60% | 468.00 | 479.60 | −11.60 | 188.40 |
| 80% | 468.00 | 386.00 | 82.00 | 282.00 |
| 100% | 468.00 | 292.40 | 175.60 | 375.60 |

Sources: [\[21\]](#user-content-ref-21) published API rates; remaining figures are author assumptions and calculations.

At 100 daily tasks and Terra rates, a local acceptance rate of approximately 62.48% is required to cover USD 290 of incremental fixed expense, calculated as (290 / 72,000 + e) / p. A fall from 80% to 60% turns the three-year direct savings of USD 82 into additional cost of USD 11.60. At 80% acceptance, the maximum recoverable hardware premium is USD 282: the variable savings over three years less the USD 30 deployment and USD 60 support costs. Procurement teams can test a small set of workloads for actual acceptance before selecting configurations at observed prices.

The Terra baseline (80% local acceptance, 100 daily tasks, 72,000 over three years) leaves only USD 82/device in direct savings, approximately USD 0.001139/task. Net additional labor cost above the all-cloud comparator in excess of that amount reverses the saving. At an illustrative loaded labor rate of USD 30/hour, allowable incremental labor totals 82/30 ≈ 2.73 hours over three years: about 0.137 seconds per task, or 0.683 seconds per fallback if all net extra labor occurs in the 14,400 fallbacks. A pilot should measure actual human review and rework time in both workflows against common task and acceptance standards. A 30-second device runtime is not 30 seconds of staff time; subtract labor required by the all-cloud workflow. Quantify validated labor savings and offline benefits separately. Customers with compatible devices should assess the capabilities of existing CPUs or GPUs first and compare incremental processor, memory and other configuration costs at the next planned refresh.

## 07　Device premiums and software economics

Commercial returns from on-device intelligence require manufacturers, chip suppliers and software providers to deliver their respective products and services. Device revenue comes from delivered equipment and related services; additional computing capability incurs processor, memory, validation, channel and after-sales costs. Software developers must convert an installation into regular usage, renewals or service contracts. Both the premium a customer can pay and the gross profit retained by the manufacturer therefore need examination.

Consider an independent hypothetical business AI PC project. A conventional configuration sells for a net USD 900 and costs USD 710 per unit. The AI configuration incurs USD 100 of incremental unit cost, covering additional hardware and quality or warranty provisions classified as cost of revenue, plus USD 10 million of one-off incremental development and validation expenditure. Holding channel conditions and sales volume constant, the scenario compares different realizable prices. These assumed prices and costs are independent from the buyer scenario in the preceding section.

**Exhibit 14    AI configuration pricing and recovery of project investment｜Unit: USD/device, %, devices**

| Net price premium per unit | AI configuration net price | Unit gross profit | Gross margin | Incremental gross profit versus conventional | Incremental-configuration units needed to cover fixed cost |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 80 | 980 | 170 | 17.35% | −20 | No recovery through incremental gross profit |
| 150 | 1,050 | 240 | 22.86% | 50 | 200,000 |
| 200 | 1,100 | 290 | 26.36% | 100 | 100,000 |

Source: Independent author scenario

The conventional configuration earns USD 190 gross profit per unit. At an actual net price premium of USD 80, additional costs exceed the premium and the AI configuration contributes USD 20 less gross profit per device. A USD 150 premium adds USD 50 of gross profit per device; recovering USD 10 million of incremental fixed development expense requires 200,000 units. At a USD 200 premium, 100,000 units are needed. Incremental unit gross profit equals net price premium less incremental cost of revenue; the recovery volume equals fixed investment divided by positive incremental unit gross profit, rounded up. This compares incremental contribution at equal sales volumes in place of conventional configurations. Overall sales volume, payment terms, discounts and inventory can affect actual cash recovery.

Lenovo's 48% AI PC revenue growth and approximately 18.8% shipment growth demonstrate that this category already sells at scale. HP's 28.3% full-year average PC selling-price increase alongside declining Personal Systems gross margin shows how the profit implication of price increases depends on costs. Together, these observed results motivate analysis of distinct opportunities: high-specification devices with paid repeat purchases, local applications reusable across hardware platforms, and ongoing services that improve buyers' costs or endpoint management. Each has a distinct source of revenue.

**Exhibit 15    Metrics from device delivery to recurring business**

| Business | Activities | Evidence to obtain |
| --- | --- | --- |
| Devices and core components | Pricing, inventory, delivery and quality assurance | Accepted units, net revenue per device, incremental material and support costs, inventory turnover |
| Local AI applications | Model adaptation, cross-platform execution, feature releases | Adaptation hours per platform, active tasks per workday, accepted completion rates on the same workload |
| Enterprise management and hybrid services | Data management, version updates, cloud routing and maintenance | Paid devices or seats, fallback rate, service cost per unit, renewals and collection |
| Channels and after-sales | Actual sales, returns, repair and deployment | End sales volume, discounts, return rates and maintenance time |

Source: Author's analytical framework

Businesses monetizing devices should integrate price premiums, accepted shipments and inventory management when planning funding needs. Software and service firms should establish whether active tasks convert into paid contracts. Increased hardware coverage can make applications available to more users, while sustained purchasing depends on demonstrated value in actual use.

## 08　Conclusions and outlook

At the research cutoff, worldwide PC demand is affected by rising component costs and purchases brought forward in earlier periods. Higher-priced products have gained shipment share in several markets, while Lenovo AI PC shipments rose from 6.4 million to 7.6 million. At the same time, its premium PC shipments decreased slightly, and profitability at HP and Dell's device-related segments came under pressure. Lenovo AI PCs rose from 33.0% to 50.7% of its own PC shipments, while premium PC shipments decreased from 9.6 million to 9.5 million despite the premium share rising from 49.6% to 63.1%. HP’s FY2026 Personal Systems ASP increased 28.3% year on year, but gross margin decreased from 14.68% to 12.97%, and segment operating earnings fell from USD 2.054 billion to USD 1.927 billion. Current commercial opportunity is therefore apparent in the evolution of device configurations and targeted procurement, while manufacturers need to assess cost pass-through and actual incremental gross profit.

In the near term, enterprise Windows migration and normal device replacement remain important routes for AI PCs to reach customer environments. Hardware and component companies should monitor executable orders, approved customer budgets, recovery in availability of lower-priced configurations and changes in cost of revenue. They should distinguish customers replacing devices for security upgrades from those allocating additional budget for local AI. Application developers can begin with defined workflows such as document summaries, meetings and cross-document search, validating task acceptance, power consumption and completion time under comparable conditions. More complex tool-using workflows can incorporate controlled cloud fallback where data permissions allow.

Over the medium term, as PC acceleration capabilities improve, local applications may run on a broader range of hardware. Customers can establish common acceptance criteria and expand deployment in stages across suitable departments. The scenario in this report shows how cloud prices, local acceptance rates and usage intensity materially change cost advantage even at the same device premium. In the three-year scenario in Section 06, break-even volumes at Luna and Terra rates are 828 and 78 tasks per workday, respectively; at Terra rates and 100 daily tasks, local acceptance must reach approximately 62.48% to cover incremental fixed costs. These conditions are directly reproducible for customer budgets; test whether net additional labor costs versus all-cloud stay within the baseline’s USD 82/device over three years. Software and service providers should raise real-workload coverage, reduce cross-device adaptation and maintenance costs, and use paid renewals and service revenue to validate customer value. For device manufacturers, the independent Section 07 scenario gives USD 50 incremental gross profit per unit at a USD 150 realizable net price premium and USD 100 incremental unit cost. Recovering USD 10 million of development expenditure requires delivering 200,000 units, illustrating how pricing and scale determine recovery.

Over the longer term, the personal computer may evolve from an endpoint that runs standalone office applications into an intelligent computing interface cooperating with cloud models. The pace will depend on local-model effectiveness, hardware and energy constraints, governance and sustainable software business models. Monitor workload performance and quality, device and model adaptation costs, manufacturer unit profitability and customer retention. For investment analysis, large-scale device shipments and sustained customer payments are distinct but related categories of evidence for assessing whether on-device intelligence can generate durable business value.

## Research scope and methodology

This report draws on public information available through December 2026. Channel shipment estimates, segment revenues, hardware specifications, customer cases, forecasts and author scenarios retain their respective definitions. Mainland China price bands retain Omdia’s published USD categories. Section 06 compares incremental direct costs at a planned refresh; actual contract fees, labor, connectivity, licenses, additional data governance, tax and losses from early replacement require separate assessment. The scenario assumes that all accepted tasks are completed on time. Section 07 compares incremental gross profit and fixed investment recovery at equal sales volumes, rather than forecasting accounting profit, working capital or individual securities returns.

## Sources

<a name="ref-1"></a><a name="user-content-ref-1"></a>

[1] [Gartner: Q3 2026 worldwide PC shipment estimates](https://www.gartner.com/en/newsroom/press-releases/2026-10-12-gartner-says-worldwide-pc-shipments-declined-22-point-4-percent-in-third-quarter-of-2026-as-component-cost-inflation-raised-asps)  2026-10-12

<a name="ref-2"></a><a name="user-content-ref-2"></a>

[2] [Gartner: Q1 2026 worldwide PC shipment estimates](https://www.gartner.com/en/newsroom/press-releases/2026-4-10-gartner-says-worldwide-pc-shipments-increased-4-percent-in-first-quarter-of-2026)  2026-04-10

<a name="ref-3"></a><a name="user-content-ref-3"></a>

[3] [Gartner: Q4 2025 and full-year worldwide PC shipments](https://www.gartner.com/en/newsroom/press-releases/2026-1-20-gartner-says-worldwide-pc-shipments-increased-9-point-3-percent-in-fourth-quarter-of-2025-and-9-point-1-percent-for-the-full-year)  2026-01-20

<a name="ref-4"></a><a name="user-content-ref-4"></a>

[4] [Omdia: Mainland China PC shipments in Q3 2026](https://omdia.tech.informa.com/pr/2026/dec/mainland-china-pc-shipments-fall-9percent-in-3q26-as-market-faces-a-further-14percent-decline-in-2027)  2026-12-21

<a name="ref-5"></a><a name="user-content-ref-5"></a>

[5] [Omdia: Mainland China PC market in Q2 2026](https://omdia.tech.informa.com/pr/2026/sep/mainland-china-pc-market-grows-11percent-in-q2-shipments-forecast-to-fall-6percent-in-2026)  2026-09-22

<a name="ref-6"></a><a name="user-content-ref-6"></a>

[6] [Omdia: US PC shipments in Q3 2026](https://omdia.tech.informa.com/pr/2026/dec/us-pc-shipments-forecast-to-fall-below-60-million-units-in-2027-following-a-13point6percent-decline-in-3q26)  2026-12-09

<a name="ref-7"></a><a name="user-content-ref-7"></a>

[7] [IDC: Worldwide PC shipment forecast, November 2026](https://www.idc.com/resource-center/blog/smartphones-and-pcs-forecast-to-drop-by-double-digits-in-2027/)  2026-12 (November 2026 tracker)

<a name="ref-8"></a><a name="user-content-ref-8"></a>

[8] [Microsoft: Windows 10 consumer Extended Security Updates](https://www.microsoft.com/en-US/windows/extended-security-updates)  accessed 2026-12-24

<a name="ref-9"></a><a name="user-content-ref-9"></a>

[9] [Microsoft: Windows 10 commercial Extended Security Updates](https://learn.microsoft.com/en/windows/whats-new/extended-security-updates)  2026-11-10 updated

<a name="ref-10"></a><a name="user-content-ref-10"></a>

[10] [Microsoft: Windows 11 and Copilot+ PC specifications](https://www.microsoft.com/en-us/windows/windows-11-specifications)  accessed 2026-12-24

<a name="ref-11"></a><a name="user-content-ref-11"></a>

[11] [IDC: AI PC taxonomy](https://www.idc.com/resource-center/definitions/what-are-genai-smartphones-and-ai-pcs/)  accessed 2026-12-24

<a name="ref-12"></a><a name="user-content-ref-12"></a>

[12] [Lenovo: Q2 FY2026/27 results presentation](https://investor.lenovo.com/en/financial/results/presentation_2627_q2.pdf#page=18)  2026-11-19

<a name="ref-13"></a><a name="user-content-ref-13"></a>

[13] [HP Inc.: FY2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/47217/000004721726000057/hpq-20261031.htm)  2026-12-04

<a name="ref-14"></a><a name="user-content-ref-14"></a>

[14] [HP Inc.: Fourth quarter FY2026 results](https://investor.hp.com/news-events/news/news-details/2026/HP-Inc--Reports-Fiscal-2026-Full-Year-and-Fourth-Quarter-Results-Announces-Dividend-Increase/default.aspx)  2026-11-24

<a name="ref-15"></a><a name="user-content-ref-15"></a>

[15] [Dell Technologies: Third quarter FY2027 financial results](https://www.dell.com/en-us/newsroom/announcements/dell-technologies-delivers-third-quarter-fiscal-2027-financial-results)  2026-11-24

<a name="ref-16"></a><a name="user-content-ref-16"></a>

[16] [Microsoft: Windows AI APIs and requirements](https://learn.microsoft.com/en-us/windows/ai/apis)  accessed 2026-12-24

<a name="ref-17"></a><a name="user-content-ref-17"></a>

[17] [Microsoft: Manage Recall for Windows clients](https://learn.microsoft.com/en-us/windows/client-management/manage-recall)  accessed 2026-12-24

<a name="ref-18"></a><a name="user-content-ref-18"></a>

[18] [MLCommons: MLPerf Client v2.5 release](https://mlcommons.org/2026/12/mlperf-client-v2-5/)  2026-12

<a name="ref-19"></a><a name="user-content-ref-19"></a>

[19] [MLCommons: MLPerf Client benchmark methodology](https://mlcommons.org/benchmarks/client/)  accessed 2026-12-24

<a name="ref-20"></a><a name="user-content-ref-20"></a>

[20] [Microsoft: Levi Strauss & Co. Surface Copilot+ PCs customer story](https://www.microsoft.com/en/customers/story/26049-levi-strauss-and-company-surface-laptop)  2026 (accessed 2026-12-24)

<a name="ref-21"></a><a name="user-content-ref-21"></a>

[21] [OpenAI: API Standard short-context pricing](https://developers.openai.com/api/docs/pricing?latest-pricing=standard&latest-pricing-expanded=true)  accessed 2026-12-24

<a name="ref-22"></a><a name="user-content-ref-22"></a>

[22] [Intel: Core Ultra Series 3 launch](https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/ces-2026-intel-core-ultra-series-3-debut-first-built-on-intel-18a.html)  2026-01-05

<a name="ref-23"></a><a name="user-content-ref-23"></a>

[23] [AMD: Ryzen AI Max+ 395 specifications](https://www.amd.com/en/products/processors/laptop/ryzen/ai-300-series/amd-ryzen-ai-max-plus-395.html)  accessed 2026-12-24

<a name="ref-24"></a><a name="user-content-ref-24"></a>

[24] [Qualcomm: Snapdragon X2 Elite product page](https://www.qualcomm.com/laptops/products/snapdragon-x2-elite)  accessed 2026-12-24

<a name="ref-25"></a><a name="user-content-ref-25"></a>

[25] [SEC / Dell Technologies: FY2027 Q3 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1571996/000157199626000054/dell-20261030.htm)  2026 (filed before cutoff)

## Related regulatory and exchange filings

[HP: FY2026 Form 10-K (SEC)](https://www.sec.gov/Archives/edgar/data/47217/000004721726000057/hpq-20261031.htm)

[Dell: FY2027 Q3 Form 10-Q (SEC)](https://www.sec.gov/Archives/edgar/data/1571996/000157199626000054/dell-20261030.htm)


## Image credit

[Copilot key](https://commons.wikimedia.org/wiki/File:Copilot_key.jpg)[ · DigitalIceAge](https://commons.wikimedia.org/wiki/User:DigitalIceAge)[ · CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped and resized. Copilot key on a 2024 Lenovo Legion 7i laptop; illustrates an AI interaction entry point, not NPU specifications, AI capabilities or a report sample.
