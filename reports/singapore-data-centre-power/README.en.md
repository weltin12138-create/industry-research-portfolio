# Powering Singapore’s data centres: efficiency and electricity costs

Author: Weltin Shao

Data as of December 2026

Keywords: data centres · power usage effectiveness · IT electrical load · cooling systems · wholesale power prices · contracted grid capacity

[中文](README.md) · [Download PDF](output/singapore-data-centre-power-report-en.pdf) · [Main model](output/sg-datacentre-power-model.xlsx) · [Energy-efficiency payback and savings allocation (Singapore sheet)](../../output/energy-infrastructure-scenario-supplement.xlsx)

## 01 From capacity awards to electricity demand

In August 2026 four operators received provisional allocations totalling 200 MW in Singapore’s second data-centre call for applications.[3] Keppel’s SGP 11 project on Jurong Island accounts for 50 MW of that pool. The company expects to invest more than S$1 billion in the overall development.[11] A separate project illustrates a later stage: Nxera announced the opening of DC Tuas in February, and Singtel’s sustainability report describes it as a 58 MW facility.[7][10] The Keppel commitment concerns a development-stage project, while the 58 MW at Tuas describes capacity at an open site. Connecting either figure to power consumption requires three further pieces of information: when the connection is ready, which phases have been energised and when tenants begin operating their equipment.

The Energy Market Authority (EMA) recorded national peak electricity demand of 8.6 GW as at August 2026. Its projection for 2031 ranges from 9.9 to 13.0 GW, reflecting the timing of new demand from semiconductor manufacturing and electric transport as well as data centres.[4] The projection explains why Singapore is planning for more grid capacity. For a site selection decision, the relevant milestone is the amount of power available at the proposed connection point on the date a tenant needs it. A useful comparison puts the connection programme alongside the first tenants’ installation dates.

### Capacity awards and facility openings

Units: MW

| Project | Capacity | Stage |
| --- | --- | --- |
| Second allocation round | 200 | Provisional awards to four operators |
| Keppel DC SGP 11 | 50 | Included in the round total above |
| DC Tuas | 58 | Opened in February 2026 |

Source: [3][7][10][11] EDB / IMDA, Singtel and Keppel.

## 02 A full-load target and a year of operations

PUE divides total facility electricity by IT equipment electricity measured over the same period. An annual PUE of 1.30 means that for every 1 kWh used by IT equipment, cooling, distribution and other supporting systems consume another 0.30 kWh. Those systems therefore account for about 23% of total site electricity, not 30%. PUE helps a facilities team identify overhead; the amount of useful computing work delivered is a separate operational measure.

The Infocomm Media Development Authority’s (IMDA) 2024 roadmap set a ten-year ambition for Singapore’s data centres to reach a PUE of 1.30 or lower at full IT load. New projects under the second allocation round face a tighter requirement: full-load PUE of 1.25 or better, the specified Green Mark Platinum certification, and at least 50% of the new capacity powered through eligible green-energy pathways.[1][2] Efficiency reduces the electricity required to support each unit of IT consumption. The origin of that electricity depends on supply arrangements. A project schedule should identify both the work that delivers the energy saving and the date the green-energy supply can begin.

Nxera also describes its PUE of 1.25 at DC Tuas as a full-load design figure.[8] During tenant ramp-up, chillers, pumps and uninterruptible power supplies still need to run. A comparison of competing designs should therefore use part-load performance curves and the expected pattern of IT demand to estimate annual PUE. Existing sites may also have lower-cost options. IMDA cites potential cooling-energy savings of 2% to 5% for each 1°C increase in operating temperature. In one Singapore trial, a data hall raised its temperature by 2°C over four months while staff checked the stability of IT and facility equipment.[1] The impact on the whole site depends on cooling’s share of its bill. A practical trial should track chiller electricity, rack temperatures and service interruptions together.

### Three interpretations of full-load PUE

Units: Facility energy ÷ IT energy

