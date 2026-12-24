#!/usr/bin/env python3
"""Verify the worked examples against the four published XLSX files. Python standard library."""
import csv
import posixpath
import zipfile
import xml.etree.ElementTree as ET
from decimal import Decimal as D, ROUND_CEILING, ROUND_FLOOR
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SS="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
DOC="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG="http://schemas.openxmlformats.org/package/2006/relationships"
def table(p):
    with (ROOT/p).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def near(x,y,tol="0"):
    if abs(D(x)-D(y))>D(tol): raise AssertionError(f"{x} != {y} (tolerance {tol})")

class Sheet:
    def __init__(self,file,sheet):
        with zipfile.ZipFile(ROOT/"output"/file) as z:
            wb=ET.fromstring(z.read("xl/workbook.xml"))
            rid=next(s.get("{"+DOC+"}id") for s in wb.findall(".//{"+SS+"}sheet") if s.get("name")==sheet)
            rel=next(s.get("Target") for s in ET.fromstring(z.read("xl/_rels/workbook.xml.rels")).findall("{"+PKG+"}Relationship") if s.get("Id")==rid)
            path=rel.lstrip("/") if rel.startswith("/") else posixpath.normpath("xl/"+rel)
            self.cells={c.get("r"): c for c in ET.fromstring(z.read(path)).findall(".//{"+SS+"}c")}
    def value(self,ref):
        c=self.cells[ref]
        if c.find("{"+SS+"}f") is not None: raise AssertionError(ref+" is not a hardcoded assumption")
        return D(c.findtext("{"+SS+"}v"))
    def formulas(self, refs):
        for ref, expected in refs.items():
            got=self.cells[ref].findtext("{"+SS+"}f")
            if got!=expected: raise AssertionError(f"{ref}: formula changed from {expected} to {got}; review the example")

def materials():
    s=Sheet("company_comparison.xlsx","Materials customer cost"); v=s.value
    s.formulas({"C9":"C2*C3*12","C10":"C9*C4/1000","C11":"C9*C5","C12":"C10*C6/10000","C13":"C12+C7+C8","C14":"C13*10000/C11"})
    wafers=v("C2")*12*v("C3"); kg=wafers*v("C4")/1000; good=wafers*v("C5")
    cash=kg*v("C6")+10000*(v("C7")+v("C8"))
    near(kg,"960"); near(good,"235200"); near(cash,"2120000"); near((cash/good).quantize(D(".01")),"9.01")
    rows={r["variable"]: r["value"] for r in table("reports/advanced-packaging-materials/data/scenario_model.csv") if r["scenario"]=="Exhibit03 customer switching cost"}
    near(kg,rows["Annual relevant material demand"]); near(good,rows["Annual good wafers"])
    print("Materials: 960 kg; 235,200 good wafers; CNY 2.12m; CNY 9.01 / good wafer")

def ai_chips():
    file="china_ai_chips_company_comparison.xlsx"
    s=Sheet(file,"AI unit economics"); v=s.value
    s.formulas({"C10":"ROUNDDOWN(MIN(C2:C4)*C5,0)","C12":"C6-C7-C8","C13":"C10*C12-C9","C14":"ROUNDUP(C9/C12,0)"})
    qty=(min(v("C2"),v("C3"),v("C4"))*v("C5")).to_integral_value(rounding=ROUND_FLOOR)
    unit=v("C6")-v("C7")-v("C8")
    near(qty,4800); near(unit,12000); near(qty*unit-v("C9"),-2400000)
    near((v("C9")/unit).to_integral_value(rounding=ROUND_CEILING),5000)
    s=Sheet(file,"AI exit sensitivity"); v=s.value
    s.formulas({"B13":"B2/B3","B14":"B13*(1-B5)^2","B15":"B2*B4/B14"})
    stake=v("B2")/v("B3")*(1-v("B5"))**2
    near(stake,"0.064"); near(v("B2")*v("B4")/stake,2343750000)
    print("AI chips: 4,800 accepted cards; CNY 2.4m shortfall; 5,000-card break-even; 6.4% stake; CNY 2.34375bn exit equity")

def inference():
    s=Sheet("semiconductor_substitution_evidence.xlsx","情景复算")
    rows=table("reports/semiconductor-substitution/data/technical_scenarios.csv")
    for i,r in enumerate(rows,2):
        j=str(i); v=lambda c: s.value(c+j)
        for c,k in zip("BCDEFGHI",("capex_wanyuan","depreciation_years","other_opex_wanyuan","facility_kw","active_hours","electricity_rmb_kwh","adaptation_wanyuan","qualified_tps")): near(v(c),r[k])
        s.formulas({c+j:formula.format(j=j) for c,formula in {"J":"E{j}*F{j}*G{j}/10000","K":"B{j}/C{j}+D{j}+H{j}+J{j}","L":"F{j}*3600*I{j}/100000000","M":"K{j}*100/L{j}"}.items()})
        energy=v("E")*v("F")*v("G"); total=(v("B")/v("C")+v("D")+v("H"))*10000+energy; tokens=v("F")*3600*v("I")
        near(energy/10000,r["annual_energy_wanyuan"]); near(total/10000,r["annual_total_wanyuan"]); near(tokens/100000000,r["annual_tokens_yi"])
        near(total*1000000/tokens,r["cost_rmb_per_million"],"0.000001")
    print("Inference: all four published scenarios; cost per million qualified tokens = 15.00 / 20.30 / 17.21 / 15.67 CNY")

def robotics():
    s=Sheet("industrial_humanoid_robots_evidence.xlsx","TCO情景复算")
    rows=table("reports/industrial-humanoid-robots/data/tco_scenarios.csv")
    fields=("shifts","days","hours_per_shift","annual_demand_units","equipment_wanyuan","integration_wanyuan","life_years","maintenance_wanyuan","safety_software_wanyuan","fte_per_shift","wages_wanyuan_per_fte_year","avg_facility_kw","electricity_rmb_kwh","effective_work_ratio","cycle_seconds","acceptance_ratio")
    for i,r in enumerate(rows,2):
        j=str(i); v=lambda c: s.value(c+j)
        for c,k in zip("CDEFGHIJKLMNOPQR",fields): near(v(c),r[k])
        s.formulas({c+j:f.format(j=j) for c,f in {"U":"ROUNDDOWN(ROUND(T{j}*3600/Q{j}*R{j},9),0)","V":"MIN(F{j},U{j})","W":"F{j}-V{j}","AC":'IF(V{j}>0,AB{j}*10000/V{j},"")',"AD":"W{j}=0"}.items()})
        hours=v("C")*v("D")*v("E")
        capacity=(hours*v("P")*3600/v("Q")*v("R")).quantize(D(".000000001")).to_integral_value(rounding=ROUND_FLOOR)
        good=min(v("F"),capacity)
        annual=(v("G")+v("H"))/v("I")+v("J")+v("K")+v("C")*v("L")*v("M")+hours*v("N")*v("O")/10000
        near(capacity,r["capacity_good_units_floor"]); near(good,r["actual_good_units"]); near(v("F")-good,r["shortfall_units"])
        near(annual,r["annual_total_wanyuan"],"0.000001"); near(annual*10000/good,r["cost_rmb_per_good_unit"],"0.0000001")
    print("Robotics: all ten TCO scenarios; one-shift manual case: 80,000 accepted units, CNY 1.353 per unit")

if __name__=="__main__":
    materials(); ai_chips(); inference(); robotics()
