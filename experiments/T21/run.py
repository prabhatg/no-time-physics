"""T21 first-click comparison of calibrated words and static Hamiltonian transport."""
import argparse
import csv
import os
from fractions import Fraction
from pathlib import Path
import sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
sys.dont_write_bytecode=True

import numpy as np
from forecast import CONTROLS,HELD
from transport import (balance, integrate, scalar_benchmark, settings, timed_gate)

ROOT=Path(__file__).resolve().parent


def save(file,rows):
    with file.open("w",newline="") as stream:
        writer=csv.DictWriter(stream,rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,".16g") if isinstance(v,(float,np.floating)) else v
                             for k,v in row.items()})


def predictions():
    states={}
    with (ROOT/"forecast.csv").open(newline="") as source:
        for row in csv.DictReader(source):
            d=np.empty((3,3),complex)
            for i,a in enumerate("SAB"):
                for j,b in enumerate("SAB"):
                    d[i,j]=complex(float(Fraction(row[a+b+"_re"])),
                                   float(Fraction(row[a+b+"_im"])))
            states[row["word"]]=d
    return states


def read(d):
    m=d.trace().real
    rho=d/m
    obs=dict(mass=m,purity=np.trace(rho@rho).real)
    for j,label in enumerate("SAB"):
        obs["p_"+label]=rho[j,j].real
        if j:
            obs["Q_"+label]=-2*rho[j,0].imag
            obs["X_"+label]=2*rho[j,0].real
    return obs


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    pred=predictions()
    readings,matrices,history,checks,calibrations=[],[],[],[],[]
    results={}
    def check(case,metric,v,op,limit):
        rules={"<":np.less,">":np.greater,"<=":np.less_equal,">=":np.greater_equal}
        checks.append(dict(case=case,test=metric,value=v,relation=op,limit=limit,
                           passed=int(rules[op](v,limit))))
    for j,name in enumerate("AB",1):
        psi=timed_gate(name)[:,0]
        d=np.outer(psi,psi.conj())
        ref=pred[name]
        calibrations.append(dict(probe=name,p=d[j,j].real,Q=-2*d[j,0].imag,X=2*d[j,0].real,
                                 cos_extracted=np.sqrt(max(0.,1-d[j,j].real)),
                                 sin_extracted=np.sqrt(d[j,j].real)))
        check("primitive_"+name,"calibration",np.max(abs(d-ref)),"<",1e-12)
    cases=[(w,s,"chain") for w in HELD for s in ("uniform","slow","uneven")]
    cases.extend((w,"uniform","chain") for w in CONTROLS)
    cases.extend(("AB","uniform",m) for m in ("consistent","sign","identity"))
    for word,setting,mode in cases:
        label="/".join((word,setting,mode))
        hops,onsite,kappa=settings(len(word),setting)
        alternate,dark,mean_bal=balance(word,hops,onsite,kappa,mode)
        d,mean,tails=integrate(word,hops,onsite,kappa,mode,dark)
        for line in tails:
            history.append({"case":label,**line})
        obs=read(d)
        rho=d/obs["mass"]
        delta=np.max(abs(rho-pred[word]))
        results[word,setting,mode]={**obs,"mean":mean}
        scalar_mass,scalar_mean=scalar_benchmark(hops,onsite,kappa,mode)
        readings.append(dict(case=label,word=word,setting=setting,shortcut=mode,kappa=kappa,
                             **obs,no_click=dark,pred_Q_A=-2*pred[word][1,0].imag,
                             pred_Q_B=-2*pred[word][2,0].imag,max_state_error=delta,
                             mean_click_time=mean,balance_mean=mean_bal,
                             scalar_mass=scalar_mass,scalar_mean=scalar_mean))
        for i,a in enumerate("SAB"):
            for j,b in enumerate("SAB"):
                matrices.append(dict(case=label,row=a,col=b,timed_real=d[i,j].real,timed_imag=d[i,j].imag,
                                     balance_real=alternate[i,j].real,balance_imag=alternate[i,j].imag,
                                     predicted_cond_real=pred[word][i,j].real,predicted_cond_imag=pred[word][i,j].imag))
        check(label,"timed_matrix_vs_balance",np.max(abs(d-alternate)),"<",1e-8)
        check(label,"balance_plus_dark",abs(alternate.trace().real+dark-1),"<",1e-8)
        check(label,"timed_plus_survival",abs(obs["mass"]+tails[-1]["survival"]-1),"<",1e-8)
        check(label,"unresolved_bright_tail",abs(tails[-1]["bright_remaining"]),"<=",1e-11)
        check(label,"hermiticity",np.max(abs(d-d.conj().T)),"<",1e-9)
        check(label,"min_eigenvalue",np.linalg.eigvalsh(d).min(),">=",-1e-9)
        check(label,"collected",obs["mass"],">",.999999 if mode=="chain" else .05)
        if mode!="identity":
            check(label,"word_density",delta,"<",1e-8)
            check(label,"scalar_mass",abs(scalar_mass-obs["mass"]),"<",1e-7)
            # Scaling by max(1,mean) applies the specified absolute/relative tolerance.
            check(label,"scalar_mean_scaled",abs(scalar_mean-mean)/max(1,abs(scalar_mean)),"<",1e-7)
    for s in ("uniform","slow","uneven"):
        check(s,"positive_BA_minus_AB_QB",results["BA",s,"chain"]["Q_B"]-results["AB",s,"chain"]["Q_B"],">",.05)
    check("AB/chain","monitor_sensitivity",abs(results["AB","slow","chain"]["mean"]-
                                                results["AB","uniform","chain"]["mean"]),">",.1)
    check("AB/shortcut","consistent_minus_identity_QB",results["AB","uniform","consistent"]["Q_B"]-
          results["AB","uniform","identity"]["Q_B"],">",.05)
    for name,rows in [("calibration.csv",calibrations),("readings.csv",readings),
                      ("density.csv",matrices),("tails.csv",history),("checks.csv",checks)]:
        save(out/name,rows)
    plot(out,readings)
    print(f"{sum(r['passed'] for r in checks)}/{len(checks)} checks passed.")
    for c in checks:
        if not c["passed"]:
            print("Frozen miss",c)