| Scope | Full-load PUE | Interpretation |
| --- | --- | --- |
| National roadmap | ≤ 1.30 | Ten-year industry objective |
| New capacity in round two | ≤ 1.25 | Eligibility ceiling |
| DC Tuas | 1.25 | Operator’s design specification |

Source: [1][2][8] IMDA, EDB and Nxera.

## 03 The value of lower facility overhead

Take an illustrative IT installation rated at 10 MW. Across 8,760 hours, a 70% electrical load factor gives average IT demand of 7 MW and annual IT use of 61.32 GWh. The load factor is the ratio of metered average IT power to rated IT power, not processor utilisation. With the same IT consumption, reducing annual PUE from 1.45 to 1.25 cuts total site use from 88.914 to 76.650 GWh. The 12.264 GWh saving comes from supporting infrastructure and represents 13.8% of the original site total.

At an assumed energy price of S$0.20/kWh, the saving is S$2.4528 million a year. An initial move from 1.45 to 1.30 would save 9.198 GWh, or S$1.8396 million. A further move from 1.30 to 1.25 saves another 3.066 GWh, worth S$613,200 a year. Those two gains can be compared with separate contractor quotes and maintenance windows. The last 0.05 points of improvement merit further spending only if their incremental value justifies the work.

### Lower PUE cuts overhead at a fixed IT load

Units: GWh per year

![Lower PUE cuts overhead at a fixed IT load](assets/chart-01.en.svg)

Source: [2] PUE definition; Weltin Research scenario, Model sheet.

## 04 How electricity prices enter the bill

Singapore’s Uniform Singapore Energy Price (USEP) is a half-hourly wholesale energy price. The monthly average rose from S$118.6/MWh in January 2026 to S$411.7/MWh in September, then fell to S$255.3/MWh in November.[5][9] For spot-indexed purchases, consumption in each half-hour must be matched to the price for that interval. For energy bought at a fixed price, the relevant inputs are the agreed rate and any pass-through provisions. The wholesale series is most useful for analysing unhedged exposure; the end customer’s bill also depends on the contract and network charges.

### Monthly wholesale electricity prices, January 2025 to November 2026

Units: SGD per MWh

![Monthly wholesale electricity prices, January 2025 to November 2026](assets/chart-02.en.svg)

Source: [5][9] EMA / EMC; monthly average USEP.

From 1 July 2026 SP PowerAssets’ tariff for High Tension–Large connections comprises a contracted-capacity charge of S$14.21/kW/month and energy-related network rates of 0.74 Singapore cents/kWh at peak and 0.08 cents/kWh off-peak, before GST.[6] The example reserves 15,000 kW, within the 12,751–25,500 kW band. That band requires three or four 22 kV services at the same intake point. [6] Assume uniform hourly consumption and apply the published rates for a full illustrative year. The capacity charge is S$2.5578 million annually. The time-weighted volumetric network fee uses 16 peak hours (07:00–23:00) and 8 off-peak hours: (0.74 × 16 + 0.08 × 8) ÷ 24 = 0.52 Singapore cents/kWh. That variable charge falls from about S$462,400 to S$398,600 after the efficiency improvement, a further saving of about S$63,800. Energy procurement plus these two network charges declines from S$20.803 million to S$18.286 million a year, a total reduction of about S$2.517 million. Section 5 counts only the S$2.4528 million procurement saving for payback.

With 15 MW still reserved, the capacity charge stays the same. The rate schedule specifies an initial five-year binding period for a new connection during which contracted capacity cannot be reduced. It also sets conditions for staged increases and subsequent changes.[6] Consequently, lower peaks may have their clearest value at the contracting stage. If the connection allows it and the site can meet peak half-hourly load and redundancy requirements, reserving 1 MW less would save S$170,520 a year at the published rate. For an operating site, interval metering must establish the headroom before a contract reduction becomes a credible saving.

### Annual bill components at fixed contracted capacity

Units: SGD million per year

