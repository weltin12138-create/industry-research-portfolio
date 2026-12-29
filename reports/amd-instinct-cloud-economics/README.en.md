# AMD Instinct in the cloud: Commercial evidence and procurement capacity at one site

Author: Weltin Shao

Data as of December 2026

Keywords: AMD · Instinct · cloud computing · data center GPU · procurement capacity · utilization

[中文](README.md) · [Download PDF](output/amd-instinct-cloud-economics-report-en.pdf) · [Excel research model](output/amd-instinct-cloud-economics-model.xlsx)

**Key findings**

- AMD disclosed more than USD 5bn in FY2024 Instinct accelerator sales. Q3 2026 revenue of USD 8.546bn was for the entire Data Center segment, including EPYC. These numbers do not form an Instinct growth series.

- Microsoft lists an eight-GPU MI300X instance. Oracle reported MI355X general availability and a separate plan for the next generation. Listing, planned capacity, delivery and active use are different evidence.

- A site needing 3.5m useful GPU-hours annually at 60% utilization needs 84 eight-GPU nodes. With 1 MW of facility power and 12 kW of IT load per node, only 69 fit, covering about 83% of the workload.

Separate product revenue, segment accounts and operator disclosures. Size a single-site opportunity independently from workload and facility power, then vary utilization.

## 01 A product revenue disclosure, not a full product P&L

A cloud inference buyer and its prospective supplier need two answers: does the workload run on this accelerator, and how much equipment can the site actually deploy? Financial reports establish that sales exist. A site model then bounds a specific procurement opportunity.

### Table 1 · Which figures belong to Instinct

Unit: USD millions

| Disclosure | Amount | Interpretation |
| --- | --- | --- |
| FY2024 Instinct sales | >5,000 | Lower bound for product sales |
| FY2024 Data Center sales | 12,579 | Entire segment, same period |
| FY2025 Data Center sales | 16,635 | Not standalone Instinct sales |
| Q3 2026 Data Center sales | 8,546 | One quarter, multiple products |

Source: [1] CEO statement and segment schedule; [2] p. 28; [3] operating results.

On a common annual denominator, USD 5bn divided by USD 12.579bn implies a FY2024 share above 39.7%. It is a historical floor, not an exact mix. The segment also includes EPYC server CPUs and networking products. Applying a fixed 39.7% to subsequent segment sales assumes an unchanged mix without supporting evidence. [1][2][3]

## 02 What the segment accounts establish

### Table 2 · Comparable Data Center segment periods

Unit: USD millions, except margins

| Period | Sales | Operating income | Operating margin |
| --- | --- | --- | --- |
| FY2024 | 12,579 | 3,482 | 27.7% |
| FY2025 | 16,635 | 3,603 | 21.7% |
| 9M 2025 | 11,255 | 1,851 | 16.4% |
| 9M 2026 | 21,039 | 6,584 | 31.3% |
| Q3 2025 | 4,341 | 1,074 | 24.7% |
| Q3 2026 | 8,546 | 2,882 | 33.7% |

Source: [1][2][3] Segment reporting. Q3 is already included in nine months.

### Figure 1 · Segment operating income per USD 100 of sales

Unit: USD per USD 100 of sales

![Figure 1 · Segment operating income per USD 100 of sales](assets/chart-1-en.svg)

Source: [1][2][3] Segment operating income divided by segment sales.

In FY2025, segment sales rose USD 4.056bn but operating income rose just USD 121m. AMD cited roughly USD 440m of net MI308 inventory and related charges among the offsets. In 9M 2026, segment operating margin reached 31.3%, while management cited both EPYC and Instinct demand. Neither period reveals profit per GPU. [2][3]

## 03 Availability, plans and observed use

### Table 3 · A ladder of deployment evidence

Unit: products and disclosure dates