def plot(out,rows):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams.update({"svg.hashsalt":"T21_event_words","svg.fonttype":"none"})
    from matplotlib import pyplot as plt
    fig,(ax,bx)=plt.subplots(1,2,figsize=(9.1,3.7),layout="constrained")
    for i,s in enumerate(("uniform","slow","uneven")):
        pts=[r for r in rows if r["word"] in HELD and r["shortcut"]=="chain" and r["setting"]==s]
        ax.scatter([r["mean_click_time"] for r in pts],[r["Q_B"] for r in pts],marker=("o","s","^")[i],
                   label=s.replace("slow","slow monitor"))
    for row in rows:
        if row["word"] in HELD and row["shortcut"]=="chain" and row["setting"]=="uniform":
            ax.axhline(row["pred_Q_B"],lw=.5,c="0.6",zorder=0)
    ax.set(xlabel="Mean terminal click time (ℏ/J)",ylabel="B signed phase (dimensionless)",
           title="Five word forecasts across transport settings")
    ax.legend(fontsize=8,frameon=False)
    loops=[r for r in rows if r["shortcut"] in ("consistent","sign","identity")]
    bx.bar(["W","−W","I"],[r["Q_B"] for r in loops],color=["#28765e","#508597","#b85c37"])
    bx.axhline(loops[0]["pred_Q_B"],ls="--",c=".2",lw=1,label="AB forecast")
    bx.set(xlabel="Gate on shortcut",ylabel="B signed phase (dimensionless)",title="One AB triangle, three shortcut operations")
    bx.legend(fontsize=8,frameon=False)
    fig.savefig(out/"T21_transport.svg",metadata={"Date":None})
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
