# 数据说明 / Data notes

CMS Medicare-registered facilities only, release 2026-10-28 modified October 22, 2026; not a census of all U.S. machines or providers. English source headers remain unchanged in the original file. Preserve the leading zeros of the six-character CCN: import CCN as text, not as an integer.

| File | Grain / use |
| --- | --- |
| cms-2026-10-original.csv | Unmodified official 7,471-row, 146-column release. Header is CSV row 1. |
| cms-distribution.json | CMS distribution metadata: release, modification, planned next update, CSV and dictionary addresses. |
| facilities.csv | All 7,471 CCNs. Projection of 11 original fields plus source row and geography. Facility status is not inferred. |
| field-crosswalk.csv | Exact field headers, CMS variables and dictionary page locators. |
| state-bridge.csv | 56 jurisdictions: coverage and service scope. 50 states + DC in market; territories separately. |
| operator-coverage.csv | 30 operator labels for in-center sites within 50 states + DC; not equipment suppliers. |
| turnover-scenarios.csv | Alternative conditional stock and annual equivalents. Fractions/years are assumptions. |
| fictional-account.csv | Illustrative aggregate 2027 inputs and outputs, not a national SAM/SOM. |
| fictional-ledger.csv | Fully fictional five-lot template; deduplicate and classify each real external serial/lot first; manually fill AccountCase B2:B5. No automatic link. |
| sources.csv | Primary hyperlinks and individual source locators, including cover attribution. |

**口径。** 机构数量按独立CCN；站位是机构总量。没有机器序列号、启用时间、未授标采购数量、当前营业状态或纯设备成交价。认证日期不是设备安装日期。仅本报告的目标市场排除五个美国属地，原始数据保留其全部记录。

**Editable workbook.** ByState reads Facilities; Summary and Operators reconcile independently. Scenarios and AccountCase are separate: procurement amounts in Evidence are historical heterogeneous records, not model parameters. LedgerDemo is a template; users must reconcile external distinct serials/lots, exclude expansions and apply first-exclusion order before entering totals. Compare same-configuration/term quotes with separate bare equipment, accessories, install, training and maintenance. A valid zero is retained; invalid shares/cycles or impossible exclusion inputs return #N/A. Charts are native Excel chart objects. Annual equivalents are not physical integer orders; display rounding follows calculation.

**Reuse.** This archive identifies CMS and all original sources. The cover is a public-domain photograph by Florian Rettner (Germany, November 5, 2010), proportionally resized for the report. No affiliation with any provider, public agency or manufacturer is implied.
