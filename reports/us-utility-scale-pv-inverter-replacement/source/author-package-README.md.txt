# U.S. utility-scale PV inverter replacements / 美国光伏电站逆变器更换
Weltin Shao · Weltin Research · December 2026 / 2026年12月

**Start with either PDF.** HTML and GitHub Flavored Markdown editions use the adjacent figures/ directory; preserve the directory structure when copying. Both reports link to the numbered original sources. The Excel workbook contains native, editable charts and formulas; gold Scenario cells are intended inputs.

**口径。** 本包按 2025 年末是否运行及初始投运年月筛选机组交流铭牌容量；电站达到 1 MW 门槛，不要求每个机组都达到 1 MW。筛选容量不是逆变器台数、招标额或实测更换量。35% 是条件于已分配年龄权重的联合实现折减，未计入权重的实际既往更换才需扣除，不重复扣除往年权重或仍存原装设备。年度试算、价格、覆盖率和中标率均可调整，不能作为实际市场或合同结果。

## Data and workbook map

| CSV | Worksheet | Unit / scope |
|---|---|---|
| data/generators.csv | Raw | Selected original fields, 7,979 generator records. Text generator_id + plant_code identifies one record. Initial commercial service from the generator schedule; DC MW joined from the solar supplement. One missing DC value stays blank. |
| data/cohorts.csv | Cohorts | Surviving generator count, AC nameplate MW and net summer MW by commissioning year. No generators in the 2004 vintage. |
| data/states_window.csv | States_2027 | All states with nonzero screened capacity for commissioning years 2012–17, sorted by baseline nameplate MW; fixed baseline, not changed by Scenario inputs. |
| data/scenario.csv | Scenario | One-year 2027 illustration; static CSV snapshot, dynamic workbook. Source stocking year is always 2025. |
| data/sources.csv | Sources | Source IDs, titles, locators and links. |
| data/dictionary.csv | Dictionary | Exact CSV and worksheet column definitions. |

**Reproduce the source extract:** Get the 2025 final ZIP at https://www.eia.gov/electricity/data/eia860/xls/eia8602025.zip. From the Operable sheet of 3_1_Generator_Y2025.xlsx, use rows below the row 2 headers. Select the 50 states and DC, Solar Photovoltaic, OP, PV, SUN. Join to 3_3_Solar_Y2025.xlsx / Operable on (Plant Code, Generator ID). Exclude proposed and retired records. Do not equate age-screened stock with inverter equipment age, retirement, repowering, or an unawarded purchase. Age at year end = target calendar year less the initial commercial operating year. A target year beyond 2025 reuses the frozen inventory; future additions and closures are not simulated.

**Scenario arithmetic:** Sum AC MW for vintage years from target year minus oldest assumed age through target year minus youngest assumed age (both inclusive). Divide by the number of whole ages for an illustrative equal-weight first-cycle allocation. Multiply sequentially by the exchange, service, uncommitted and award shares, cap at the firm's annual delivery capacity and apply a scope-matched USD/MWac. The 35% joint realization factor is conditional on the first-cycle age allocation: survival, previously completed exchanges not already accounted for by the age weights, and the decision to exchange. Do not deduct earlier weighted years again or apply a second survival haircut to surviving original equipment. The benchmark is illustrative, not a reported price or nationwide distribution. Threshold = annual delivery capacity / uncommitted serviceable MW; it is undefined when that denominator is zero.

**Attribution:** Cover photograph: Airman 1st Class Nadine Y. Barclay / U.S. Air Force, Nellis AFB (2007), U.S. public-domain work, [source and original](https://commons.wikimedia.org/wiki/File:Giant_photovoltaic_array.jpg). Display-cropped on the cover. It is not a photograph of the Topaz project and does not imply endorsement. EIA data are from U.S. government publications; the NREL and RNWBL sources are linked, not redistributed. Figures other than the photograph were generated from the included EIA extract.
