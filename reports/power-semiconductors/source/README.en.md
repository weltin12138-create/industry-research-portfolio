# The Economics of Power Semiconductors: How SiC and GaN Win Customer Designs

Author: Weltin Shao
Keywords: Power semiconductors; Silicon carbide; Gallium nitride; Traction inverters; Power efficiency; Capacity utilisation
Data as of December 2026

## 01 Procurement criteria across four applications

A vehicle and a laptop charger can both use wide-bandgap power semiconductors, but their buyers pay for different outcomes. Lexus uses silicon carbide (SiC) in a traction inverter to deliver more of the battery’s energy to the motor. Anker packages three charging ports in a portable gallium nitride (GaN) adapter. Travellers value the adapter’s dimensions and port layout. Server operators also compare annual electricity costs. [1][6][7]

A power device acts as a switch. Energy is lost both while current flows and during switching. SiC and GaN offer ways to limit those losses, but the circuit, cooling conditions and operating load determine the benefit at system level. Voltage rating describes what a component can withstand. System efficiency measures the energy needed for the same output. Neither tells a buyer what a redesign will cost or how long production approval will take.

### Four applications, four procurement questions
Unit: by application

| Application | Documented example | Buying criterion |
| --- | --- | --- |
| Traction | Lexus RZ, SiC inverter | Drive-cycle loss and cooling margin |
| On-board AC charging | TI 6.6 kW GaN prototype | Typical-load efficiency and space |
| Portable adapter | Anker 735, 65 W GaN product | Concurrent output and size |
| Server power | TI 3.6 kW GaN front end | Load profile and total input energy |

Source: [1][5][6][7]; procurement criteria are the author’s interpretation.

Two decisions follow. A customer needs a reproducible system benefit large enough to justify the premium. A supplier then needs enough conforming units sold on time and at a price that covers production costs. The first explains how a device enters a design. The second explains how the design becomes recurring revenue.

## 02 Silicon carbide in traction platforms

DENSO identified the Lexus RZ as the first application of its SiC traction inverter in 2023. In a specific cruising test, it reported inverter losses of less than half those of the silicon version. The denominator was the original inverter loss, not the energy used to drive the car. In a later RZ update Lexus changed the battery, inverter, motor and mechanical drive together. Range changes therefore belong to the revised vehicle as a whole. [1][2]

Voltage architecture and semiconductor material contribute in different ways. Delivering 150 kW of ideal DC power takes 375 A at 400 V and 187.5 A at 800 V. Loss in a 10 mΩ conductor falls from 1.406 to 0.352 kW because the current halves. The new European XPENG G6 and G9 use 800 V SiC platforms and 5C batteries across their trims, establishing a shared voltage and technology approach. Reuse of a particular component or validation requires customer confirmation of the part number, transferable qualification scope and production schedule. Charging speed also depends on the battery and charger. [3]

### Higher voltage lowers conductor losses at the same power
Unit: conductor loss in kW at 150 kW DC transfer

| DC voltage | Power | Current | Resistive loss |
| --- | --- | --- | --- |
| 400 | 150 | 375 | 1.406 kW |
| 800 | 150 | 187.5 | 0.352 kW |

Source: Author’s scenario: both conductors have 10 mΩ resistance; I=P/V and loss=I²R. Not a vehicle measurement.

The platform voltage is not the device rating. An October 2026 agreement names Wolfspeed’s 1,200 V technology for BorgWarner’s next-generation 800 V inverter platform. That links a customer, a platform and a technology. Translating it into purchases requires a vehicle production schedule, the supplier’s allocated share and the number of devices per vehicle. [4]

## 03 On-board charging: one unit, several efficiencies

An on-board charger converts AC power to the DC supply required by the battery. TI’s 6.6 kW bidirectional GaN prototype combines a power-factor-correction front end with an isolated conversion stage. The reported open-frame density was 3.8 kW/L. It describes the power hardware, while a vehicle package must also accommodate the enclosure, connectors, cooling loop and mounting envelope. [5]

The test table is more informative than a peak figure. Conditions were nominally 240 V AC input, 350 V DC output and 20°C coolant. A separate 12 V supply powers the controls, isolation and gate drives. At roughly 0.35 kW output, including it cuts reported efficiency from 90.37% to 87.11%; around 4.06 kW the gap is only 0.28 percentage points. A system that spends much of its life lightly loaded will realise less than a peak specification suggests. [5]

### The auxiliary supply matters most at light load
Unit: W; efficiency in %; difference in percentage points

