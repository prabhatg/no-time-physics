"""Generate A-only range locks and score independently initiated B returns."""
import argparse
import csv
from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from pathlib import Path
import sys
sys.dont_write_bytecode=True
from network import physical_specimen,trial,affine_benchmark,triggers
from reader import forecast,fit
ROOT=Path(__file__).resolve().parent

def fixture():
    return json.loads((ROOT/"fixtures.json").read_text())

def save(path,rows):
    with path.open("w",newline="") as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)

def load(path):
    with path.open() as f:
        return list(csv.DictReader(f))

def predict(out):
    if (out/"lock.sha256").exists():
        raise ValueError("Use a fresh prediction directory")
    fx=fixture()
    standards,side_a=[],[]
    for material in "AB":
        case="standard"
        spec=physical_specimen(case,fx)
        for r in trial(spec,material,triggers(case,material,fx),fx["horizon"]):
            standards.append(dict(material=material,standard_length=fx["standard_length"],
                nonce=r["nonce"],emitted=r["emitted"],returned=r["returned"]))
    for case in [*fx["nominal"],*fx["controls"]]:
        spec=physical_specimen(case,fx)
        for r in trial(spec,"A",triggers(case,"A",fx),fx["horizon"]):
            side_a.append(dict(case=case,nonce=r["nonce"],emitted=r["emitted"],
                returned=r["returned"],planned_B_emit=triggers(case,"B",fx)[r["nonce"]-1]))
    save(out/"standards.csv",standards)
    save(out/"A_only.csv",side_a)
    save(out/"forecast.csv",forecast(load(out/"standards.csv"),load(out/"A_only.csv")))
    with (out/"lock.sha256").open("w") as f:
        for name in ("standards.csv","A_only.csv","forecast.csv"):
            f.write(hashlib.sha256((out/name).read_bytes()).hexdigest()+"  "+name+"\n")