| Evidence | Established | Not established |
| --- | --- | --- |
| Azure product specification [4] | Eight-GPU MI300X instance | Fleet size or billed hours |
| Oracle release [6] | MI355X general availability | Utilization or GPU margin |
| Oracle deployment plan [6] | Initial 50,000 MI450 GPUs planned | Full delivery or acceptance |
| AMD Q3 2026 release [5] | Workloads on initial Helios racks | Full fleet size or order value |

Source: [4] Instance specifications; [5] earnings release; [6] operator announcement.

Oracle’s October 2025 announcement targeted an initial 50,000 MI450-series GPUs starting in calendar Q3 2026. AMD subsequently named Oracle among customers running workloads on the first Helios racks. That is evidence of early use, not acceptance of the full 50,000. A cloud rental tariff multiplied by announced units would not measure AMD hardware revenue. [5][6]

A prospective buyer should run the same model and precision, context length and latency target on competing options. Count completed requests meeting the target per hour, migration engineering time, retries and queue delays. Peak compute or device memory is not a substitute for this test.

## 04 One site: bound procurement by work and power

Assume 3.5m useful GPU-hours per year, benchmarked on one accelerator type. Use Microsoft’s eight-GPU shape as the unit. At 8,760 available hours per year, effective utilization is useful workload-hours divided by available GPU-hours, inclusive of scheduling gaps and failed work; it is not an instantaneous device-busy percentage. [4]

### Table 4 · Workload and power boundaries at equal demand

Unit: eight-GPU nodes, GPUs and percent

| Useful utilization | Nodes needed | GPUs needed | Deployable nodes¹ | Demand served |
| --- | --- | --- | --- | --- |
| 40% | 125 | 1,000 | 69 | 55.3% |
| 60% | 84 | 672 | 69 | 82.9% |
| 80% | 63 | 504 | 63 | 100.0% |

Source: Author scenarios. ¹ Smaller of workload need and power limit; no peak-load reserve.

### Figure 2 · Workload requirement versus fixed power limit

Unit: eight-GPU nodes

![Figure 2 · Workload requirement versus fixed power limit](assets/chart-2-en.svg)

Source: Author scenarios. Round demand up and physical capacity down.

The independent power limit is floor(1,000 kW facility power ÷ 1.2 PUE ÷ 12 kW per node) = 69. PUE is total facility power divided by IT power; the assumed node draw includes allocated networking and is not an MI300X or MI450 specification. Annual averages exclude peak concurrency; bursty workloads need a second test against latency and peak demand.

## 05 From site capacity to supplier opportunity

Interest, workload qualification, physical capacity, competitive award and acceptance are distinct gates. In the central case the workload needs 84 nodes but only 69 fit. Assuming 50% of serviceable whole nodes are awarded to AMD and ultimately accepted, rounding down yields 34 nodes, or 272 GPUs, not all 672 implied by workload. This is a hypothetical accepted-quantity share, not budget share, order-winning probability or AMD market share.

### Table 5 · Central case: successive procurement gates

Unit: GPUs; revenue indexed to a net price

| Stage | Result | Computation or boundary |
| --- | --- | --- |
| Workload need | 672 | 84 nodes × 8 GPUs |
| Serviceable capacity | 552 | 69 nodes × 8 GPUs |
| Hypothetical accepted GPUs | 272 | 34 nodes × 8 GPUs/node |
| Sales per USD 1,000 net GPU price | USD 272,000 | Not a quote or booked sales |

Source: Author scenarios. Actual net price, acceptance and configuration have not been obtained.

### Figure 3 · Central procurement opportunity

Unit: GPUs

![Figure 3 · Central procurement opportunity](assets/chart-3-en.svg)

Source: Author scenario; not extrapolated to other sites or the global market.

Confirm allocated power, software qualification and acceptance timing. A global dollar market requires a deduplicated site roster, buying dates and comparable net prices; one worked site cannot establish it.

## 06 When efficiency must improve or facility power must expand

