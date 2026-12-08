"""Score real-space wave packets against the pre-frozen diamond-lattice predictions."""
import argparse
import csv
import os
from pathlib import Path
import sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
sys.dont_write_bytecode=True
import numpy as np
from forecast import table
from packet import ballistic,mode,simulate

ROOT=Path(__file__).resolve().parent


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    with (ROOT/"predictions.csv").open(newline="") as f:
        pred=list(csv.DictReader(f))
    scores,traces,checks,transfer=[],[],[],[]
    sampling=[]
    entries={}
    def check(case,name,v,op,lim):
        rules={"<":np.less,">":np.greater,">=":np.greater_equal}
        checks.append(dict(case=case,test=name,value=float(v),relation=op,limit=lim,
                           passed=int(rules[op](v,lim))))
    for sign in (-1,1):
        check("blank","speed_"+str(sign),abs(ballistic(sign==1)-sign),"<",1e-12)
    for row in pred:
        case=row["case"]
        theta,k=float(row["theta"]),float(row["k"])
        omega,r,v=float(row["omega"]),float(row["R"]),float(row["v"])
        pole,_=mode(theta,k)
        h=1e-7
        fd=(mode(theta,k+h)[0]-mode(theta,k-h)[0])/(2*h)
        check(case,"plane_eigenphase",abs(pole-omega),"<",1e-8)
        check(case,"plane_speed_fd",abs(fd-v),"<",1e-8)
        width_rows={}
        for width in (24,48):
            shot,samples=simulate(theta,k,width)
            records={**row,"width_coefficient":width,**shot,"delta_v":shot["v_measured"]-v,
                     "delta_lattice":shot["R_measured"]-r,
                     "delta_measured_lorentz":shot["R_measured"]-shot["measured_lorentz"]}
            scores.append(records)
            width_rows[width]=records
            # Supplementary, post-score aliasing audit. Compare all-front phase winding
            # with the preregistered five-front sampling on exactly the same packet.
            fine,fine_trace=simulate(theta,k,width,stride=1)
            winding_error=max(abs(t["unwrapped_phase"]-u["unwrapped_phase"])
                              for t,u in zip(samples,fine_trace[::5]))
            if winding_error>1e-10:
                raise ArithmeticError(f"Five-front sampling missed a winding in {case}")
            sampling.append(dict(case=case,width_coefficient=width,all_front_max_step=fine["max_phase_step"],
                                 five_front_winding_error=winding_error))
            for sample in samples:
                traces.append(dict(case=case,width_coefficient=width,**sample))
            prefix=case+f"/w{width}"
            check(prefix,"norm",shot["max_norm_error"],"<",1e-10)
            check(prefix,"nonzero_phase_sample",shot["min_projection"],">",1e-12)
            check(prefix,"phase_step_branch",shot["max_phase_step"],"<",np.pi)
        best=width_rows[48]
        entries[case]=best
        check(case,"packet_speed",abs(best["delta_v"]),"<",.0015)
        check(case,"packet_phase",abs(best["delta_lattice"]),"<",.0015)
        check(case,"width_sensitivity",abs(best["R_measured"]-width_rows[24]["R_measured"]),"<",.003)
    a,b=entries["M1_s1_v8"],entries["M2_s1_v8"]
    check("coarse","exact_material_split",abs(float(a["R"])-float(b["R"])),">",.004)
    check("coarse","exact_material_B_lorentz_departure",abs(float(b["delta_R"])),">",.006)
    check("coarse","measured_material_split",abs(a["R_measured"]-b["R_measured"]),">",.003)
    for denom in (1,2,4,8):
        a,b=(entries[f"M{i}_s{denom}_v8"] for i in (1,2))
        gap=abs(float(a["R"])-float(b["R"]))
        error=max(abs(float(a["delta_R"])),abs(float(b["delta_R"])))
        exact_ratio=abs(float(entries[f"M2_ratio_s{denom}"]["delta_R"]))
        if denom>1:
            check(f"1/{denom}","exact_material_split_decay",prior_gap/gap,">",3.)
            check(f"1/{denom}","matched_v_lorentz_decay",prior_error/error,">",3.)
            check(f"1/{denom}","fixed_ratio_lorentz_decay",prior_ratio/exact_ratio,">",3.)
        transfer.append(dict(scale=1/denom,theta_A=a["theta"],theta_B=b["theta"],
                             k_A=a["k"],k_B=b["k"],v_target=.8,R_L=.6,
                             R_A=a["R"],R_B=b["R"],packet_v_A=a["v_measured"],
                             packet_v_B=b["v_measured"],packet_R_A=a["R_measured"],
                             packet_R_B=b["R_measured"],absolute_exact_split=gap,
                             max_exact_lorentz_error=error,fixed_ratio_error=exact_ratio))
        prior_gap,prior_error,prior_ratio=gap,error,exact_ratio
    check("finest","exact_material_split",prior_gap,"<",.0002)
    check("finest","exact_lorentz_distance",prior_error,"<",.0002)
    for i in (1,2):
        check("finest","packet_lorentz_M"+str(i),
              abs(entries[f"M{i}_s8_v8"]["delta_measured_lorentz"]),"<",.0015)
    left,right=entries["M2_s1_vminus8"],entries["M2_s1_v8"]
    check("mirror","exact_phase_symmetry",abs(float(left["R"])-float(right["R"])),"<",1e-5)
    check("mirror","packet_phase_symmetry",abs(left["R_measured"]-right["R_measured"]),"<",1e-5)
    for filename,rows in (("packets.csv",scores),("trace.csv",traces),
                          ("refinement.csv",transfer),("checks.csv",checks),("phase_sampling.csv",sampling)):
        table(out/filename,rows)
    draw(out,entries,transfer)
    print(f"{sum(r['passed'] for r in checks)}/{len(checks)} checks passed.")
    for test in checks:
        if not test["passed"]: print("Frozen miss:",test)


