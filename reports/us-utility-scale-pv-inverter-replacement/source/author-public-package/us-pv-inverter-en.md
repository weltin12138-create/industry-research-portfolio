# When do U.S. utility-scale solar plants need replacement inverters?

Weltin Shao

Keywords: U.S. solar, PV inverters, equipment replacement, commissioning year, AC capacity, procurement

![Photovoltaic array at Nellis Air Force Base, Nevada](figures/nellis-pv.jpg)

Nellis AFB, Nevada, 2007. Photograph: U.S. Air Force / Nadine Y. Barclay. Illustrative site, not the replacement case. [\[5\]](https://commons.wikimedia.org/wiki/File:Giant_photovoltaic_array.jpg)

**Finding:** Operating PV generators that turn 10–15 in 2027 represent 24,526.9 MWac. That is a starting point for equipment checks, not a volume of inverter orders. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

**Method:** Sum generator records from the 2025 final U.S. Energy Information Administration (EIA) inventory. Check what age misses against a documented partial replacement. [\[1\]](https://www.eia.gov/electricity/data/eia860/) [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[4\]](https://rnwbl.com/2024/09/17/rnwbl-completes-inverter-replacement-project-enhances-performance-at-topaz-solar-farms/)

**Updated:** December 2026. This study covers existing U.S. PV plants, not the first purchase of equipment for new plants.

## Count generators before measuring capacity

On September 10, 2026, EIA released the final 2025 annual inventory. It is the latest complete annual file available for this update, not a year-end 2026 fleet list. The 1 MW reporting threshold applies to combined nameplate capacity at the plant, not to each generator. [\[1\]](https://www.eia.gov/electricity/data/eia860/) [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

| Selection / check             | Records | Treatment                                                  |
|-------------------------------|---------|------------------------------------------------------------|
| Operable, nonempty plant code | 27,918  | All technologies and operable statuses                     |
| Solar Photovoltaic technology | 7,999   | Excludes solar thermal, batteries and other technologies   |
| OP: in commercial service     | 7,979   | Removes 15 OA and 5 OS; excludes proposed/retired tabs     |
| Match to solar supplement     | 7,979   | One-to-one on plant code + generator ID; no duplicate keys |

The scope is the 50 states and DC. All selected records have prime mover PV and energy source SUN. Batteries are excluded; the PV side of a co-located project remains. The sample spans 7,309 plants. The 341 individual records below 1 MW represent 165.2 MWac and should not be dropped. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

### Three ratings answer different questions

The model sums AC nameplate ratings: 152,847.6 MWac. Net summer capacity totals 151,910.72 MW and measures operating capability. One solar-supplement DC rating is absent. Neither metric replaces AC nameplate. Different inverter configurations can support the same AC capacity. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

## Which commissioning years warrant a closer look?

At the end of 2027, the 2,477 generator records first in service from 2012 to 2017 turn 10–15 years old. They represent 16.0% of the operating AC nameplate in the 2025 inventory. This is the age of the generator record, not the inverter. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

![AC nameplate of operating PV generators by commissioning year, 2012–17](figures/vintages-en.svg)

Unit: MWac. Only the commissioning years in the 2027 screen are shown. Source: EIA, aggregated by initial commercial operating year. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

At a 2024 NREL workshop, George Kemper of DEPCOM described costing models that often assume an inverter life of around 10 or 15 years, with shorter lives possible in hot climates. This was a practitioner’s observation, not a national failure distribution or a mandatory replacement interval. [\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21)

Assume instead that every unit is exchanged at the same anniversary: year 10 selects 5,251.2 MWac from 2017; year 12 selects 3,419.9 MWac from 2015; year 15 selects 1,607.4 MWac from 2012. These first-cycle alternatives are mutually exclusive. Do not add them. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21)

## California and North Carolina account for half

To prioritize service calls, look at the geography of older equipment rather than total U.S. solar capacity. California and North Carolina together account for 12,590.2 MWac, or 51.3% of the 2012–17 national cohort. This supports checking those states first, not assigning them half of open work. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

![Six largest states by operating AC nameplate from the 2012–17 vintages](figures/states-en.svg)

Unit: MWac. The top six states are shown; percentages use the full 24,526.9 MWac cohort as the denominator. Source: EIA. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

Capacity concentration does not measure the number of sales calls. California has 544 generator records in the window and North Carolina 493. Average size per record is about 17.0 versus 6.8 MWac. A record is not a purchasing entity: one owner may control multiple sites, and a single plant can open in phases. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

A useful first check is whether the original unit is still installed, parts are available and an existing service or purchase agreement covers it. Only then should the remaining exchangeable AC capacity move onto a sales list.

## A completed replacement still appears in the age screen

Topaz Solar Farm in California is EIA plant 57695. All five generator records first entered service in 2013–14 and fall within the age screen. Yet on September 17, 2024, contractor RNWBL announced that it had already completed inverter replacement in two arrays. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[4\]](https://rnwbl.com/2024/09/17/rnwbl-completes-inverter-replacement-project-enhances-performance-at-topaz-solar-farms/)

| Evidence            | What it establishes                                      | What remains unknown                                                |
|---------------------|----------------------------------------------------------|---------------------------------------------------------------------|
| EIA inventory       | 2013: 2 records, 281.0 MWac; 2014: 3 records, 304.9 MWac | Not an inverter register or 585.9 MWac of untouched equipment       |
| Contractor closeout | Replacement completed in two arrays                      | No mapping to the five generator IDs, replaced MW or contract value |

The dates do not conflict: a generator can retain its initial service date after some inverters are replaced. It would be wrong either to book 585.9 MWac of new orders or to remove the entire plant from further checks. Exclude only completed blocks from first-cycle opportunity, not the entire plant. Completed work is not an open tender. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[4\]](https://rnwbl.com/2024/09/17/rnwbl-completes-inverter-replacement-project-enhances-performance-at-topaz-solar-farms/)

### Repair, refurbishment or replacement?

Where warranties and spares are available, repairs or refurbishment may be preferable. Downtime, support and equipment compatibility change the economics. The workshop also discusses partial repowering and salvaging equipment. This study has not verified a national open tender list or unawarded capacity. [\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21)

### Owner checklist: from equipment to RFQ

- Map each array/block to the EIA plant and actual inverter IDs.
- Verify installation or latest exchange date and affected AC MW.
- Check fault records, OEM and parts support, and warranties.
- Compare same-scope repair and replacement quotes and outage costs.
- Verify status: under investigation, ready for RFQ, awarded or completed. Unknowns stay under investigation.

## How much of the screen could a supplier deliver?

Consider a 2027 illustration only. Allocate equal first-cycle weight to each whole age from 10 to 15 (one sixth each). The annual allocation is 24,526.9 ÷ 6 = 4,087.8 MWac/year. This allocates each vintage once across its own six-year window; it does not replace the same equipment six times. [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) [\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21)

| Step                           | Assumption or rule                                                 | MWac/year   |
|--------------------------------|--------------------------------------------------------------------|-------------|
| First-cycle annual allocation  | Six equal anniversary weights                                      | 4,087.8     |
| Whole-equipment exchange       | 35% joint realization factor, conditional on the annual allocation | 1,430.7     |
| Within service reach           | 40% of the preceding exchange scope                                | 572.3       |
| Not contractually committed    | 50% of technically serviceable MW                                  | 286.1       |
| Illustrative awards → delivery | Win 25%; cap delivery at 50 MWac/year                              | 71.5 → 50.0 |

The 35% is conditional on the allocated first-cycle age weights. It jointly reflects survival, prior completed exchanges not already reflected in those weights, and whether whole-equipment exchange proceeds. Do not deduct prior weighted years again or apply a second survival haircut to surviving original equipment.

Enter USD 50,000/MWac for supply, removal and installation: delivering 50 MWac would correspond to USD 2.5m, before tax and excluding lost generation. The unit value is a placeholder, not a price quote. Below a win rate of roughly 17.5% (50 ÷ 286.15), awards rather than crew capacity constrain delivery.

Moving only the exchange fraction from 35% to 45% adds 408.8 MWac/year to exchange scope. Checking which original units remain in service is therefore a better first step than fine-tuning price. Actual U.S. serviceable available market (SAM) and supplier serviceable obtainable market (SOM) remain unknown. Replace 35% with verified equipment histories; replace 40% and 50% with service access and award status. Request quotes on the same work scope before valuing deliveries.

## Research scope and sources

**Reproduce:** Join the 2025 final generator and solar schedules on plant code and text generator ID. All 7,979 pairs agree on AC nameplate, initial operating year and month. Year totals describe current capacity of surviving records in the 2025 file, not historical annual installations. [\[1\]](https://www.eia.gov/electricity/data/eia860/) [\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip)

**Limits:** Ages are measured at target year-end; month is retained in the extract. Pre-2012 generators could need delayed or repeat exchanges; younger units could fail early. Post-2025 additions, retirements and uprates are not dynamically modeled. The screen is neither an upper nor a lower bound for all replacements.

### Sources

[\[1\]](https://www.eia.gov/electricity/data/eia860/) U.S. EIA, Form EIA-860 detailed data. The final 2025 annual release was published on September 10, 2026.

[\[2\]](https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip) EIA, final 2025 ZIP: 3_1_Generator and 3_3_Solar, Operable sheets; instructions PDF pp. 1, 12–13 for reporting threshold, rating, OP and initial commercial service.

[\[3\]](https://docs.nlr.gov/docs/fy24osti/90315.pdf#page=21) NREL, 2024 Photovoltaic Inverter Reliability Workshop, printed pp. 12–13 (PDF pp. 21–22); the lifetime assumptions are attributed to a speaker.

[\[4\]](https://rnwbl.com/2024/09/17/rnwbl-completes-inverter-replacement-project-enhances-performance-at-topaz-solar-farms/) RNWBL, Topaz Solar Farms project closeout, September 17, 2024, opening two paragraphs; contractor disclosure.

[\[5\]](https://commons.wikimedia.org/wiki/File:Giant_photovoltaic_array.jpg) U.S. Air Force / Airman 1st Class Nadine Y. Barclay, Nellis AFB, 2007. U.S. public-domain photograph via Wikimedia Commons.

**Companion files:** The workbook highlights editable assumptions in gold and includes two native charts. CSVs contain the generator extract, vintages, state screen, baseline scenario, sources and field dictionary.