At 1 MW, 69 eight-GPU nodes, 60% useful utilization and 8,760 hours per year, deliverable work is 2,901,312 useful GPU-hours, leaving 598,688 unmet. At 69 nodes, required useful utilization is at least 72.3811%; holding utilization at 60% requires 84 nodes and at least 1.2096 MW of facility power, at the same assumed node draw and PUE.

### Table 6 · Current constraint and two paths to target

Unit: eight-GPU nodes, GPU-hours, MW and percent

| Path | Nodes | Useful utilization | Facility MW | Shortfall |
| --- | --- | --- | --- | --- |
| Current example | 69 | 60.0000% | 1.0000 | 598,688 |
| No power expansion | 69 | 72.3811%* | 1.0000 | 0 |
| Unchanged utilization | 84 | 60.0000% | 1.2096 | 0 |

Source: Author scenarios. * Displayed minimum utilization rounded upward to four decimals; calculation uses the exact threshold.

Keep workload, model precision, context, accuracy and latency SLA fixed during trials. Convert compliant completed requests using a prior same-GPU benchmark, divide equivalent useful hours by available GPU-hours, and include idle time, failed work and retries once. Measure the facility allocation, IT load and observed PUE. Favor scheduling improvements if trials sustain the threshold; otherwise re-estimate feasible power, economics or reduced demand. Validate peak concurrency and redundancy separately.

The workbook distinguishes no demand, positive demand with zero utilization, zero facility power, missing inputs and invalid inputs. PUE below one, negative power, utilization or quantity share above 100% produce no misleading procurement value. Zero power fits no nodes; zero utilization cannot serve a positive load. The eight-GPU unit is an earlier Azure configuration, not an MI450 purchasing specification.

## Scope and definitions

AMD financials are worldwide in US dollars; the worked example is one hypothetical US cloud site, not an allocation of group sales to the US. The nine-month period ends September 26, 2026; evidence is current through December 2026. Workload, power, utilization and award shares are scenarios. GPU-hours across different accelerators are not interchangeable without workload-specific benchmarks.

## Sources

[1] [AMD: Fourth-quarter and full-year 2024 financial results](https://ir.amd.com/news-events/press-releases/detail/1236/amd-reports-fourth-quarter-and-full-year-2024-financial-results) · 2025-02-04 · CEO full-year statement; Segment and Category Information, FY2024, USD millions

[2] [AMD Q3 2026 Form 10-Q](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000191/0000002488-26-000191.pdf) · 2026-11-04 · pp. 11–12 (Note 4, segment scope and amounts), 28–29 (MD&A), three/nine months to Sep 26, 2026

[3] [AMD FY2025 Form 10-K](https://ir.amd.com/financial-information/sec-filings/content/0000002488-26-000018/amd-20251227.htm) · 2026-02-04 · Item 7, Results of Operations, Data Center; Item 8, segment reporting, FY ended Dec 27, 2025

[4] [Microsoft Learn: ND MI300X v5-series](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nd-mi300x-v5-series) · 2026-07-28 (updated) · Features and sizes: accelerators; eight AMD Instinct MI300X GPUs with 192 GB each

[5] [AMD: Third-quarter 2026 financial results](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results) · 2026-11-03 · Recent PR highlights, Data Center revenue and first Helios solutions

[6] [Oracle and AMD expand partnership on AI infrastructure](https://www.oracle.com/sg/news/announcement/ai-world-oracle-and-amd-expand-partnership-to-help-customers-achieve-next-generation-ai-scale-2025-10-14/) · 2025-10-14 · Opening deployment plan and general availability of OCI Compute with MI355X

## Image credit

[Frontier Supercomputer (1)](https://commons.wikimedia.org/wiki/File:Frontier_Supercomputer_(1).jpg) · OLCF at ORNL · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) · Scaled to fit; JPEG recompressed and metadata stripped. The used photo retains its original license; no endorsement implied.