| Bill component | PUE 1.45 | PUE 1.30 | PUE 1.25 |
| --- | --- | --- | --- |
| Energy purchases | 17.783 | 15.943 | 15.330 |
| Volumetric network charge | 0.462 | 0.415 | 0.399 |
| Contracted capacity | 2.558 | 2.558 | 2.558 |
| Total | 20.803 | 18.916 | 18.286 |

Source: [6] SP PowerAssets tariff; Weltin Research, Model sheet.

## 05 How load and savings allocation affect payback

At an energy price of S$0.20/kWh and an annual PUE improvement of 0.20, the 10 MW site saves S$1.402 million, S$2.453 million or S$3.154 million annually at average IT load factors of 40%, 70% and 90%, respectively. At a constant 70% load, moving the assumed energy price from S$0.15 to S$0.30/kWh takes annual procurement savings from S$1.840 million to S$3.679 million. Load determines how many kilowatt-hours are saved; the supply contract puts a price on each of them.

### Annual savings by IT load and energy price

Units: SGD million per year; columns are energy prices in SGD/kWh

| Mean IT load | 0.15 | 0.20 | 0.30 |
| --- | --- | --- | --- |
| 40% | 1.051 | 1.402 | 2.102 |
| 70% | 1.840 | 2.453 | 3.679 |
| 90% | 2.365 | 3.154 | 4.730 |

Source: [2] PUE definition; Weltin Research, Sensitivity sheet.

Suppose a retrofit costs S$6 million, adds S$200,000 a year in maintenance and the investing party retains all energy procurement savings. At a constant annual average load of 70%, simple payback is about 2.66 years; at a constant 40%, it is about 4.99 years. A five-year payback requires roughly 40% average IT load at the assumed price and efficiency gain. Each case holds load constant to compare operating states.

Where tenants pay for their actual electricity use, savings may first reduce tenants’ bills. If all energy costs are passed through to tenants and tenants keep the entire reduction, the owner earns none of this energy procurement saving. If the investing party retains only half the procurement saving in the 70% fixed-load case, annual net cash benefit is S$2.4528 million × 50% − S$0.2 million = S$1.0264 million and payback rises to about 5.85 years. A five-year target instead requires a retained share of at least (S$6 million ÷ 5 + S$0.2 million) ÷ S$2.4528 million, approximately 57.1%. Before contracting, establish who pays for the retrofit, who bears maintenance costs, who retains savings and how tenants are billed.

### Simple payback at different constant IT loads

Units: Years; S$0.20/kWh, investor retains all savings

![Simple payback at different constant IT loads](assets/chart-03.en.svg)

Source: [2] PUE definition; Weltin Research, Sensitivity sheet.

## 06 Outlook and operating priorities

The Singapore market faces two constraints at different stages of a project. Before commissioning, allocated capacity must pass through connection, acceptance and energisation before it can support customers. Afterwards, tenant deployment determines IT demand; part-load efficiency and contract terms determine the bill. For a new project, the most useful updates are the power-availability date for each phase, the initial demand tenants can commit to and the start of eligible green-energy supply. An existing operator can make a better retrofit decision by matching site and IT meters to interval bills and inspecting the operating bands in which overhead remains high.

In the 10 MW case, a 0.20-point improvement in annual PUE cuts energy procurement by about S$2.45 million at 70% load, but only S$1.40 million at 40%. The difference makes a year-by-year tenant installation schedule and the contractual allocation of savings central to the investment case. Estimate procurement savings at each year’s load, multiply by the investor’s agreed retained share and subtract additional maintenance. The investment is recovered when cumulative net cash savings first reach S$6 million. As the second-round projects progress, follow executed connections, energisation, tenant equipment going live, metered annual PUE and delivery of eligible green energy. Each milestone replaces one planning assumption with an observable operating result.

## Scope

This study uses public information on Singapore. The wholesale price series ends in November 2026. IT capacity, load factors, annual PUEs, purchase prices and retrofit costs are illustrative. Network rates effective July 2026 are annualised for comparison. The model excludes GST, retail and other market charges, reactive and excess-demand charges, financing and green-energy premiums. Fixed-load paybacks assume full retention of avoided energy purchases less additional maintenance. Section 5 also illustrates 50% retention; other benefits are excluded.

