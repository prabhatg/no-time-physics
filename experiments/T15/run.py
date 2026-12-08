"""T15 fixed-pair transfer to a permanent first-click receiver."""
import argparse
import csv
import os
from pathlib import Path
import sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
sys.dont_write_bytecode=True

import numpy as np
from first_click import analyses, balance, timed

KAPPAS=(.5,.25,1.)
ROOT=Path(__file__).resolve().parent


def load_routes(file):
    with file.open(newline="") as stream:
        raw=list(csv.DictReader(stream))
    if len(raw)!=2 or [r["route"] for r in raw]!=["R1","R2"]:
        raise ValueError("T15 requires two inherited locked T14 routes.")
    return [{k:row[k] for k in ("route","upper","lower","a","b","c")} for row in raw]


def save(out,name,rows):
    with (out/name).open("w",newline="") as f:
        writer=csv.DictWriter(f,rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,".16g") if isinstance(v,(float,np.floating)) else v
                             for k,v in row.items()})


def make_plot(out,comparisons):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams.update({"svg.hashsalt":"T15_first_click","svg.fonttype":"none"})
    from matplotlib import pyplot as plt
    colors=("#69478e","#176b67","#ab5031")
    fig,(ax,bx)=plt.subplots(1,2,figsize=(9.2,3.9),layout="constrained")
    criteria=["m","Q_A","p_A","p_B","Qplus_A","Qzero_A","Qminus_A"]
    for i,k in enumerate(sorted(KAPPAS)):
        values={r["criterion"]:r["R1_minus_R2"] for r in comparisons if r["kappa"]==k}
        ys=np.arange(len(criteria))+.21*(i-1)
        ax.scatter([values[name] for name in criteria],ys,label=f"κ={k:g}",c=colors[i],s=24)
        bx.scatter([k],[values["Q_B"]],color=colors[i],s=45)
    ax.axvspan(-.005,.005,color="#bfdccc",alpha=.7)
    ax.axvline(0,color="0.6",lw=.6)
    ax.set(yticks=range(len(criteria)),yticklabels=["Acceptance","A signed Q","A population",
           "Spectator population","A Q (+1)","A Q (0)","A Q (−1)"],
           xlabel="R1 minus R2 (dimensionless)",title="Transfer of A's record")
    ax.invert_yaxis()
    ax.legend(frameon=False,fontsize=8)
    bx.axhspan(-.02,.02,color="#e9ddd1")
    bx.axhline(0,color="0.6",lw=.6)
    bx.set(xticks=sorted(KAPPAS),xlabel="Monitor strength κ (J/ℏ)",ylabel="Q_B(R1) − Q_B(R2)",
           title="B discrimination on the fixed routes")
    fig.savefig(out/"T15_first_click.svg",metadata={"Date":None})
    plt.close(fig)


