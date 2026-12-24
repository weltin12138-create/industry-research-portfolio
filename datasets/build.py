#!/usr/bin/env python3
"""Build or verify the public research CSV views, offline. Python 3.8+, stdlib only."""
import argparse
import csv
import io
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PACK, AI, SUB, BOT = ("advanced-packaging-materials", "china-ai-chips",
                      "semiconductor-substitution", "industrial-humanoid-robots")


def table(slug, name):
    p = "reports/" + slug + "/" + name
    with (ROOT / p).open(encoding="utf-8-sig", newline="") as f:
        return p, list(csv.DictReader(f))


def source_map(slug, name="source_log.csv"):
    rows = table(slug, name)[1]
    result = {r["source_id"]: r for r in rows}
    if len(result) != len(rows):
        raise ValueError("Duplicated source ID in " + name)
    return result


def provenance(slug, p, n):
    return dict(report=slug, input_file=p, input_record=n)


def finances():
    result = []
    for slug in (PACK, AI):
        src = source_map(slug)
        p, rows = table(slug, "data/company_financials.csv")
        for n, r in enumerate(rows, 1):
            s = src[r["source_id"]]
            result.append(dict(company=r["company"], ticker=r["ticker"],
                fiscal_year_end=r["fy_end"], currency=r["currency"], unit="billion",
                revenue=r["revenue_bn"], cost_of_sales_or_revenue=r.get("cost_of_sales_bn", r.get("cost_of_revenue_bn")),
                net_income_attributable=r["net_income_attributable_bn"], operating_cash_flow=r["operating_cash_flow_bn"],
                source_id=r["source_id"], document=s["title"], source_url=s["url"], source_locator=s["page_or_section"],
                **provenance(slug, p, n)))
    return sorted(result, key=lambda r: (r["ticker"], r["fiscal_year_end"]))


def commercial():
    p, rows = table(AI, "data/case_evidence_2026.csv")
    src = source_map(AI)
    output = []
    for n, r in enumerate(rows, 1):
        kind, metric = r["value_type"], r["metric"]
        if kind == "scenario":
            continue
        assert kind in {"disclosed", "calculated", "disclosed bound", "calculated bound"}, kind
        s = src[r["source_id"]]
        # Keep the inequality attached to a censored value even in a spreadsheet filter.
        if "bound" in kind:
            if "upper bound" in metric: op = "<"
            elif "lower bound" in metric: op = ">"
            else: raise ValueError(metric)
        else: op = "eq"
        if kind.startswith("calculated") and not r["calculation"]: raise ValueError(metric)
        output.append(dict(company=s["organization_or_company"], scope=r["scope"], period=r["period"],
            metric=metric, relation=op, value=r["value"], unit=r["unit"], evidence_type=kind,
            calculation=r["calculation"], qualification=r["caveat"], source_id=r["source_id"],
            document=s["title"], source_url=r["url"], source_locator="PDF "+r["pdf_pages"],
            **provenance(AI, p, n)))
    return output


def benchmark():
    p, rows = table(SUB, "data/technical_decode.csv")
    src = source_map(SUB, "data/technical_sources.csv")
    spec_rows = table(SUB, "data/technical_evidence.csv")[1]
    def parameter(src_id, metric):
        return next(r["value"] for r in spec_rows if r["source_id"] == src_id and r["metric"] == metric)
    out = []
    for n, r in enumerate(rows, 1):
        assert r["source_id"] == "T03;T04"
        for device, col, prefill in (("Ascend 950DT", "ascend950dt_output_toks_sec_device","950DT预填充设备数"),
                                     ("SM100","sm100_output_toks_sec_device","SM100预填充设备数")):
            out.append(dict(platform=device, checkpoint="DeepSeek-V4.1-Flash / Flash-1017",
                phase="offline decode", requests_per_dp_rank=r["requests_per_dp_rank"],
                context_tokens=parameter("T04","上下文"), decode_devices=parameter("T03","两平台各自用于解码的设备数"),
                prefill_devices=parameter("T03",prefill), assumed_draft_acceptance_pct=parameter("T04","草稿接受率"),
                output_tokens_per_second_per_device=r[col], measurement="approximate chart readout",
                source_id=r["source_id"], source_url=src["T03"]["url"], source_locator=src["T03"]["locator"],
                method_url=src["T04"]["url"], parameters_file="reports/"+SUB+"/data/technical_evidence.csv",
                **provenance(SUB,p,n)))
    return out