## Sources

[1] IMDA. [Green Data Centre Roadmap](https://www.imda.gov.sg/-/media/imda/files/how-we-can-help/green-dc-roadmap/green-dc-roadmap.pdf). 2024-05. pp. 7–8; industry roadmap and Tropical DC case.

[2] EDB / IMDA. [Launch of second Data Centre – Call for Application](https://www.edb.gov.sg/content/dam/edb-en/about-edb/media-releases/news/launch-of-second-data-centre-call-for-application/Launch%20of%20second%20data%20centre-call%20for%20application.pdf). 2025-12-01. para. 4, Sustainability (a)(i)–(iii) and (b).

[3] EDB / IMDA. [Four data centre proposals selected as part of second Data Centre – Call for Application](https://www.edb.gov.sg/en/about-edb/media-releases-publications/four-data-centre-proposals-selected-as-part-of-second-data-centre.html). 2026-08-21. opening paragraph, provisional allocation.

[4] EMA. [Five-Year Energy Infrastructure Plan to Meet Unprecedented Future Demand](https://www.ema.gov.sg/news-events/news/media-releases/2026/five-year-infrastructure-plan-to-meet-unpredecented-future-demand). 2026-10-26. para. 2 (August 2026 actual peak and 2031 projection).

[5] EMA / EMC. [Average Monthly Uniform Singapore Energy Price (USEP), 2005–2026](https://www.ema.gov.sg/content/dam/corporate/resources/statistics/files/pdf/Average%20Monthly%20USEP%20%28as%20of%20Nov%2026%29.pdf.coredownload.pdf). 2026-12-02. p. 1, 2025 and 2026 rows; through November 2026.

[6] SP PowerAssets. [Transmission Service Rate Schedule](https://www.spgroup.com.sg/dam/jcr:ed6d35eb-7bb5-450c-8386-b61f0cc13142/Transmission%20Service%20Rate%20Schedule%20(effective%20from%201%20Jul%202026).pdf). 2026-07-01. section J, table 9 (PDF p. 7); footnote 3 (p. 8); §§3.1–3.3 (pp. 10–13); effective 1 July 2026.

[7] Singtel. [Nxera opens Singapore’s highest power-density, most energy efficient and multi-tenanted data centre, accelerating AI innovations](https://www.singtel.com/about-us/media-centre/news-releases/nxera-opens-data-centre). 2026-02-09. announcement, DC Tuas opening and capacity.

[8] Nxera. [Singapore – DC Tuas](https://www.nxera-dc.com/our-reach/singapore-dc-tuas). accessed 2026-12-28. opening description; PUE at full load.

[9] EMA. [What is Uniform Singapore Energy Price (USEP) and how is it determined? Does EMA regulate the USEP?](https://www.ema.gov.sg/resources/faqs/electricity/electricity-prices/what-is-uniform-singapore-energy-price-usep-and-how-is-it-determined-does-ema-regulate-the-usep). 2023-07-31. definition of half-hourly wholesale price.

[10] Singtel. [Singtel Sustainability Report 2026](https://cdn2.singteldigital.com/content/dam/singtel/investorRelations/annualReports/2026/SR26.pdf#page=59). FY2026. p. 59, Digital InfraCo, DC Tuas case.

[11] Keppel / SGX. [Keppel awarded 50 MW new data centre capacity under Singapore’s second Data Centre Call for Application](https://links.sgx.com/1.0.0/corporate-announcements/P2ZU4VTTMMXF1H54/). 2026-08-21. SGX announcement, attached media statement, p. 1, first two paragraphs.

## Photo credit

PLP2016 · [PLPPowerPlant.jpg](https://commons.wikimedia.org/wiki/File:PLPPowerPlant.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。 A power station on Jurong Island, Singapore. Proportionally resized and compressed without cropping.