| Output power | Excluding auxiliary | Including auxiliary | Difference |
| --- | --- | --- | --- |
| 354.12 | 90.37 | 87.11 | 3.26 |
| 2116.85 | 95.67 | 95.05 | 0.62 |
| 4058.4 | 96.53 | 96.25 | 0.28 |
| 6529.8 | 95.85 | 95.69 | 0.16 |

Source: [5] TIDT249, §§3.1 and 3.4; differences calculated from reported efficiencies.

A prototype and a production disclosure answer different questions. InnoScience reported that its GaN chips for a combined 6.6 kW on-board charger and 3.5 kW DC converter had entered vehicle production. This establishes adoption in that charging application. Measuring actual in-vehicle efficiency still requires the production unit under the customer’s thermal conditions. [9]

## 04 Portable adapters and server power supplies

Anker’s 735 specification puts the consumer trade-off in concrete terms. The New Zealand listing gives dimensions of 38 × 29 × 66 mm and a weight of 132 g. Either USB-C port delivers up to 65 W alone; all three ports share up to 65 W, while the middle USB-C port and the USB-A port together are capped at 24 W. A traveller can decide whether one adapter replaces two and whether the laptop can still charge when a second device is connected. [7]

A server supply must sustain a specified output. TI measured a GaN power-factor-correction (PFC) front end at 230 V, 50 Hz input and 385 V output. Efficiency was 98.927% at about 1.59 kW output and 98.524% at about 3.54 kW. The difference was only about 0.4 percentage points, yet heat dissipation, calculated as input less output, rose from 17.24 to 53.00 W. The cooling design must accommodate that absolute loss at high load. [6]

### Front-end heat loss at selected server loads
Unit: loss in W; labels show kW output

| Output (kW) | Loss (W) |
| --- | --- |
| 0.176 | 7.18 |
| 0.711 | 9.66 |
| 1.589 | 17.24 |
| 3.538 | 53 |

Source: [6] TIDT369B, Table 4-2; loss = measured input less output. Output labels rounded.

The measurement bypassed the relay and certain bypass switches and excluded the auxiliary supply. A rack operator pays for electricity delivered at the final output after subsequent conversion. A useful tender would ask competing suppliers for wall-input and fan power over the same load distribution, input voltage and inlet temperature, then compare accumulated energy.

## 05 The payback threshold for a power-supply premium

The price a buyer can pay for efficiency depends on actual use. In a scenario with 2 kW of continuous output, a reference complete supply is 96.0% efficient and a candidate is 97.5% efficient. Their input draws are 2.0833 kW and 2.0513 kW, a difference of about 32.05 W. These are assumed system efficiencies, independent of the front-end bench measurements above.

Assume electricity costs USD 0.12/kWh, the candidate costs USD 50 more, the service period is three years and the discount rate is 8%. Both units are off outside the stated hours, and bill savings are discounted at each year-end. At constant 2 kW output over 5,000 hours annually, energy savings are about 160.26 kWh per year and USD 49.56 in three-year present value, just USD 0.44 short of the premium. Small measurement errors or tariff changes can reverse the decision. The 5,045 whole-hour threshold applies to this fixed load, tariff and usage scenario.

### The purchase premium supported by energy savings
Unit: per unit; hours, kWh and USD

| Hours/year | kWh saved/year | 3-year savings PV | PV less USD 50 |
| --- | --- | --- | --- |
| 2000 | 64.1 | 19.82 | -30.18 |
| 5000 | 160.26 | 49.56 | -0.44 |
| 8000 | 256.41 | 79.3 | 29.3 |

Source: Author’s scenario: annual kWh saved = output × (1/reference efficiency − 1/candidate efficiency) × hours.

Under the same constant-load assumptions, 8,000 annual hours support about USD 79.30 of premium and 2,000 hours support about USD 19.82. For an actual rack, measure both complete units at matching input voltage, environment and output loads. For each load and tariff interval, multiply the measured input-power difference by hours and the applicable electricity price, sum the savings, and discount over three years. Measure standby draw separately and count fan savings only once when included in wall-input differences. Total uptime is only part of the duty-cycle record; compare the resulting savings present value with the actual premium.

## 06 The break-even volume for design validation

A discrete component’s qualification and an automaker’s platform release are separate steps. Renesas explains that AEC-Q101 uses stress tests for new and significantly changed automotive discrete semiconductors, and identifies qualifying parts in its datasheets. The customer still has to verify temperature, load and lifetime in its application. Once the engineering case works, the production case must hold as well. [8]

Consider a power-supply manufacturer spending RMB 1.20 million up front on redesign, tooling, tests and customer validation. An accepted unit earns an incremental RMB 110; net additional variable costs, including components, processing and warranty, are RMB 70. Each saleable unit contributes an incremental RMB 40, so 30,000 deliveries recover the initial spend. At full capacity of 45,000 starts over the project, with a 90% yield and every good unit sold, at least 33,334 starts are needed: about 74.1% utilisation. If yield rises to 95%, required utilisation falls to about 70.2%.