def run(routes,out):
    out.mkdir(parents=True,exist_ok=True)
    far,analyzers,matrices,tails,diagnostics,checks,comparisons=[],[],[],[],[],[],[]
    summary={}
    def check(meta,name,value,op,limit):
        rules={"<":np.less,">":np.greater,"<=":np.less_equal,">=":np.greater_equal}
        checks.append({**meta,"check":name,"value":value,"relation":op,"limit":limit,
                       "passed":int(rules[op](value,limit))})
    for k in KAPPAS:
        cases=[(r,True) for r in routes]
        if k==.5:
            cases.extend([({**routes[0],"route":"blank","upper":"...","lower":"..."},True),
                          ({**routes[0],"route":"detached","upper":"...","lower":"..."},False)])
        for r,connected in cases:
            route=r["route"]
            meta=dict(kappa=k,route=route)
            arms=(r["upper"],r["lower"])
            weights=tuple(float(r[n]) for n in "abc")
            d,dark,info=balance(arms,weights,k,connected)
            benchmark,history=timed(arms,weights,k,dark,connected)
            near=d["near"].trace().real
            m=d["far"].trace().real
            diagnostics.append({**meta,"near":near,"far":m,"dark":dark,**info})
            for h in history:
                tails.append({**meta,**h})
            check(meta,"balance_probability",abs(near+m+dark-1),"<",1e-8)
            check(meta,"timed_probability",history[-1]["probability_error"],"<",1e-8)
            check(meta,"finite_bright_tail",abs(history[-1]["bright_remaining"]),"<=",1e-10)
            for group,D in d.items():
                ext=benchmark[group]
                check(meta,group+"_matrix_error",np.max(abs(D-ext)),"<",1e-8)
                check(meta,group+"_hermiticity",np.max(abs(D-D.conj().T)),"<",1e-10)
                check(meta,group+"_minimum_eigenvalue",np.min(np.linalg.eigvalsh(D)),">=",-1e-10)
                check(meta,group+"_mass",D.trace().real,">=",-1e-10)
                for i in range(3):
                    for j in range(3):
                        matrices.append({**meta,"class":group,"row":"SAB"[i],"col":"SAB"[j],
                                         "real":D[i,j].real,"imag":D[i,j].imag,
                                         "timed_real":ext[i,j].real,"timed_imag":ext[i,j].imag})
            if not connected:
                check(meta,"detached_any_click",abs(near)+abs(m),"<",1e-10)
                check(meta,"detached_no_click",dark,">",1-1e-9)
                continue
            if m<1e-12:
                raise ArithmeticError("Far ensemble is empty; conditional moments are undefined.")
            obs,hist=analyses(d["far"])
            qa=obs["Q_A"]
            common=0<=qa<=np.sin(np.pi/3)
            forecast=np.sin(1.5*np.arcsin(qa)) if common else None
            far.append({**r,"kappa":k,"mass":m,**obs,"rest_branch":int(common),"rest_B":forecast})
            readable={"m":m,**obs}
            for label,(p,z,n) in hist.items():
                mode,j=label.split("_")
                analyzers.append({**meta,"analyzer":label,"p_plus":p,"p_zero":z,"p_minus":n,
                                  "mean":p-n})
                check(meta,label+"_sum",abs(p+z+n-1),"<",1e-9)
                check(meta,label+"_signed_mean",abs(p-n-obs[label]),"<",1e-9)
                for name,val in (("plus",p),("zero",z),("minus",n)):
                    readable[mode+name+"_"+j]=val
            summary[k,route]=readable
            if route=="blank":
                check(meta,"blank_acceptance",m,">",.01)
                check(meta,"blank_response",max(abs(v) for v in obs.values()),"<",1e-9)
        one,two=summary[k,"R1"],summary[k,"R2"]
        names=["m","Q_A","X_A","p_A","p_B","Qplus_A","Qzero_A","Qminus_A","Xplus_A",
               "Xzero_A","Xminus_A","Q_B"]
        for name in names:
            d=one[name]-two[name]
            is_b=name=="Q_B"
            passed=abs(d)>.02 if is_b else abs(d)<=.005
            comparisons.append(dict(kappa=k,criterion=name,R1=one[name],R2=two[name],
                                    R1_minus_R2=d,relation=("abs>" if is_b else "abs<="),
                                    limit=(.02 if is_b else .005),passed=int(passed)))
        for r in ("R1","R2"):
            check({"kappa":k,"route":r},"acceptance_floor",summary[k,r]["m"],">=",.05)
    for name, rows in [("far.csv",far),("analyzers.csv",analyzers),("matrices.csv",matrices),
                       ("tails.csv",tails),("diagnostics.csv",diagnostics),("checks.csv",checks),
                       ("comparisons.csv",comparisons)]:
        save(out,name,rows)
    make_plot(out,comparisons)
    # Supplementary control proposed after the fixed-pair results were scored.
    from dark_control import regression
    save(out,"supplementary_dark.csv",[regression()])
    for k in KAPPAS:
        c=[r for r in comparisons if r["kappa"]==k]
        m_pass=all(summary[k,r]["m"]>=.05 for r in ("R1","R2"))
        print(f"κ={k:g} record transfer {bool(all(r['passed'] for r in c) and m_pass)}, "
              f"{sum(r['passed'] for r in c)}/{len(c)} pair criteria.")
    print(f"{sum(row['passed'] for row in checks)}/{len(checks)} apparatus and numerical checks.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--routes",type=Path,default=ROOT/"routes.csv")
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(load_routes(args.routes),args.out)
