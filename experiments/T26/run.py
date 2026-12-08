"""T26 finite Larmor fringe vs one duration and fixed positive duration laws."""
import argparse
import csv
import os
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import sys
sys.dont_write_bytecode=True

import numpy as np
from scipy.linalg import expm
from scattering import infinitesimal,measure

CASES={
    "C0":(np.pi/2,[0],[1]),
    "C1":(np.pi/2,[0,0,0],[0,1,0]),
    "C2":(np.pi/2,[0,1,0],[0,1,0]),
    "C3":(3*np.pi/4,[0,0,.4],[0,1,0]),
    "C4":(2*np.pi/5,[.65,-.3,.9],[1,1,1]),
    "C5":(np.pi/2,[0,1,0],[0,0,0]),
}
HARMONICS=(.25,.5,1.,2.,4.,8.)
MAGNITUDES=(0.,.0001,.0002,.25,.5,1.,2.,4.,8.,16.)
HARDWARE={"A":2/3,"B":-5/3}
DARK=1e-14


def save(path,items):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,items[0],lineterminator="\n");w.writeheader()
        for row in items:
            w.writerow({k:format(v,".16g") if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def rest():
    rows,fit=[],{}
    for probe,gamma in HARDWARE.items():
        sample=[]
        for u in (0.,.25,.5):
            psi=expm(-1j*u*np.diag([gamma/2,-gamma/2]))@np.array([1.,1.])/np.sqrt(2)
            sample.append((u,2*psi[0]*psi[1].conj()))
        fit[probe]=-np.angle(sample[1][1])/sample[1][0]
        for u,f in sample:
            expect=np.exp(-1j*u*fit[probe])
            rows.append(dict(probe=probe,u=u,F_re=f.real,F_im=f.imag,rate=fit[probe],
                             prediction_error=abs(f-expect)))
    return rows,fit


def unit(tau,g):
    return np.exp(-1j*g*tau) if tau is not None else None


def test_matrix(f1,f2):
    m=np.array([[1,f1.conjugate(),f2.conjugate()],[f1,1,f1.conjugate()],[f2,f1,1]],complex)
    return np.linalg.eigvalsh(m)[0],np.linalg.det(m).real


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    calibration,rates=rest()
    checks,readings,ports,witnesses,weak,amps=[],[],[],[],[],[]
    results={}
    def check(case,test,x,op,limit):
        valid={"<":np.less,">":np.greater,">=":np.greater_equal}[op](x,limit)
        checks.append(dict(case=case,test=test,value=x,relation=op,limit=limit,passed=int(valid)))
    for probe,gamma in HARDWARE.items():
        check(probe,"rest_rate_recovery",abs(rates[probe]-gamma),"<",1e-11)
    check("rest","heldout",max(r["prediction_error"] for r in calibration if r["u"]!=.25),"<",1e-11)
    for case,(k,onsite,zone) in CASES.items():
        v,p=np.array(onsite),np.array(zone)
        p0,port_tau,dwell=infinitesimal(k,v,p)
        weak.append(dict(case=case,k=k,onsite=" ".join(map(str,onsite)),region=" ".join(map(str,zone)),
                         tau_pooled=dwell,P_T_0=p0[0],P_R_0=p0[1],tau_T=port_tau[0],tau_R=port_tau[1]))
        for probe in "AB":
            gamma=HARDWARE[probe]
            positive_orientation=rates[probe]>0
            aggregate={"amplitudes_vs_recurrence":0.,"unitarity":0.,"raw_pooling":0.,
                       "spin_density_positivity":0.,"sign_reversal":0.,"analytic_clean":0.}
            for q in sorted(set((*MAGNITUDES,abs(gamma)))):
                dial=q/abs(rates[probe])
                actual=dial*gamma
                obs=measure(k,v,p,actual)
                reverse=measure(k,v,p,-actual)
                m,fr,f=obs["mass"],obs["raw"],obs["pooled"]
                ap,am=obs["plus"],obs["minus"]
                tag=dict(case=case,probe=probe,abs_g=q,dial=dial,g=actual)
                est=unit(dwell,actual)
                oriented=f if positive_orientation else f.conjugate()
                cached={"pooled":oriented}
                readrow=dict(**tag,tau_0=dwell,F_re=f.real,F_im=f.imag,visibility=abs(f),
                             rest_law_re=est.real,rest_law_im=est.imag,
                             rest_law_error=abs(est-f),slope=(-f.imag/actual if q else None),
                             P_T=m[0],P_R=m[1],delta_P_T=m[0]-p0[0])
                readings.append(readrow)
                aggregate["amplitudes_vs_recurrence"]=max(aggregate["amplitudes_vs_recurrence"],
                    np.max(abs(obs["independent"]-np.array([ap,am]))))
                aggregate["unitarity"]=max(aggregate["unitarity"],abs(np.vdot(ap,ap).real-1),
                                           abs(np.vdot(am,am).real-1),abs(m.sum()-1))
                aggregate["sign_reversal"]=max(aggregate["sign_reversal"],abs(f-reverse["pooled"].conjugate()),
                                               np.max(abs(fr-reverse["raw"].conj())))
                pooled_nm=0j
                for j,c in enumerate(("T","R")):
                    bright=m[j]>DARK
                    cond=fr[j]/m[j] if bright else None
                    z=obs["longitudinal"][j]/m[j] if bright else None
                    estimate=unit(port_tau[j],actual)
                    oriented_cond=(cond if positive_orientation else cond.conjugate()) if bright else None
                    cached[c]=oriented_cond
                    if bright:
                        pooled_nm+=m[j]*cond
                        # Eigenvalues of a qubit density are (1±|Bloch vector|)/2.
                        aggregate["spin_density_positivity"]=max(aggregate["spin_density_positivity"],
                            (np.sqrt(abs(cond)**2+z**2)-1)/2)
                    ports.append(dict(**tag,port=c,probability=m[j],raw_re=fr[j].real,raw_im=fr[j].imag,
                                      baseline_bright=int(p0[j]>DARK),defined=int(bright),
                                      F_re=(cond.real if bright else None),F_im=(cond.imag if bright else None),
                                      visibility=(abs(cond) if bright else None),longitudinal=z,
                                      port_tau=port_tau[j],rest_law_re=(estimate.real if estimate is not None else None),
                                      rest_law_im=(estimate.imag if estimate is not None else None)))
                    amps.append(dict(**tag,port=c,plus_re=ap[j].real,plus_im=ap[j].imag,minus_re=am[j].real,
                                     minus_im=am[j].imag,rec_plus_re=obs["independent"][0,j].real,
                                     rec_plus_im=obs["independent"][0,j].imag,
                                     rec_minus_re=obs["independent"][1,j].real,
                                     rec_minus_im=obs["independent"][1,j].imag))
                aggregate["raw_pooling"]=max(aggregate["raw_pooling"],abs(f-pooled_nm))
                aggregate["spin_density_positivity"]=max(aggregate["spin_density_positivity"],
                    (np.sqrt(abs(f)**2+obs["longitudinal"].sum()**2)-1)/2)
                if case in ("C0","C1"):
                    x=q/4; clean=(1-x*x)/(1+1j*x)**2; ft=(1-1j*x)/(1+1j*x)
                    aggregate["analytic_clean"]=max(aggregate["analytic_clean"],abs(oriented-clean),
                                                    abs(cached["T"]-ft),abs(m[0]-1/(1+x*x)))
                results[case,probe,q]=cached
                if q==.0001:
                    check(case+"/"+probe,"weak_slope_vs_dwell",abs(-f.imag/actual-dwell),"<",1e-6)
                if q==8 and case=="C0":
                    check(case+"/"+probe,"single_duration_failure",abs(est-f),">",.1)
                    check(case+"/"+probe,"visibility_loss",1-abs(f),">",.1)
            for name,value in aggregate.items():
                if name=="analytic_clean" and case not in ("C0","C1"):
                    continue
                check(case+"/"+probe,name,value,"<",1e-10 if name in ("analytic_clean","unitarity") else 1e-9)
            for q in HARMONICS:
                for pos,c in enumerate(("pooled","T","R")):
                    f=results[case,probe,q][c]
                    h=results[case,probe,2*q][c]
                    defined=(pos==0 or p0[pos-1]>DARK) and f is not None and h is not None
                    eig,det=test_matrix(f,h) if defined else (None,None)
                    witnesses.append(dict(case=case,probe=probe,q=q,ensemble=c,defined=int(defined),
                        F1_re=f.real if f is not None else None,F1_im=f.imag if f is not None else None,
                        F2_re=h.real if h is not None else None,F2_im=h.imag if h is not None else None,
                        min_eigenvalue=eig,determinant=det))
                    if case=="C0" and q==8:
                        if c!="R":
                            check(case+"/"+probe,c+"_Toeplitz_primary",eig,"<",-.02 if pos==0 else 0.)
                        else:
                            check(case+"/"+probe,"R_null_witness",int(defined),"<",.5)
                    if case=="C5" and defined:
                        check(case+"/"+probe,f"empty_{q:g}_{c}_PSD",eig,">=",-1e-10)
                        check(case+"/"+probe,f"empty_{q:g}_{c}_F",max(abs(f-1),abs(h-1)),"<",1e-10)
        # Orient B's negative physical rate before comparing species at matched |g|.
        max_species=0.
        for q in MAGNITUDES:
            for c in ("pooled","T","R"):
                a=results[case,"A",q][c];b=results[case,"B",q][c]
                assert (a is None)==(b is None)
                if a is not None:
                    max_species=max(max_species,abs(a-b))
        check(case,"two_oriented_species",max_species,"<",1e-9)
    for name,items in [("calibration.csv",calibration),("readings.csv",readings),("ports.csv",ports),
                       ("amplitudes.csv",amps),("weak_benchmarks.csv",weak),
                       ("positivity.csv",witnesses),("checks.csv",checks)]:
        save(out/name,items)
    figure(out,readings,witnesses)
    print(f"{sum(r['passed'] for r in checks)}/{len(checks)} checks passed.")
    for row in checks:
        if not row["passed"]: print("Frozen miss:",row)


def figure(out,readings,witnesses):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams.update({"svg.hashsalt":"T26_positive_duration","svg.fonttype":"none"})
    from matplotlib import pyplot as plt
    fig,(left,right)=plt.subplots(1,2,figsize=(9.5,3.85),layout="constrained")
    grid=np.linspace(0,16,257);x=grid/4; f=(1-x*x)/(1+1j*x)**2
    left.plot(grid,f.real,color="#245e72",label="Pooled Re F")
    left.plot(grid,f.imag,color="#a44928",label="Pooled Im F")
    left.plot(grid,abs(f),"--",color="#444",label="Pooled visibility")
    left.set(xlabel="Coupling g (J)",ylabel="Complex fringe component",title="One clean site")
    left.legend(frameon=False,fontsize=8)
    for c,mark,color in (("pooled","o","#245e72"),("T","s","#a44928")):
        rows=[r for r in witnesses if r["case"]=="C0" and r["probe"]=="A" and r["ensemble"]==c]
        right.plot([r["q"] for r in rows],[r["min_eigenvalue"] for r in rows],
                   marker=mark,color=color,label=c)
    right.axhline(0,color=".4",ls="--",lw=1)
    right.set(xscale="log",xticks=HARMONICS,xticklabels=[f"{q:g}" for q in HARMONICS],
              xlabel="First harmonic q (J)",ylabel="Smallest Gram eigenvalue",title="Positive laws require λmin ≥ 0")
    right.legend(frameon=False,fontsize=8)
    fig.savefig(out/"T26_fringe.svg",metadata={"Date":None})
    plt.close(fig)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