### Redesign cost recovery depends on actual deliveries
Unit: units, %; balance in RMB 10,000

| Actual starts | Yield | Units shipped | After upfront cost |
| --- | --- | --- | --- |
| 30000 | 90% | 27000 | -12 |
| 30000 | 95% | 28500 | -6 |
| 40000 | 90% | 36000 | 24 |

Source: Author’s scenario; balance = starts × yield × incremental contribution per unit − RMB 1.20m; undiscounted.

Assuming every conforming unit sells, 30,000 starts at 90% yield produce 27,000 deliveries, leaving RMB 120,000 unrecovered. At 95% yield on the same starts, RMB 60,000 remains. At 40,000 starts and 90% yield there is RMB 240,000 left after recovery. The assumed RMB 70 is per saleable unit and includes scrap for each scenario. In an actual quote, changing yield can move that cost as well, so yield and price should be updated together.

## 07 When design activity reaches the accounts

InnoScience reported 747 new customer design-ins in the first half of 2026. Over the same period it added 17 direct customers and two authorised distributors. Projects, customers and revenue are different measures: one customer can have several designs, and recurring shipments depend on that customer’s production schedule. The issuer also distinguished data-centre products already being delivered in volume from others that had only completed sample testing. [9]

Group revenue rose from RMB 553.4m to RMB 833.6m year on year and gross profit from RMB 37.8m to RMB 97.1m. Operating cash inflow was RMB 168.6m, against RMB 398.2m spent on property, plant, equipment and intangibles, leaving a gap of RMB 229.6m. Positive operating cash and an investment funding gap can coexist. Buyers need delivery evidence from qualified lots; investors also need to know how much subsequent equipment spending can be supported by operations. [9]

### InnoScience: investment still exceeds operating cash inflow
Unit: RMB million; six months

| Group metric | H1 2025 | H1 2026 |
| --- | --- | --- |
| Revenue | 553.354 | 833.616 |
| Gross profit | 37.848 | 97.082 |
| Net operating cash flow | -387.275 | 168.603 |
| Cash paid for PP&E and intangibles | 50.373 | 398.248 |
| Operating cash less that spending | -437.648 | -229.645 |

Source: [9] Interim report, pp. 43 and 47. Last line is author’s calculation, not a company-defined free cash flow measure.

Wolfspeed illustrates a different outcome. Its FY2026 annual report traced underutilisation costs to the production-ready Siler City materials facility and to reduced loading at Durham as demand softened. Inventory revaluation and intangible amortisation after reorganisation also affected gross profit. In the subsequent quarter to 27 September 2026, revenue of USD 155m was below cost of revenue of USD 189m, leaving a USD 34m gross loss. Additional capacity does not resolve a shortage of orders. [10][11]

### Wolfspeed: the gap between revenue and cost of revenue
Unit: USD million; Q1 FY2027

| Group metric | Amount | Interpretation |
| --- | --- | --- |
| Revenue | 155 | Consolidated sales, including materials and devices |
| Cost of revenue | 189 | Exceeds quarterly revenue |
| Gross profit | -34 | Gross margin about −22% |
| Net operating cash flow | -84.2 | Cash measure, distinct from gross loss |

Source: [11] Quarter ended 27 Sep 2026, statements of operations and cash flows; [10] fresh-start reporting entity.

The two companies report in different currencies, periods and business mixes. InnoScience’s six-month cash flow illustrates the funding needs that can accompany revenue growth; Wolfspeed’s quarter illustrates how a manufacturer with product sales can still have a group gross loss. Assessing a particular automotive or server contract requires its shipments, net price, good-unit yield and the utilisation of its production line.

## 08 Outlook: platform reuse, operating load and saleable output

Evidence for traction SiC comes from identified production vehicles, reported platform configurations and device-supply relationships. The two XPENG 800 V SiC models establish a common technical approach. Shared qualification cost requires customer confirmation of the same part or transferable certification, and a corresponding production schedule. Track follow-on trims, confirmed supplier allocation and deliveries; if the customer reduces trim coverage or adds a second source, revise volume using actual allocation. [1][3][4]

GaN creates value at different points. In a portable adapter, space and useful port combinations are visible product attributes. In a server supply, a premium is recoverable only to the extent that the complete unit saves money under the operator’s actual load. Automotive AC charging already has issuer-reported production uses; the next questions are repeat volume and light-load efficiency in the customer’s thermal environment. [5][6][7][9]

