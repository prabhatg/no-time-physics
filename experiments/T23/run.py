"""Independent finite device with outgoing lead boundary conditions + real-space checks."""
import argparse,os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import HERE,K0,ROUTES,PACKETS,entries,readout,rows,spectrum,write
from realtime import propagate


def device(word,k):
    # E I-H with external outgoing self-energies and an incoming source at x=0.
    n=len(word)
    H=np.zeros((3*n,3*n),complex)
    for x,site in enumerate(word):
        if x:
            sl=slice(3*x,3*x+3); before=slice(3*x-3,3*x)
            H[sl,before]=H[before,sl]=-np.eye(3)
        if site in ("A","B"):
            index,g=(1,2/3) if site=="A" else (2,1.)
            H[3*x,3*x+index]=H[3*x+index,3*x]=g
    M=-2*np.cos(k)*np.eye(3*n)-H
    for x in (0,n-1):
        M[3*x:3*x+3,3*x:3*x+3]+=np.exp(1j*k)*np.eye(3)
    rhs=np.zeros(3*n,complex); rhs[0]=2j*np.sin(k)
    psi=np.linalg.solve(M,rhs)
    refl=psi[:3].copy(); refl[0]-=1
    return {"R":refl,"T":psi[-3:]*np.exp(-1j*k*(n-1))}


def unpack(path,rule):
    mats={}
    for r in rows(path):
        key=(r["packet"],r["route"],r["port"],r["rule"] if rule else "coarse")
        if key not in mats:
            mats[key]=np.zeros((3,3),complex)
        mats[key][int(r["i"]),int(r["j"])]=complex(float(r["re"]),float(r["im"]))
    return mats