def draw(rows,fx,out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({"svg.hashsalt":"G92","svg.fonttype":"none"})
    fig,(a,b)=plt.subplots(1,2,figsize=(10,3.5),layout="constrained")
    lookup={r["case"]:r for r in rows if r["nonce"]==1}
    for key,sty,label in (("delta_B","o","Observed B"),("pred_B","+","From A echoes"),("rival_B","x","Rival from A")):
        data=[lookup[c] for c in fx["nominal"]]
        a.scatter([float(r["A_range"]) for r in data],[float(r[key]) for r in data],marker=sty,s=63,label=label)
    a.set(xlabel="A range (reference tiles)",ylabel="B return interval (local ticks)")
    a.legend(fontsize=8)
    cases=("dwell","rate","gauge_base","gauge_shift")
    for i,(key,label) in enumerate((("A_range","A"),("B_range","B"))):
        b.scatter([x+.06*(i-.5) for x in range(4)],[float(lookup[c][key]) for c in cases],
                  marker=("o","x")[i],s=48,label=label)
    b.set(xticks=range(4),xticklabels=["Dwell","Rate","Gauge 0","Gauge 6"],ylabel="Echo range (tiles)")
    b.legend(fontsize=8)
    fig.savefig(out/"G92.svg",metadata={"Date":None})
    plt.close(fig)


def score(lock,out):
    fx=fixture()
    for line in (lock/"lock.sha256").read_text().splitlines():
        h,file=line.split()
        assert hashlib.sha256((lock/file).read_bytes()).hexdigest()==h
    scale=fit(load(lock/"standards.csv"))
    predictions={(r["case"],int(r["nonce"])):r for r in load(lock/"forecast.csv")}
    rows,stamps,charts,schedules,rivals,checks,ratios=[],[],[],[],[],[],[]
    observations={}
    def check(case,name,actual,expected):
        checks.append(dict(case=case,test=name,actual=actual,expected=expected,passed=int(actual==expected)))
    def experiment(case,source,rival=False):
        spec=physical_specimen(case,fx,rival)
        requests=triggers(case,source,fx)
        ref=trial(spec,source,requests,fx["horizon"])
        model=affine_benchmark(spec,source,requests)
        tag=f"{case}/{source}"+("/rival" if rival else "")
        check(tag,"analytic_stamps",ref,model)
        for mode,seed in [("fifo",0),("lifo",11),*(("random",s) for s in fx["schedule_seeds"])]:
            got=trial(spec,source,requests,fx["horizon"],mode,seed)
            schedules.append(dict(case=case,source=source,rival=int(rival),scheduler=mode,
                opaque_seed=seed,same_stamps=int(got==ref)))
        return ref
    for case in [*fx["nominal"],*fx["controls"]]:
        spec=physical_specimen(case,fx)
        charts.append(dict(case=case,tiles=len(spec.forward),forward_hidden=sum(spec.forward),
            backward_hidden=sum(spec.backward),period_A=spec.a_period,period_B=spec.b_period,
            origin_A=spec.a_origin,origin_B=spec.b_origin))
        for source in "AB":
            records=experiment(case,source)
            observations[case,source]=records
            for rr in records: stamps.append(dict(case=case,source=source,**rr))
        for a,b in zip(observations[case,"A"],observations[case,"B"]):
            n=a["nonce"]; p=predictions[case,n]
            da,db=a["returned"]-a["emitted"],b["returned"]-b["emitted"]
            A=F(da)/scale["A"]; B=F(db)/scale["B"]
            dwell=F(a["reflected_remote"]-a["received_remote"])/scale["B"]
            cb=F(p["predicted_delta_B"]); rb=F(p["rival_delta_B"])
            raw=dict(case=case,nonce=n,A_range=A,B_range=B,survey_tiles=len(spec.forward),
                delta_A=da,delta_B=db,pred_B=cb,rival_B=rb,nominal_error_ticks=cb-db,
                observed_remote_hold_in_tiles=dwell,A_range_corrected=A-dwell)
            rows.append(raw)
            check(f"{case}/{n}","A_replay",A,F(p["length_from_A"]))
            if case in fx["nominal"] or case.startswith("gauge"):
                check(f"{case}/{n}","local_return",b["returned"],F(p["predicted_B_return"]))
                check(f"{case}/{n}","A_vs_independent_survey",A,len(spec.forward))
                check(f"{case}/{n}","B_vs_independent_survey",B,len(spec.forward))
            elif case=="dwell":
                check(f"{case}/{n}","transparent_forecast_miss_ticks",cb-db,2)
                check(f"{case}/{n}","dwell_corrected_length",A-dwell,B)
            elif case=="rate":
                check(f"{case}/{n}","transparent_forecast_miss_ticks",cb-db,3)
    for case in ("standard",*fx["nominal"]):
        for r in experiment(case,"B",True):
            key=r["nonce"]
            delta=r["returned"]-r["emitted"]
            expected=scale["B"] if case=="standard" else F(predictions[case,key]["rival_delta_B"])
            rivals.append(dict(case=case,nonce=key,delta_B_rival=delta,predicted_rival=expected,
                               emitted=r["emitted"],returned=r["returned"]))
            check(f"{case}/rival/{key}","rival_physical_replay",delta,expected)
    for c,d in combinations(fx["nominal"],2):
        r,s=(next(x for x in rows if x["case"]==k) for k in (c,d))
        ratio=F(r["survey_tiles"],s["survey_tiles"])
        ratios.append(dict(case_1=c,case_2=d,A_ratio=r["A_range"]/s["A_range"],
                           B_ratio=r["B_range"]/s["B_range"],survey_ratio=ratio))
        check(c+"/"+d,"ratio_A_B_survey",int(ratios[-1]["A_ratio"]==ratios[-1]["B_ratio"]==ratio),1)
    for source in "AB":
        base=observations["gauge_base",source]
        check(source,"all_four_stamps_gauge_invariant",observations["gauge_shift",source],base)
        check(source,"uncompensated_remote_stamp_changes",int(observations["gauge_uncompensated",source]!=base),1)
    check("rival","held_out_difference_at_least_two",int(any(abs(r["delta_B"]-r["rival_B"])>=2
          for r in rows if r["case"] in fx["nominal"])),1)
    check("schedules","all_identical",sum(1-x["same_stamps"] for x in schedules),0)
    # Store short deterministic pass/fail keys for comparisons whose full tuples already appear in stamps.csv.
    for r in checks:
        if isinstance(r["actual"],list):
            digest=lambda v:hashlib.sha256(json.dumps(v,sort_keys=True).encode()).hexdigest()
            r["actual"],r["expected"]=digest(r["actual"]),digest(r["expected"])
    for name,data in (("stamps",stamps),("results",rows),("evaluator",charts),("schedules",schedules),
                      ("rival",rivals),("checks",checks),("ratios",ratios)):
        save(out/(name+".csv"),data)
    draw(rows,fx,out)
    if not all(r["passed"] for r in checks):
        raise RuntimeError("A preregistered check failed; see checks.csv")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="mode",required=True)
    sub.add_parser("predict").add_argument("--out",type=Path,required=True)
    s=sub.add_parser("score")
    s.add_argument("--lock",type=Path,required=True)
    s.add_argument("--out",type=Path,required=True)
    args=parser.parse_args(); args.out.mkdir(parents=True,exist_ok=True)
    if args.mode=="predict": predict(args.out)
    else: score(args.lock,args.out)
