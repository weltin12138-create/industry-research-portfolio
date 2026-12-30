# U.S. in-center dialysis machines: listed stations and replacement demand

**Weltin Shao**

Keywords: hemodialysis, dialysis stations, installed equipment, replacement cycle, procurement, serviceable market

![Hemodialysis machine photographed in Germany](assets/cover.jpg)

**Finding.** Among CMS-listed Medicare-registered facilities in the 50 states and DC, 6,897 offer in-center HD and report 129,303 stations. The reference implies about 12,826 machine equivalents/year within this listed footprint, not a census of all U.S. machines or orders. [\[1\]](https://data.cms.gov/provider-data/dataset/23ew-n7w9) [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv)

**Method.** Reconcile provider identifiers, geography and services, separate single- and mixed-service sites, then test the interpretation against manufacturer evidence, an award and a local expansion decision. [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2) [\[4\]](https://freseniusmedicalcare.com/content/dam/fresenius-medical-care/global/en/04_media/pdf/publications/2025/FME_Annual_Report_2025_EN.pdf#page=87) [\[5\]](https://api.usaspending.gov/api/v2/awards/CONT_AWD_36C26026F0087_3600_36C10G22D0012_3600/) [\[6\]](https://doh.wa.gov/sites/default/files/legacy/Documents/2300/2021/EvalCN21-67.pdf#page=1)

**Updated:** December 2026. Cover: Florian Rettner, Germany, 2010, public domain; illustrative equipment, not evidence of the U.S. product mix. [\[8\]](https://commons.wikimedia.org/wiki/File:Dialyseger%C3%A4t_5008.jpg)

---

## Which of the 7,471 records belong in the market?

The Centers for Medicare & Medicaid Services (CMS) lists Medicare-registered facilities. CMS modified this file on October 22, 2026 and released it on October 28; its next planned update was January 20, 2027. Each six-character certification number (CCN) occurs once. An address is not a substitute for a provider ID: separate certifications at one address must remain separate. [\[1\]](https://data.cms.gov/provider-data/dataset/23ew-n7w9) [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

| Scope | Facilities | Reported stations |
| --- | ---: | ---: |
| All listed jurisdictions | 7,471 | 132,479 |
| 50 states and DC | 7,409 | 130,763 |
| Of which: in-center HD offered | 6,897 | 129,303 |
| Of which: no in-center HD | 512 | 1,460 |
| Separate: five territories | 62 | 1,716 |

Units: facilities and stations. The first two rows overlap; the five territories are American Samoa, Guam, the Northern Mariana Islands, Puerto Rico and the U.S. Virgin Islands. All 62 territorial facilities flagged in-center HD. [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv)

### A service flag is not an operating-status check

Keep sites where the in-center HD flag is Yes, including sites that also offer peritoneal dialysis (PD) or home HD training. Exclude HD=No sites even where stations are reported. Eleven HD=Yes sites report zero stations: retain the facilities and add no equipment. No station values are blank. The file has no daily operating-status or closure-date field; profit status is not operating status. [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

Certification date can be initial certification or recertification. It supplies neither machine age nor present operating status. Coverage is limited to listed Medicare-registered sites in the 50 states and DC, not unlisted or all federal providers. It excludes home machines, inpatient-only acute fleets, disposables and water systems. Station counts do not measure staffed shifts, utilization or available machines; verify shift schedules, staffing, downtime and device availability separately. [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

---

## Use coverage to decide whom to verify first

California, Texas and Florida together report 38,176 stations at in-center sites, or 29.5% of the study total. Texas has more sites than California (701 versus 642), but fewer stations. Staffing a service territory by clinic count therefore answers a different question from planning for its equipment footprint. [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv)

### Five states with the most reported stations

![Reported stations at in-center sites in five states](assets/en-figure1.svg)

Unit: stations. Ranking uses facility totals including mixed-service sites. Source: [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv).

| CMS operator label | In-center sites | Stations |
| --- | ---: | ---: |
| Fresenius Medical Care | 2,524 | 49,489 |
| DaVita | 2,604 | 48,352 |
| All other labels | 1,769 | 31,462 |

The two largest operator labels account for 97,841 stations (75.7%). Their purchasing calendars matter, but their footprint does not identify machine brands, locked contracts or replacement years. The median site reports 17 stations. California CCN 752564 reports the maximum, 254; we retain it as filed. Excluding that row would leave 129,049 stations. [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

---

## Turn stations into an annual replacement scenario

CMS records all stations at a facility, not their allocation. There are 57,803 stations at 3,220 sites flagging HD alone and 71,500 at 3,677 also offering PD or home HD training. The reference case assigns all stations in the former group and 90% in the latter to in-center HD. It then applies 1.05 machine equivalents per adjusted station. The extra 5% illustrates a net allowance such as spares, not an observed spare ratio. [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2)

**Annual equivalents = (57,803 + 71,500 × mixed-site HD allocation) × machines per adjusted station ÷ cycle years.** The reference yields 122,153 adjusted stations and 128,260.65 installed machine equivalents. Dividing by the cycle approximates long-run flow only with a stable footprint, reasonably even ages and one-for-one replacement.

| Scenario | Mixed share | Units/station | Years | Equiv./year |
| --- | ---: | ---: | ---: | ---: |
| Long cycle | 80% | 1.00 | 12 | 9,584 |
| Reference | 90% | 1.05 | 10 | 12,826 |
| Short cycle | 100% | 1.10 | 8 | 17,779 |

Fresenius estimates about ten years of durability for its dialysis machines from field data across countries. The company notes the internal study was not externally validated and comparative competitor data were limited. It anchors a reference cycle, not a U.S. retirement rule. Eight and twelve years and the allocation and machine ratios are analytical assumptions. [\[4\]](https://freseniusmedicalcare.com/content/dam/fresenius-medical-care/global/en/04_media/pdf/publications/2025/FME_Annual_Report_2025_EN.pdf#page=87)

### Which input matters most?

Holding allocation and machine ratio fixed gives 16,033 equivalents/year at eight years and 10,688 at twelve. Raising the mixed-site share by ten percentage points adds about 751 equivalents/year. To narrow the range, verify commissioning, operating hours and retirements before refining station totals.

---

## Three records, three different procurement signals

A reference to dialysis equipment does not establish an open replacement tender. First identify the decision stage and what the money covers, then decide whether it belongs in the model.

### Washington: a station expansion, not a replacement list

In August 2021 the state evaluated a conditional expansion at NKC Auburn from 12 to 14 stations. The USD 169,805 project included construction, fixed and movable equipment, design and tax. The October 2026 CMS file lists 15 at the same address, CCN 502520. A past authorization and a later facility total differ in scope and date; the one-station difference is not proof of a machine purchase or replacement. [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[6\]](https://doh.wa.gov/sites/default/files/legacy/Documents/2300/2021/EvalCN21-67.pdf#page=1)

### Cook County: a board request is not a transaction price

A July 14, 2021 board request for Stroger Hospital’s dialysis department sought 15 machines with monitoring clips, capped at USD 226,492. It establishes no CCN, inpatient/outpatient use, replacement versus expansion, separate prices or confirmed delivery. The amount divided by 15 is not a machine price; the historical request is not an open lead. [\[7\]](https://cookcountyhealth.org/wp-content/uploads/Item-IIIC-Contracts-and-Procurement-Items-07-22-21.pdf#page=17)

### Veterans Affairs: 25 machines already awarded

VA order 36C26026F0087, signed November 18, 2025, obligated USD 464,687.50 to Fresenius USA for 25 machines and five clips. Its performance period ended February 19, 2026; the record supplies no CCN, inpatient/outpatient or replacement/expansion assignment and no serial-level acceptance. Its award is not open and cannot be subtracted from listed-footprint turnover. The county and VA records illustrate procurement stages; they do not measure replacements in this CMS cohort. [\[5\]](https://api.usaspending.gov/api/v2/awards/CONT_AWD_36C26026F0087_3600_36C10G22D0012_3600/)

---

## From potential turnover to deliverable orders

### Three steady-state views of the same listed footprint

![Steady-state annual turnover under alternative assumptions](assets/en-figure2.svg)

Unit: machine equivalents/year, rounded. The alternatives are not additive or statistical confidence limits. Sources: [\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) [\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2) [\[4\]](https://freseniusmedicalcare.com/content/dam/fresenius-medical-care/global/en/04_media/pdf/publications/2025/FME_Annual_Report_2025_EN.pdf#page=87); inputs appear in the model section.

Annual turnover proxies physical replacement TAM only for the CMS-listed Medicare-registered footprint in 50 states and DC, excluding unlisted equipment. It does not clear repairs that defer replacement, compatibility checks, incumbent contracts or budget approval, and it uses no observed machine ages. Fleet-wide upgrades, life extensions or closures can move a given year away from steady state. Actual national contestable units (SAM) and one supplier’s obtainable units (SOM) remain unverified.

| Fictional portfolio: one year, units | Units |
| --- | ---: |
| Replacement candidates; no expansions | 120 |
| Exclude in order: ineligible / locked / unfunded | 20 / 30 / 10 |
| Open SAM: 120 − 20 − 30 − 10 | 60 |
| Wins at 35% / install capacity / deliverable SOM | 21 / 18 / 18 |

Exclusion groups do not overlap; the fictional 30 locked units do not include the VA example. The assumed 35% win share applies to units, not tender count. Filling 18 installation slots requires at least 52 open units at that share. AccountCase accepts aggregate inputs only. The following page shows how to deduplicate and classify an external serial/lot register before entering B2:B5.

---

## Build a procurement register before quoting

LedgerDemo and fictional-ledger.csv give an entirely fictional example. Record facility/CCN (DEMO identifiers are not real CCNs), serial or nonoverlapping lot and quantity, active/standby status, commissioning and retirement/addition dates, replacement or expansion, approval, technical eligibility, existing commitment, funded budget period, bid/delivery windows and evidence.

| Demo lot | Project / state | Units | First classification |
| --- | ---: | ---: | ---: |
| A01 | Replacement / active | 20 | Ineligible |
| B01 | Replacement / active | 30 | Locked |
| C01 | Replacement / standby | 10 | Unfunded |
| D01 | Replacement / active | 60 | Open |
| A02 | Expansion / new | 5 | Expansion |

For D01, assume 60 active machines commissioned in June 2017, with 2027 replacement and funding approved in Q4 2026. Bid in Q2 2027, deliver in Q4. Eligible and uncommitted, all 60 enter the open pool. Dates and evidence labels are fictional.

Reconcile CCN and serial first; count an asset only once across asset and contract lists. Trace lots to distinct machines and hold unverified opportunities separately. For in-period replacement only: 120 units, less 20 ineligible, 30 locked and 10 unfunded, leaving 60 open. The five expansion units sit outside 120. Enter the four aggregates manually into B2:B5; the demonstration ledger does not auto-feed the model.

### Compare quotes on the same configuration and term

For an open lot, quote identical equipment functionality, configuration, count and delivery site. Separate machine, accessories, installation, training and maintenance; align warranty, service horizon, taxes, freight and USD denomination. Compare costs over the same term, not inferred naked-machine prices from historical bundles.

---

## Scope, evidence and reproducibility

**Scope.** Through December 2026; CMS-listed Medicare-registered sites in the 50 states and DC, not all U.S. equipment. Actual monetary amounts are historical nominal USD. No national revenue estimate or clinical recommendation. Companion files contain original CSV bytes, the field crosswalk, facility/state/operator tables, assumption sets and an editable chart workbook.

**Sources:**

[\[1\]](https://data.cms.gov/provider-data/dataset/23ew-n7w9) CMS Provider Data Catalog, 23ew-n7w9: release date and download entry.

[\[2\]](https://data.cms.gov/provider-data/sites/default/files/resources/610e4ab03db86f9cfac93530c3ba5a7c_1792706819/DFC_FACILITY_2.csv) CMS October 2026 raw CSV, records on rows 2–7,472. CCNs 502520 and 752564 are on CSV rows 5,954 and 7,352 (including header).

[\[3\]](https://data.cms.gov/provider-data/sites/default/files/data_dictionaries/dialysis/DF_Data_Dictionary.pdf#page=2) CMS dialysis dictionary, July 2026 edition, PDF pp. 2–3: CCN, state, operators, services, stations and certification.

[\[4\]](https://freseniusmedicalcare.com/content/dam/fresenius-medical-care/global/en/04_media/pdf/publications/2025/FME_Annual_Report_2025_EN.pdf#page=87) Fresenius Medical Care 2025 Annual Report, p. 87: durability and limits of the company study.

[\[5\]](https://api.usaspending.gov/api/v2/awards/CONT_AWD_36C26026F0087_3600_36C10G22D0012_3600/) USAspending VA order 36C26026F0087: description, obligation, signing date and performance period.

[\[6\]](https://doh.wa.gov/sites/default/files/legacy/Documents/2300/2021/EvalCN21-67.pdf#page=1) Washington DOH, CN21-67, August 12, 2021; covering letter pp. 1–2 and evaluation p. 1: Auburn expansion.

[\[7\]](https://cookcountyhealth.org/wp-content/uploads/Item-IIIC-Contracts-and-Procurement-Items-07-22-21.pdf#page=17) Cook County Health, July 22, 2021 procurement packet, PDF p. 17: board request H21-76-100.

[\[8\]](https://commons.wikimedia.org/wiki/File:Dialyseger%C3%A4t_5008.jpg) Florian Rettner, November 5, 2010, Bad Homburg, Germany. Author’s public-domain dedication; proportionally resized.

**Recalculate.** Locate each source row through Facilities.csv_row; reconcile ByState against Operators. Change allocation, machine factor and cycle in Scenarios, and use LedgerDemo to prepare and deduplicate an external register before entering the aggregate counts in AccountCase B2:B5; no automatic link.
