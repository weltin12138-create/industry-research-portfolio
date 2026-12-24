#!/usr/bin/env python3
"""Verify the worked examples against the six published XLSX files. Python standard library."""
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


HARDWARE_FILE = "humanoid_components_cost_evidence.xlsx"
SOFTWARE_FILE = "embodied_ai_model_data_software_evidence.xlsx"


def components():
    s=Sheet(HARDWARE_FILE,"自制外购复算")
    rows=table("reports/humanoid-components-cost/data/make-buy-scenario.csv")
    fields=list(rows[0])[1:20]
    for i,r in enumerate(rows,2):
        j=str(i); v=lambda c:s.value(c+j)
        for c,k in zip("BCDEFGHIJKLMNOPQRST",fields):near(v(c),r[k],"0.000000001")
        f={"U":"(1-C{j})*N{j}","V":"C{j}+U{j}*O{j}","W":"P{j}+Q{j}+U{j}*R{j}+(1-V{j})*S{j}",
           "X":"E{j}/F{j}+G{j}/H{j}+I{j}","Y":"L{j}+U{j}*M{j}",
           "Z":"ROUNDDOWN(ROUND(J{j}*K{j}*60/Y{j},9),0)","AA":"ROUNDDOWN(ROUND(Z{j}*V{j},9),0)",
           "AB":"MIN(B{j},AA{j})","AC":"B{j}-AB{j}","AD":"ROUNDUP(ROUND(AB{j}/V{j},9),0)",
           "AE":"AC{j}=0","AF":"X{j}+AD{j}*W{j}","AG":"AF{j}/AB{j}","AH":"B{j}*AI{j}","AI":"D{j}+T{j}",
           "AJ":'IF(AE{j},AH{j}-AF{j},"")'}
        s.formulas({c+j: formula.format(j=j) for c,formula in f.items()})
        rework=(1-v("C"))*v("N"); y=v("C")+rework*v("O")
        variable=v("P")+v("Q")+rework*v("R")+(1-y)*v("S")
        fixed=v("E")/v("F")+v("G")/v("H")+v("I")
        minutes=v("L")+rework*v("M")
        attempts=(v("J")*v("K")*60/minutes).quantize(D(".000000001")).to_integral_value(rounding=ROUND_FLOOR)
        capacity=(attempts*y).quantize(D(".000000001")).to_integral_value(rounding=ROUND_FLOOR)
        output=min(v("B"),capacity); required=(output/y).quantize(D(".000000001")).to_integral_value(rounding=ROUND_CEILING)
        make=fixed+required*variable; buy=v("B")*(v("D")+v("T"))
        for key,value in dict(final_yield=y,expected_variable_cost_per_initial_cny=variable,annual_fixed_cost_cny=fixed,
            initial_attempt_capacity=attempts,good_unit_capacity=capacity,planned_good_output=output,unfilled_demand=v("B")-output,
            initial_attempts_required=required,make_cost_for_planned_output_cny=make,make_cost_per_planned_good_cny=make/output,
            buy_total_cost_for_demand_cny=buy).items():near(value,r[key],"0.000001")
        feasible=output==v("B")
        assert feasible==(r["make_full_demand_feasible"]=="TRUE")
        if feasible: near(buy-make,r["buy_minus_make_cost_if_both_feasible_cny"],"0.000001")
        else: assert not r["buy_minus_make_cost_if_both_feasible_cny"]
        if r["scenario"]=="base":
            near(make,7418092); near(buy-make,921908)
    print("Components: all 15 make/buy scenarios; base CNY 7,418,092 vs 8,340,000; infeasible rows omit full-demand savings")