### Evidence that would change a buying or capacity decision
Unit: by decision

| Decision | Evidence to request | Signal to revise |
| --- | --- | --- |
| Traction | Follow-on trims, same part or transferable qualification, schedule and supplier allocation | Premium trims only or dual source: lower volume |
| Server supplies | Measured complete-unit input by load, tariff and hours | Savings PV below premium: reduce acceptable price |
| On-board charging | Volume orders and warranty returns | Repeat deliveries and target losses: extend design |
| New line | Qualified output, bookings and capex | Weak orders or slower collections: stage capacity |

Source: Author’s synthesis from application and financial evidence in [1][4][5][6][9][10][11].

For capacity decisions, stage the investment. First establish performance at the critical operating points and product qualification. Once the customer discloses a schedule and negotiates a price, test whether saleable units can recover the project cost. Before expanding the factory, compare qualified-line bookings, available capacity and cash collections. If design activity rises while underutilisation remains costly, filling an existing line can do more for unit economics than adding another one.

## Scope and assumptions

Scope: civilian traction drives, on-board AC charging, consumer adapters and server supplies. Bench results, issuer disclosures and scenarios are identified separately. The server front end excludes downstream conversion and facility cooling. Financials retain the original currency and period. Page references use the original document’s pagination.

## Sources

[1] DENSO. [DENSO’s first inverter using SiC power semiconductors](https://www.denso.com/global/en/newsroom/news/2023/20230331-g01/). 2023-03-31. Vehicle application, conditional cruising test and crystal defects.

[2] Lexus Europe. [The new Lexus RZ: more power, efficiency and driving rewards](https://newsroom.lexus.eu/the-new-lexus-rz-more-power-efficiency-and-driving-rewards/). 2025. Enhanced eAxle performance; Driving range; New high-capacity battery.

[3] XPENG. [New G6 and G9 SUVs for Europe](https://www.xpeng.com/news/019762f4239996d25db58a02820b01b0). 2025-06-12. Launch summary; 800 V SiC platform and 5C battery availability across trims.

[4] Wolfspeed. [Multiyear SiC device agreement for BorgWarner’s inverter platform](https://investor.wolfspeed.com/news/news-details/2026/Wolfspeed-Powers-the-Future-of-EVs-with-Multiyear-Silicon-Carbide-Device-Agreement/default.aspx). 2026-10-28. Announcement, platform/device voltage and 200 mm manufacturing.

[5] Texas Instruments. [PMP22650: GaN-based 6.6 kW bidirectional on-board charger](https://www.ti.com/lit/ug/tidt249/tidt249.pdf). 2021-09. TIDT249, pp. 1, 4–6 and §3.4, efficiency and regulation data.

[6] Texas Instruments. [PMP23338: 3.6 kW single-phase PFC front-end test report](https://www.ti.com/lit/ug/tidt369b/tidt369b.pdf). 2024-07. TIDT369B, pp. 1, 14–16, test conditions and Tables 4-1 and 4-2.

[7] Anker. [735 GaNPrime 65 W charger (A2668)](https://www.anker.com/nz/products/a2668). 2026-12-24（查阅 / accessed）. Specs: port combinations; Dimensions and Weight on the NZ product page.

[8] Renesas. [AEC-Q101: qualification for automotive discrete semiconductors](https://www.renesas.com/en/products/automotive-products/aec-q101). 2026-12-24（查阅 / accessed）. New products, major changes and qualification marks on datasheets.

[9] InnoScience / HKEX. [InnoScience 2026 interim report](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0918/2026091800445.pdf). 2026-09-18. pp. 8–10, 16–17, 43 and 47: design-ins, OBCs, manufacturing, P&L and cash flow.

[10] Wolfspeed / SEC. [Form 10-K for the year ended 28 June 2026](https://www.sec.gov/Archives/edgar/data/895419/000089541926000054/wolf-20260628.htm). 2026-08-20. Item 7, pp. 28, 30–32: fresh-start accounting, underutilisation and product mix.

[11] Wolfspeed / SEC. [First-quarter fiscal 2027 results](https://www.sec.gov/Archives/edgar/data/895419/000089541926000075/ex991q1-27.htm). 2026-11-04. Exhibit 99.1, highlights, statements of operations and cash flows (to 27 Sep 2026).

## Image credit

Aisin nine-in-one electric drive unit at Japan Mobility Show 2025. An application illustration, not a teardown of a vehicle discussed in the report.. [TTTNIS](https://commons.wikimedia.org/wiki/File:Aisin_Xin1_Electric_Drive_Unit.jpg) · [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/).
Scaled proportionally for print; the original image licence applies.