def main(out,ref):
    out.mkdir(parents=True,exist_ok=True)
    pred=unpack(ref/"predicted_density.csv",True)
    coarse=unpack(ref/"coarse_density.csv",False)
    checks,global_data,global_summary,errors,replay_raw,replay_stats=[],[],[],[],[],[]
    exact={}
    def check(case,test,value,rel,target):
        passed=value<target if rel=="lt" else value>target
        checks.append(dict(case=case,test=test,value=value,relation=rel,threshold=target,passed=int(passed)))
    check("isolated","max_validation_error",max(float(r["error"]) for r in rows(ref/"isolated_calibration.csv") if r["role"]=="validation"),"lt",1e-10)
    for band,width in PACKETS.items():
        roots,weights=roots_legendre(384)
        ks=K0+roots*width
        weights=weights*spectrum(ks,width)**2
        weights/=weights.sum()
        for label,word in ROUTES.items():
            case=band+"_"+label
            scatter=[device(word,k) for k in ks]
            modes={}
            for port in ("T","R"):
                amps=np.stack([v[port] for v in scatter])
                d=np.einsum("k,ka,kb->ab",weights,amps,amps.conj())
                modes[port]=d
                key=(band,label,port)
                exact[key]=d
                p=pred[*key,"inclusive"]
                c=pred[*key,"center"]; m=pred[*key,"projected"]
                obs=readout(d); loc=readout(p)
                global_data.extend(entries(d,packet=band,route=label,port=port))
                global_summary.append(dict(packet=band,route=label,port=port,**obs))
                err=np.max(abs(p-d)); center=np.max(abs(c-d)); projected=np.max(abs(m-d))
                errors.append(dict(packet=band,route=label,port=port,raw_entry_error=err,center_raw_error=center,
                                   projected_raw_error=projected,center_mass_error=c.trace().real-obs["mass"],
                                   projected_mass_error=m.trace().real-obs["mass"]))
                check(case+port,"global_vs_local",err,"lt",1e-8)
                check(case+port,"refinement",np.max(abs(p-coarse[*key,"coarse"])),"lt",1e-8)
                check(case+port,"min_raw_eigenvalue",np.linalg.eigvalsh(d).min(),"gt",-1e-9)
                if obs["mass"]>1e-12:
                    check(case+port,"conditional_Q_error",max(abs(loc[t]-obs[t]) for t in ("Q_A","Q_B")),"lt",1e-7)
                if label=="adjacent" and band=="narrow":
                    check(case+port,"narrow_center_raw_error",center,"lt",.01)
                if label=="single_A" and obs["mass"]>1e-12:
                    check(case+port,"B_zero",max(abs(obs[t]) for t in ("Q_B","X_B","p_B")),"lt",1e-9)
            check(case,"total_mass_error",abs(sum(d.trace().real for d in modes.values())-1),"lt",1e-9)
            if label=="blank":
                check(case,"blank_control",max(abs(modes["T"]-np.diag([1,0,0])).max(),abs(modes["R"]).max()),"lt",1e-9)
    holdout=("adjacent","separated","repeated")
    check("broad","center_miss",max(e["center_raw_error"] for e in errors if e["packet"]=="broad" and e["route"] in holdout),"gt",.02)
    losses={r:1-sum(pred["broad",r,p,"projected"].trace().real for p in ("T","R")) for r in holdout}
    check("broad","coherent_omitted_mass",max(losses.values()),"gt",.02)
    check("broad_repeated","mixed_output",max(1-readout(exact["broad","repeated",p])["purity"] for p in ("T","R")),"gt",.02)
    for band,width in PACKETS.items():
        finite={}
        for n in (4096,8192):
            for t in (768,1024):
                mats,stat=propagate(n,ROUTES["repeated"],width,t)
                finite[n,t]=mats
                test=f"{band}_{n}_{t}"
                err=max(np.max(abs(mats[p]-exact[band,"repeated",p])) for p in ("R","T"))
                replay_stats.append(dict(packet=band,**stat,global_max_entry_error=err))
                for p,d in mats.items():
                    replay_raw.extend(entries(d,packet=band,N=n,time=t,port=p))
                check(test,"unitarity",abs(stat["norm"]-1),"lt",1e-9)
                if n==8192 and t==1024:
                    check(test,"global_packet_agreement",err,"lt",3e-4)
                    check(test,"middle_contamination",stat["middle"],"lt",.001)
                    if band=="broad":
                        extended,_=propagate(n,ROUTES["repeated"],width,t,extra=64)
                        check(test,"extra_64_polynomial_terms",max(np.max(abs(mats[p]-extended[p])) for p in ("R","T")),"lt",1e-9)
        check(band,"box_refinement",max(np.max(abs(finite[4096,1024][p]-finite[8192,1024][p])) for p in ("T","R")),"lt",3e-4)
    for fname,records in (("benchmark_density",global_data),("benchmark_readings",global_summary),("rule_errors",errors),
            ("realspace_density",replay_raw),("realspace_convergence",replay_stats),("checks",checks)):
        write(out,fname+".csv",records)
    plt.rcParams["svg.hashsalt"]="T23"
    fig,(ax,bx)=plt.subplots(1,2,figsize=(8.8,3.4),layout="constrained")
    for i,label in enumerate(("center","inclusive","projected")):
        ax.bar(np.arange(2)+(i-1)*.23,[pred[b,"repeated","T",label].trace().real for b in PACKETS],.23,
            color=("#be6542","#177c80","#777") [i],label=label)
    ax.set(xticks=(0,1),xticklabels=("Narrow","Broad"),ylabel="Transmission probability",title="Repeated contacts")
    ax.legend(fontsize=8)
    x=np.arange(2);w=.32
    for i,p in enumerate(("T","R")):
        bx.bar(x+(i-.5)*w,[readout(exact[b,"repeated",p])["Q_B"] for b in PACKETS],w,
               color=("#177c80","#be6542")[i],label="Transmitted" if p=="T" else "Reflected")
    bx.set(xticks=(0,1),xticklabels=("Narrow","Broad"),ylabel="Conditional signed B phase",title="Inclusive outgoing leads")
    bx.legend(fontsize=8)
    fig.savefig(out/"T23.svg",metadata={"Date":None});plt.close(fig)
    print(sum(r["passed"] for r in checks),"/",len(checks),"checks passed")
    for r in checks:
        if not r["passed"]:
            print("Frozen miss",r)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    ap.add_argument("--reference",type=Path,default=HERE)
    args=ap.parse_args()
    main(args.out,args.reference)