def policy():
    p, rows = table(SUB,"data/policy_evidence.csv")
    categories = {"P11":"legislative_action_record","P12":"roll_call","P13":"enrolled_bill_text",
                  "P14":"government_statement","P16":"government_statement"}
    out=[]
    for n,r in enumerate(rows,1):
        sid = r["source_id"]
        if sid == "P15": continue  # issuer filing, not a government action
        category = "regulatory_rule" if sid in {"P%02d"%i for i in range(1,11)} else categories[sid]
        out.append(dict(source_id=sid, record_type=category, publication_or_update_date=r["publication_date"],
            event_or_effective_date_text=r["action_or_effective_date"], status_at_snapshot=r["legal_or_evidence_status"],
            authority=r["issuer"], document=r["title"], segment=r["chain_segment"], fact=r["verified_fact"],
            scope=r["reading_or_scope"], checked_as_of=r["checked_date"], source_url=r["url"],
            source_locator=r["pinpoint"], **provenance(SUB,p,n)))
    return sorted(out,key=lambda x:(x["publication_or_update_date"],x["source_id"]))


# One edition per market series and one public disclosure per observation.
# Pick examples of each stage, not every repeated press release or regional subtotal.
ROBOT_IDS = {
    "industry_context": [1,3,13,29],
    "site_or_customer": [54,55,56,57,62,63,64,65,90,91,92,95,96,97,103,104],
    "company_financials": [70,72,74,79,81,83]
}
def robots():
    p, rows = table(BOT,"data/market_evidence.csv")
    wanted={"M-%03d"%i:g for g,ids in ROBOT_IDS.items() for i in ids}
    out=[]
    for n,r in enumerate(rows,1):
        eid=r["evidence_id"]
        if eid not in wanted: continue
        out.append(dict(evidence_id=eid, series=wanted[eid], entity_or_location=r["geography_or_entity"],
            period=r["period"], metric=r["metric"], value=r["value"], unit_with_qualifier=r["unit"],
            stage=r["evidence_stage"], scope=r["scope_and_limitations"], publisher=r["publisher"],
            publication_date=r["publication_date"], source_id=r["source_id"], document=r["title"],
            source_url=r["source_url"], source_locator=r["pinpoint"], **provenance(BOT,p,n)))
    assert {r["evidence_id"] for r in out} == set(wanted)
    return out


def validate(name, rows, key):
    seen = set()
    for r in rows:
        k = tuple(r[c] for c in key)
        if k in seen: raise ValueError(f"{name}: duplicate {k}")
        seen.add(k)
        if not r["source_locator"].strip() or not urlsplit(r["source_url"]).netloc or urlsplit(r["source_url"]).scheme not in {"http","https"}:
            raise ValueError(f"{name}: missing provenance {k}")
        if not (ROOT/r["input_file"]).is_file() or r["input_record"] < 1: raise ValueError(k)
    assert rows


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check",action="store_true",help="compare in memory without changing files")
    args=ap.parse_args()
    views=[("semiconductor-companies",finances,("ticker","fiscal_year_end")),
           ("ai-chip-commercialization",commercial,("company","scope","period","metric")),
           ("ai-inference-benchmarks",benchmark,("platform","requests_per_dp_rank","checkpoint")),
           ("export-control-timeline",policy,("source_id",)),
           ("robotics-evidence",robots,("evidence_id",))]
    for name,func,key in views:
        rows=func(); validate(name,rows,key)
        # Strict numeric checks on observation and optional financial values.
        if name=="semiconductor-companies":
            for row in rows:
                for k in ("revenue","cost_of_sales_or_revenue","net_income_attributable","operating_cash_flow"):
                    if row[k]: assert Decimal(row[k]).is_finite()
        if name=="ai-chip-commercialization":
            assert all(Decimal(r["value"]).is_finite() for r in rows)
            if not all(r["relation"] in ("<",">") for r in rows if "bound" in r["evidence_type"]): raise ValueError("bound")
        buff=io.StringIO(newline="")
        w=csv.DictWriter(buff,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader(); w.writerows(rows)
        # Uniform UTF-8 without BOM, reproducible on Windows and POSIX.
        path=ROOT/"datasets"/(name+".csv")
        if args.check:
            # Accept a working tree checked out by Git with CRLF line endings.
            if path.read_text(encoding="utf-8")!=buff.getvalue(): raise SystemExit("Stale dataset: "+str(path))
        else:
            path.write_bytes(buff.getvalue().encode("utf-8"))
        print(f"{name}: {len(rows)}")
if __name__=="__main__":
    main()
