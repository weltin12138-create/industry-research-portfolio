# China's AI Chips and Accelerators: From Single-Chip Breakthroughs to System-Level Competition

[中文](README.md) | **English**

**Report type:** Industry landscape  
**Author:** Guanqi Shao  
**Data cutoff:** 1 December 2026  
**Financial comparison:** Latest annual fiscal year filed before the cutoff  
**Downloads:** [Chinese PDF](https://github.com/weltin12138-create/industry-research-portfolio/raw/main/output/china-ai-chips-report-zh.pdf) · [English PDF](https://github.com/weltin12138-create/industry-research-portfolio/raw/main/output/china-ai-chips-report-en.pdf) · [Company comparison Excel](https://github.com/weltin12138-create/industry-research-portfolio/raw/main/output/china_ai_chips_company_comparison.xlsx)  
**Supporting files:** [Company comparison](company_comparison.csv) · [Source log](source_log.csv) · [Investment memo](investment_memo.md) · [Quality checklist](quality_checklist.md)

> This report uses public information and is intended for personal research and portfolio demonstration. It is not investment advice, a valuation opinion, or a securities recommendation.

## Summary

Competition in China's AI chips has moved from peak single-chip compute to system-level capability across processors, memory, interconnect, software, clusters, and delivery. Large-model training and inference require high throughput and energy efficiency, but they also require mainstream models to run on stable clusters with acceptable migration cost. Customers ultimately buy a computing platform that can sustain production workloads, not an isolated chip specification.

This report divides the domestic opportunity into six positions: cloud training and inference accelerators, custom ASIC and interconnect, edge AI SoCs, automotive AI SoCs, NPU IP and design services, and FPGA or heterogeneous compute. Huawei Ascend, Cambricon, Hygon, Biren, and Jingjia address cloud or general-purpose acceleration. Intellifusion, Rockchip, and Allwinner focus on edge and device compute. Horizon Robotics and Black Sesame target automotive intelligence, while VeriSilicon and Fudan Microelectronics provide IP, design services, or FPGA capability.[[1]](#user-content-ref-1)–[[12]](#user-content-ref-12)

Chinese suppliers have already created revenue in several segments. Cambricon's FY2025 revenue grew 453.2%, and attributable net profit reached RMB 2.06 billion. Hygon grew 56.9%, with a 17.7% net margin and a 14.6% operating-cash-flow margin. Biren's revenue grew 207.2%, Horizon's grew 57.7%, and Black Sesame's grew 73.4%. These last three companies remain in a phase of high R&D intensity and negative operating cash flow, showing that cloud and automotive high-compute chips require continuous investment in product generations, software, and customer validation.[[1]](#user-content-ref-1)[[2]](#user-content-ref-2)[[9]](#user-content-ref-9)[[10]](#user-content-ref-10)[[11]](#user-content-ref-11)

Edge AI SoCs follow a different commercialization path. Rockchip and Allwinner already generate scale revenue and positive operating cash flow, although unit prices, customer mix, and gross margins are below those of cloud accelerators. Intellifusion grew quickly and turned operating cash flow positive while remaining loss-making. VeriSilicon and Fudan represent enabling layers in IP, design services, and FPGA; their business models and AI purity differ from direct accelerator designers.[[4]](#user-content-ref-4)–[[8]](#user-content-ref-8)

The overseas benchmarks show three mature models. NVIDIA combines GPUs, interconnect, systems, and CUDA into a platform. Broadcom and Marvell use custom ASICs, high-speed connectivity, and joint design to earn high margins. Arm and Synopsys enter the foundation of chip design through architecture, IP, and EDA.[[13]](#user-content-ref-13)–[[18]](#user-content-ref-18) Chinese companies can benefit not only from replacing overseas products, but also from combining domestic models, industry deployment, and local support into systems that fit domestic customer requirements.

The central judgment is that the next phase should be evaluated through five types of evidence: volume products, software and model adaptation, repeat customer deployment, cash resources, and supply access. Companies that turn chip specifications into stable workloads are better positioned to convert industry demand into durable revenue.

## 1. Scope and method

The report covers cloud training and inference accelerators, edge AI SoCs, automotive AI SoCs, NPU IP, design services, and FPGA. EDA, IP, wafer manufacturing, HBM, advanced packaging, and software are treated as critical dependencies. Pure algorithm companies, server integrators, ordinary CPU or MCU suppliers without a clear AI accelerator product, and equipment or materials companies are excluded from the core pool.

The company pool contains 12 Chinese companies: Huawei Ascend, Cambricon, Hygon, Biren, Jingjia Micro, Intellifusion, Rockchip, Allwinner, VeriSilicon, Fudan Microelectronics, Horizon Robotics, and Black Sesame. Overseas benchmarks are NVIDIA, AMD, Broadcom, Marvell, Arm, and Synopsys. Huawei Ascend is a Huawei business unit without separately audited segment financials, so it participates only in product, software, and system analysis.

Financial ratios are calculated from annual reports. Gross margin equals revenue less cost of revenue, divided by revenue. R&D intensity uses R&D investment or expense divided by revenue. Operating-cash-flow margin uses net cash from operating activities divided by revenue. Because several companies listed recently, changes in the fair value of preferred shares or redemption liabilities can heavily distort IFRS net income. Net margin is therefore not used as the primary cross-company ranking metric.

## 2. Why competition has shifted to system capability

Effective accelerator performance depends on compute, memory capacity and bandwidth, die-to-die and scale-up interconnect, compilers, and model adaptation. Training emphasizes multi-card scaling, communication overhead, and fault recovery. Inference emphasizes latency, throughput, batching, memory use, and cost per request. A chip with high theoretical peak performance still struggles to enter production if compiler coverage is incomplete, model migration is difficult, or cluster stability is insufficient.[[1]](#user-content-ref-1)[[2]](#user-content-ref-2)[[12]](#user-content-ref-12)–[[18]](#user-content-ref-18)

Software determines whether hardware performance can be realized. Huawei Ascend provides CANN, MindSpore, MindStudio, MindSpeed, and MindIE. Hygon provides DTK. Biren provides BIRENSUPA. NVIDIA's CUDA and AMD's ROCm offer broader developer ecosystems.[[2]](#user-content-ref-2)[[11]](#user-content-ref-11)[[12]](#user-content-ref-12)[[13]](#user-content-ref-13)[[14]](#user-content-ref-14) A software stack must cover models, operators, frameworks, and performance tuning. This is a long-term investment that cannot be completed through one chip launch.

Supply determines whether products can be delivered consistently. Cloud accelerators depend on leading logic processes, HBM, and advanced packaging. High-speed interconnect, server thermal design, and cluster networking also affect deployment. Export controls and supply changes raise replacement costs and make customers value continuous availability. The domestic opportunity therefore combines performance improvement with more stable local supply and joint optimization.

## 3. Industry chain and dependencies

![China AI chip value chain](assets/value-chain.en.svg)

*Figure 1. China's AI-chip value chain, software stack, and critical dependencies. Source: author's synthesis of company annual reports and official product pages.[[1]](#user-content-ref-1)–[[18]](#user-content-ref-18)*

The chain begins with EDA, IP, and architecture, then proceeds through physical design, tape-out, wafer manufacturing, HBM, packaging, and accelerator-card design. After the chip is complete, drivers, compilers, operator libraries, framework adaptation, model migration, and cluster management determine deployment. Customer validation includes performance testing, model adaptation, stable operation, fault recovery, and scale expansion before volume procurement.

Value does not remain entirely in the chip. NVIDIA combines GPUs, networking, systems, and software. Broadcom and Marvell capture value through custom silicon and high-speed connectivity. Arm and Synopsys participate in every design flow through architecture, IP, and EDA. A Chinese company that delivers only cards or project-based clusters may see revenue constrained by integration costs; a company that combines chips, software, and recurring service has more room to improve profit quality.

## 4. Chinese company positions

### 4.1 Cloud training and inference

Huawei Ascend combines processors, Atlas hardware, CANN, MindSpore, and cluster tools, making it one of the most complete domestic platforms. Its strength is joint optimization across chip, software, and system for domestic customers. The limitation for external research is the absence of separately audited financials for each product and business.[[12]](#user-content-ref-12)

Cambricon covers cloud, edge, IP licensing, and software. FY2025 revenue grew rapidly and the company became profitable, while operating cash flow remained negative, making revenue recognition, collections, and inventory important follow-up items.[[1]](#user-content-ref-1) Hygon combines CPUs and DCUs for servers and computing. Revenue, profit, and operating cash flow improved together, supported by a broader customer and software base; its AI purity is lower than Cambricon or Biren because CPUs remain part of the business.[[2]](#user-content-ref-2)

Biren uses BR10X-series GPGPUs and the BIRENSUPA stack for thousand-card clusters. Revenue grew 207.2% in FY2025, but R&D expense equaled 142.7% of revenue and operating cash flow was negative RMB 2.14 billion.[[11]](#user-content-ref-11) Jingjia is expanding from graphics control and GPUs into computing. JM11 strengthens rendering and virtualization, while the company also develops edge AI SoCs; GPU and traditional graphics-control revenue still need to be separated.[[3]](#user-content-ref-3)

### 4.2 Edge and device AI

Intellifusion, Rockchip, and Allwinner enter edge applications through SoCs or industry solutions. Rockchip integrates its own NPU, ISP, and video IP into intelligent application processors and generates stable revenue and cash flow. Allwinner combines CPU, GPU, NPU, DSP, and RISC-V coprocessors for automotive, industrial, consumer, and robotics applications. Intellifusion is closer to a chip-plus-algorithm-plus-industry-solution model, with stronger project characteristics.[[4]](#user-content-ref-4)[[7]](#user-content-ref-7)[[8]](#user-content-ref-8)

This group benefits from shipment scale, cash collection, and customer diversification. Competition centers on energy efficiency, AI-ISP, model adaptation, and ecosystem tools. Gross margins are generally below those of cloud accelerators, so investors need to distinguish chip sales, solution integration, and project delivery.

### 4.3 Automotive AI SoCs

Horizon combines BPU architecture, the Journey family, tools, and HSD software for passenger-vehicle driver assistance. FY2025 revenue was RMB 3.76 billion, automotive accounted for most of the business, and gross margin reached 64.5%, while R&D expense equaled 137.1% of revenue.[[9]](#user-content-ref-9) Black Sesame uses Huashan and Wudang products for vehicle computing and cross-domain SoCs. Revenue grew 73.4%, but the company remains in a scale-building and high-R&D phase.[[10]](#user-content-ref-10)

Automotive value depends on qualification, functional safety, algorithm adaptation, software updates, and the life cycle of the vehicle platform. Design wins take time to become production revenue. Once a platform is selected, later models and software upgrades can create recurring revenue. Customer concentration, vehicle sales, and platform transitions are the key research variables.

### 4.4 IP, FPGA, and design enablement

VeriSilicon provides GPU, NPU, video, and other processor IP plus one-stop custom-chip services. FY2025 revenue grew 35.8%, R&D intensity was 42.8%, and the company remained loss-making.[[5]](#user-content-ref-5) Fudan Microelectronics' FPGA products offer reconfigurable compute for communications, AI, and industrial applications, with a 56.2% gross margin. The company also operates security, memory, and smart-meter businesses, so AI purity must be separated.[[6]](#user-content-ref-6)

## 5. Overseas benchmarks

![AI-chip segment requirements and evidence](assets/segment-scorecard.en.svg)

*Figure 2. System requirements, supply dependencies, and commercial evidence across AI-chip segments. Ratings are the author's qualitative assessment from primary evidence and do not represent market share or investment ratings.[[1]](#user-content-ref-1)–[[18]](#user-content-ref-18)*

NVIDIA's latest fiscal year generated USD 215.9 billion of revenue, a 71.1% gross margin, and a 47.6% operating-cash-flow margin. Its advantage comes from reinforcing GPUs, networking, systems, software, and developer communities. AMD combines Instinct accelerators with ROCm as a second general-purpose GPU ecosystem, growing revenue 34.3% at a 49.5% gross margin.[[13]](#user-content-ref-13)[[14]](#user-content-ref-14)

Broadcom and Marvell represent custom AI infrastructure. Broadcom reported a 67.8% FY2025 gross margin and a 43.1% operating-cash-flow margin. Marvell grew revenue 42.1% with a 51.0% gross margin. Both participate in cloud-company custom-chip programs through ASICs, connectivity, and joint design. Customer concentration is high, but capital efficiency is strong.[[15]](#user-content-ref-15)[[16]](#user-content-ref-16)

Arm and Synopsys represent foundational IP and tools. Arm reported a 97.5% gross margin and 56.4% R&D intensity. Synopsys reported a 77.0% gross margin and 35.2% R&D intensity. They show that architecture, IP, verification, and tools can create high-margin businesses without bearing all of the hardware manufacturing risk.[[17]](#user-content-ref-17)[[18]](#user-content-ref-18)

## 6. Company comparison

| Chinese company | Position | Latest revenue | Revenue growth | Gross margin | R&D intensity | Operating-cash-flow margin |
|---|---|---:|---:|---:|---:|---:|
| Huawei Ascend | Cloud/edge full-stack platform | Not separately disclosed | — | — | — | — |
| Cambricon | Cloud/edge AI chips and systems | RMB 6.50bn | 453.2% | 55.2% | 18.0% | -7.7% |
| Hygon | CPU + DCU | RMB 14.38bn | 56.9% | 57.8% | 31.8% | 14.6% |
| Biren | GPGPU and clusters | RMB 1.03bn | 207.2% | 53.8% | 142.7% | -206.6% |
| Jingjia Micro | GPU and edge AI SoC | RMB 0.72bn | 54.4% | 47.4% | 59.4% | -7.1% |
| Intellifusion | Edge AI and industry solutions | RMB 1.34bn | 46.0% | 27.5% | 33.3% | 19.9% |
| Rockchip | AIoT application processors | RMB 4.40bn | 40.4% | 42.0% | 15.5% | 24.3% |
| Allwinner | Heterogeneous edge SoCs | RMB 2.84bn | 24.0% | 32.9% | 21.0% | 10.0% |
| VeriSilicon | NPU/GPU IP and design services | RMB 3.15bn | 35.8% | 34.2% | 42.8% | -7.0% |
| Fudan Microelectronics | FPGA and programmable SoCs | RMB 3.98bn | 10.9% | 56.2% | 26.9% | 19.7% |
| Horizon Robotics | Automotive AI SoC and software | RMB 3.76bn | 57.7% | 64.5% | 137.1% | -66.7% |
| Black Sesame | Automotive AI SoC | RMB 0.82bn | 73.4% | 41.0% | 172.4% | -119.8% |

*Table 1. Chinese company comparison. Financials come from the latest annual reports; Huawei Ascend does not disclose separate financials. Source: [[1]](#user-content-ref-1)–[[12]](#user-content-ref-12).*

| Overseas benchmark | Model | Revenue growth | Gross margin | R&D intensity | Operating-cash-flow margin |
|---|---|---:|---:|---:|---:|
| NVIDIA | GPU + networking + systems + software | 65.5% | 71.1% | 8.6% | 47.6% |
| AMD | GPU + ROCm | 34.3% | 49.5% | 23.4% | 22.3% |
| Broadcom | Custom ASIC + networking | 23.9% | 67.8% | 17.2% | 43.1% |
| Marvell | Custom silicon + connectivity | 42.1% | 51.0% | 25.3% | 21.4% |
| Arm | CPU architecture and IP | 22.8% | 97.5% | 56.4% | 31.0% |
| Synopsys | EDA + semiconductor IP | 15.1% | 77.0% | 35.2% | 21.5% |

*Table 2. Overseas benchmark comparison. Source: [[13]](#user-content-ref-13)–[[18]](#user-content-ref-18).*

![Revenue growth and gross margin map](assets/growth-margin-map.en.svg)

*Figure 3. Revenue growth and gross margin of listed companies. The horizontal axis is logarithmic; bubble color distinguishes Chinese companies from overseas benchmarks. Source: company annual reports; author's calculations.[[1]](#user-content-ref-1)–[[18]](#user-content-ref-18)*

## 7. What the financial results show

Eight of the 11 listed Chinese companies grew revenue by more than 40%, showing that AI-chip demand has moved from expectations into revenue. Cambricon, Hygon, Biren, Horizon, and Black Sesame recorded particularly strong growth across cloud accelerators, CPU/DCU, GPGPU, and automotive SoCs.[[1]](#user-content-ref-1)[[2]](#user-content-ref-2)[[9]](#user-content-ref-9)[[10]](#user-content-ref-10)[[11]](#user-content-ref-11)

Revenue growth has not yet translated uniformly into cash flow. Hygon, Intellifusion, Rockchip, Allwinner, and Fudan generated positive operating cash flow, while Cambricon, Biren, Jingjia, VeriSilicon, Horizon, and Black Sesame remained negative. Cloud and automotive high-compute chips require substantial R&D, inventory, and customer validation, making funding capacity and cash reserves essential to product continuity.[[1]](#user-content-ref-1)–[[11]](#user-content-ref-11)

Gross margin reflects business-model differences. Cloud GPUs and automotive chips generally earn higher margins than edge SoCs. IP licensing and EDA have the highest margins but require long-term R&D and a global customer base. Overseas leaders earn high margins not only from performance, but also from software, IP, verification tools, scale, and customer switching costs.[[13]](#user-content-ref-13)–[[18]](#user-content-ref-18)

Cross-company comparison should therefore examine revenue growth, gross margin, R&D intensity, operating cash flow, and revenue purity together. High growth with persistent cash burn, high margin with concentrated customers, and stable revenue with low AI purity require different explanations and cannot be handled with one valuation multiple.

## 8. Investment framework, catalysts, and risks

The first layer is product and system: compute, memory and bandwidth, interconnect, energy efficiency, and cluster stability. The second is software: framework support, model coverage, operators, migration cost, and developer activity. The third is commercial validation: volume revenue, repeat purchases, thousand-card delivery, automotive design-to-production conversion, and customer diversification. The fourth is financial resilience: gross margin, R&D intensity, cash, operating cash flow, and financing capacity.

The main catalysts over the next 12–24 months are growth in domestic training and inference workloads; verifiable gains in memory, interconnect, and energy efficiency; broader software support for mainstream models; automotive design wins entering production; disclosure of chip, software, and system revenue; and improving operating cash flow.

Risks include access to leading process, HBM, and advanced packaging; export controls and supply-chain changes; software migration costs; customer concentration; project-based revenue volatility; R&D spending exceeding funding capacity; and premature product-route lock-in. Because several companies listed recently, lock-up shares, redemption liabilities, and share-based compensation can also affect reported profit and valuation definitions.

## 9. Verification agenda

Five questions should guide the next stage. First, what are the training and inference revenue mix, and the revenue and gross margin of chips, cards, clusters, and services? Second, how many customers use the products in production, how often do they repurchase, and what is cluster utilization? Third, what are the migration cost, performance retention, and developer adoption for mainstream models? Fourth, which process, HBM, packaging, and interconnect are used in each volume product? Fifth, do operating cash flow, inventory, and receivables match revenue growth?

Subsequent annual reports, prospectuses, regulatory filings, developer documentation, product launches, and customer disclosures should be used to verify these questions. Customer names, order values, market shares, and performance rankings without primary evidence remain outside the factual conclusions.

## Conclusion

China's AI-chip industry now spans cloud training and inference, edge SoCs, automotive computing, IP, design services, and FPGA. Several companies have moved from R&D spending into scale revenue. The next phase will be defined by system efficiency and commercial closure: chips must be optimized with memory, interconnect, and software; products must prove value in stable workloads; and companies must have enough cash to fund multiple product generations.

Companies that can demonstrate product performance, software usability, repeat deployment, and cash resilience are better positioned to convert domestic AI-infrastructure demand into durable profit. The research focus should therefore shift from single-chip specifications to verified workloads, ecosystem position, and financial outcomes.

## References

<a name="ref-1"></a><a name="user-content-ref-1"></a>[1] Cambricon, *2025 Annual Report*, 13 March 2026.  
<a name="ref-2"></a><a name="user-content-ref-2"></a>[2] Hygon Information Technology, *2025 Annual Report*, 8 April 2026.  
<a name="ref-3"></a><a name="user-content-ref-3"></a>[3] Jingjia Micro, *2025 Annual Report*, 24 April 2026.  
<a name="ref-4"></a><a name="user-content-ref-4"></a>[4] Intellifusion, *2025 Annual Report*, 29 April 2026.  
<a name="ref-5"></a><a name="user-content-ref-5"></a>[5] VeriSilicon, *2025 Annual Report*, 31 March 2026.  
<a name="ref-6"></a><a name="user-content-ref-6"></a>[6] Fudan Microelectronics, *2025 Annual Report*, 28 March 2026.  
<a name="ref-7"></a><a name="user-content-ref-7"></a>[7] Rockchip Electronics, *2025 Annual Report*, 15 April 2026.  
<a name="ref-8"></a><a name="user-content-ref-8"></a>[8] Allwinner Technology, *2025 Annual Report*, 27 March 2026.  
<a name="ref-9"></a><a name="user-content-ref-9"></a>[9] Horizon Robotics, *2025 Annual Report*, 30 April 2026.  
<a name="ref-10"></a><a name="user-content-ref-10"></a>[10] Black Sesame International Holding Limited, *2025 Annual Report*, 7 May 2026.  
<a name="ref-11"></a><a name="user-content-ref-11"></a>[11] Shanghai Biren Technology Co., Ltd., *2025 Annual Report*, 30 March 2026.  
<a name="ref-12"></a><a name="user-content-ref-12"></a>[12] Huawei, *Ascend Community*, accessed 21 December 2026.  
<a name="ref-13"></a><a name="user-content-ref-13"></a>[13] NVIDIA Corporation, *Form 10-K for the fiscal year ended 25 January 2026*, filed 25 February 2026.  
<a name="ref-14"></a><a name="user-content-ref-14"></a>[14] Advanced Micro Devices, Inc., *Form 10-K for the fiscal year ended 27 December 2025*, filed 4 February 2026.  
<a name="ref-15"></a><a name="user-content-ref-15"></a>[15] Broadcom Inc., *Form 10-K for the fiscal year ended 2 November 2025*, filed 18 December 2025.  
<a name="ref-16"></a><a name="user-content-ref-16"></a>[16] Marvell Technology, Inc., *Form 10-K for the fiscal year ended 31 January 2026*, filed 11 March 2026.  
<a name="ref-17"></a><a name="user-content-ref-17"></a>[17] Arm Holdings plc, *Form 20-F for the fiscal year ended 31 March 2026*, filed 26 May 2026.  
<a name="ref-18"></a><a name="user-content-ref-18"></a>[18] Synopsys, Inc., *Form 10-K for the fiscal year ended 31 October 2025*, filed 22 December 2025.

Full URLs, publication dates, used sections, and definitions are recorded in the [source log](source_log.csv).