def draw(out,entries,transfer):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams.update({"svg.hashsalt":"G93_comoving","svg.fonttype":"none"})
    from matplotlib import pyplot as plt
    fig,(a,b)=plt.subplots(1,2,layout="constrained",figsize=(9.4,3.75))
    for i,c in [(1,"#236c77"),(2,"#b35334")]:
        pts=[entries[f"M{i}_s1_v{j}"] for j in (0,4,6,8)]
        a.plot([float(p["v"]) for p in pts],[float(p["delta_R"]) for p in pts],
               ls="-",lw=1.5,c=c,label=f"θ = {0.1*i:g}")
        a.scatter([p["v_measured"] for p in pts],[p["delta_measured_lorentz"] for p in pts],
                  facecolor="none",edgecolor=c,s=48)
    a.axhline(0,c=".45",lw=.8,ls="--")
    a.set(xlabel="Speed / blank front speed",ylabel="Rest-normalized phase minus Lorentz value",
          title="Calibrated specimens, matched speeds")
    a.legend(frameon=False,fontsize=8)
    b.plot([r["scale"] for r in transfer],[r["absolute_exact_split"] for r in transfer],
           marker="o",label="A–B split",c="#286a61")
    b.plot([r["scale"] for r in transfer],[r["max_exact_lorentz_error"] for r in transfer],
           marker="s",label="Maximum Lorentz error",c="#a84d2d")
    b.set(xscale="log",yscale="log",xticks=[.125,.25,.5,1],xticklabels=["1/8","1/4","1/2","1"],
          xlabel="Scale of rest collision angle",ylabel="Absolute rest-normalized phase difference",
          title="Long-wave refinement at v = 0.8")
    b.legend(frameon=False,fontsize=8)
    fig.savefig(out/"G93_phase.svg",metadata={"Date":None})
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