def embodied_software():
    s=Sheet(SOFTWARE_FILE,"API费用复算")
    for i,r in enumerate(table("reports/embodied-ai-model-data-software/data/api_usage_scenarios.csv"),2):
        j=str(i);v=lambda c:s.value(c+j)
        cols={"B":"share_jobs_with_one_extra_retry","C":"monthly_jobs","D":"base_calls_per_job","E":"extra_calls_per_retry_job",
              "G":"input_tokens_per_call","H":"output_tokens_per_call_incl_thinking","K":"input_usd_per_million","L":"output_usd_per_million"}
        for c,k in cols.items():near(v(c),r[k])
        s.formulas({c+j:x.format(j=j) for c,x in {"F":"C{j}*(D{j}+B{j}*E{j})","I":"F{j}*G{j}","J":"F{j}*H{j}","M":"I{j}*K{j}/1000000","N":"J{j}*L{j}/1000000","O":"M{j}+N{j}","P":"O{j}/C{j}"}.items()})
        calls=v("C")*(v("D")+v("B")*v("E")); cost=calls*(v("G")*v("K")+v("H")*v("L"))/1000000
        near(calls,r["monthly_calls"]);near(cost,r["total_usd_month"])
        near(cost/v("C"),r["usd_per_job"])
        if r["tariff_period"]=="2026_current" and v("B")==D(".2"):near(cost,128)

    s=Sheet(SOFTWARE_FILE,"数据采集复算")
    base=None
    for i,r in enumerate(table("reports/embodied-ai-model-data-software/data/data_collection_scenarios.csv"),2):
        j=str(i);v=lambda c:s.value(c+j)
        cols={"B":"real_accepted_episodes","C":"sim_accepted_episodes","D":"cycle_min_per_real_attempt_incl_reset",
              "E":"video_min_per_real_attempt_excl_reset","F":"scheduled_collection_share","G":"real_quality_pass_share",
              "L":"collection_rmb_per_scheduled_hour","M":"label_rmb_per_raw_real_attempt","P":"sim_screen_pass_share",
              "R":"sim_generation_screen_rmb_each","T":"sim_scene_setup_rmb","U":"governance_storage_rmb",
              "V":"holdout_real_validation_rmb","W":"extra_validation_rmb"}
        for c,k in cols.items():near(v(c),r[k])
        s.formulas({c+j:x.format(j=j) for c,x in {"H":"ROUNDUP(ROUND(B{j}/G{j},9),0)","I":"H{j}*D{j}/60/F{j}",
            "N":"I{j}*L{j}","O":"H{j}*M{j}","Q":"ROUNDUP(ROUND(C{j}/P{j},9),0)","S":"Q{j}*R{j}","X":"N{j}+O{j}+S{j}+T{j}+U{j}+V{j}+W{j}","Y":"$X$2-X{j}"}.items()})
        a=(v("B")/v("G")).quantize(D(".000000001")).to_integral_value(rounding=ROUND_CEILING)
        h=a*v("D")/60/v("F"); sim=(v("C")/v("P")).quantize(D(".000000001")).to_integral_value(rounding=ROUND_CEILING)
        total=h*v("L")+a*v("M")+sim*v("R")+v("T")+v("U")+v("V")+v("W")
        if base is None:base=total
        near(a,r["raw_real_attempts"]);near(sim,r["raw_sim_generated_episodes"])
        near(total,r["total_rmb"]);near(base-total,r["saving_relative_all_real_rmb"])
        if r["scenario"]=="Hybrid": near(total,146250)
        elif r["scenario"]=="Hybrid_extra_validation":near(total,176250)

    s=Sheet(SOFTWARE_FILE,"多站复用复算")
    for i,r in enumerate(table("reports/embodied-ai-model-data-software/data/software_reuse_scenarios.csv"),2):
        j=str(i);v=lambda c:s.value(c+j)
        for c,k in zip("ABCDEFG",list(r)[:7]):near(v(c),r[k])
        s.formulas({c+j:x.format(j=j) for c,x in {"H":"(B{j}+D{j})*E{j}+F{j}","I":"(C{j}+D{j})*E{j}+F{j}",
             "J":"A{j}*H{j}","K":"G{j}+A{j}*I{j}","N":"J{j}-K{j}", "O":'IF(H{j}>I{j},ROUNDUP(ROUND(G{j}/(H{j}-I{j}),9),0),"")'}.items()})
        independent=(v("B")+v("D"))*v("E")+v("F")
        shared=(v("C")+v("D"))*v("E")+v("F")
        saving=v("A")*(independent-shared)-v("G")
        near(independent,r["independent_per_site_rmb"]);near(shared,r["shared_marginal_rmb_per_site"]);near(saving,r["total_savings_shared_rmb"])
        if independent>shared:
            need=(v("G")/(independent-shared)).quantize(D(".000000001")).to_integral_value(rounding=ROUND_CEILING)
            near(need,r["min_sites_nonnegative_savings"])
            if v("C")==80:near(need,5)
        else:assert not r["min_sites_nonnegative_savings"]

    s=Sheet(SOFTWARE_FILE,"作者实验读数复算")
    raw=Sheet(SOFTWARE_FILE,"模型实验原表")
    for i,r in enumerate(table("reports/embodied-ai-model-data-software/data/model_scaling.csv"),2):
        j=str(i)
        s.formulas({c+j:x.format(j=j) for c,x in {"F":"B{j}/(D{j}*E{j})*100","G":"C{j}/(D{j}*E{j})*100"}.items()})
        v=lambda c:raw.value(c+j)
        near(v("F")/(v("D")*v("E"))*100,r["g1_op_success_pct"]);near(v("G")/(v("D")*v("E"))*100,r["g2_90d_success_pct"])
    print("Embodied AI: 6 API, 3 data collection and 45 software reuse scenarios; 4 benchmark settings, 8 rates checked")

if __name__=="__main__":
    materials(); ai_chips(); inference(); robotics(); components(); embodied_software()
