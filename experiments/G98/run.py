"""Advance nearest-neighbor source-free curls and score sealed spectral predictions."""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from predict import write

HERE=Path(__file__).resolve().parent


def rows(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def dx(v,axis):
    return np.roll(v,-1,axis=axis)-v


def back(v,axis):
    return v-np.roll(v,1,axis=axis)


def advance(B,Ex,Ey,lam):
    new_B=B-lam*(dx(Ey,0)-dx(Ex,1))
    return new_B,Ex+lam*back(new_B,1),Ey-lam*back(new_B,0)


def init(c,kind):
    s=(c["N"],c["N"])
    b,ex,ey=(np.zeros(s) for _ in range(3))
    b[c["source_x"],c["source_y"]]={"blank":0,"plus":1,"minus":-1,"defect":1}[kind]
    if kind=="defect":
        scalar=np.zeros(s)
        scalar[c["gradient_x"],c["gradient_y"]]=c["gradient_amplitude"]
        ex,ey=dx(scalar,0)/c["h"],dx(scalar,1)/c["h"]
    return b,ex,ey


def main(out,reference):
    out.mkdir(parents=True, exist_ok=True)
    c=json.loads((HERE/"inputs.json").read_text())
    pred={(r["case"],int(r["n"]),int(r["x"]),int(r["y"])):r for r in rows(reference/"forecast.csv")}
    edgepred={r["sample"]:r for r in rows(reference/"edge_forecast.csv")}
    cal=rows(reference/"calibration.csv")[0]
    offset,gain=map(float,(cal["fit_offset"],cal["fit_gain"]))
    obs,diag,checks,points,samples,dispersion=[],[],[],[],[],[]
    def check(key,stat,v,rel,limit):
        ok=(v<limit if rel=="lt" else v>limit)
        checks.append(dict(case=key,statistic=stat,value=float(v),relation=rel,limit=limit,**{"pass":int(ok)}))
    plus_states=[]
    for kind in ("blank","plus","minus","defect"):
        b,ex,ey=init(c,kind)
        b0,ex0,ey0=b.copy(),ex.copy(),ey.copy()
        div0=(back(ex,0)+back(ey,1))/c["h"]
        maxerr=0.; maxdiv=0.; drift=0.; static_miss=0.; isoerror=0.
        for n in range(c["steps"]+1):
            nextb,nextex,nextey=advance(b,ex,ey,c["courant"])
            div=(back(ex,0)+back(ey,1))/c["h"]
            hst=c["h"]**2/2*np.sum(ex*ex+ey*ey+b*nextb)
            hnaive=c["h"]**2/2*np.sum(ex*ex+ey*ey+b*b)
            if n==0:
                h0=hst
            maxdiv=max(maxdiv,np.max(np.abs(div-div0)))
            drift=max(drift,abs(hst-h0))
            if kind=="plus":
                plus_states.append((b.copy(),ex.copy(),ey.copy()))
            if kind=="defect":
                pb,px,py=plus_states[n]
                isoerror=max(isoerror,np.max(abs(b-pb)),np.max(abs(ex-px-ex0)),np.max(abs(ey-py-ey0)))
            diag.append(dict(case=kind,n=n,staggered_energy=hst,naive_energy=hnaive,
                             max_divergence=np.max(abs(div)),max_gauss_change=np.max(abs(div-div0))))
            for x,y in c["holdout_probes"]:
                v=pred[kind,n,x,y]
                measured=(b[x,y],ex[x,y],ey[x,y])
                err=max(abs(value-float(v[col])) for col,value in zip(("B","Ex","Ey"),measured))
                maxerr=max(maxerr,err)
                static_miss=max(static_miss,abs(b0[x,y]-b[x,y]))
                obs.append(dict(case=kind,n=n,x=x,y=y,B=measured[0],Ex=measured[1],Ey=measured[2],
                                max_vector_error=err,static_B=b0[x,y]))
            for label,run,front,x,y in c["samples"]:
                if (run,front)!=(kind,n):
                    continue
                # The raw pickup is generated from the instrument law, then inverted using its separate bench.
                raw=.125+1.25*(c["h"]**2*b[x,y])
                vals=dict(flux=(raw-offset)/gain,E_bottom=ex[x,y],E_right=ey[x+1,y],E_top=ex[x,y+1],E_left=ey[x,y],
                          flux_next=nextb[x,y]*c["h"]**2)
                expected=edgepred[label]
                residual=vals["flux_next"]-vals["flux"]+c["h"]**2*c["courant"]*(vals["E_bottom"]+vals["E_right"]-vals["E_top"]-vals["E_left"])
                samples.append(dict(sample=label,case=kind,n=n,x=x,y=y,raw_pickup=raw,**vals,
                                    h=c["h"],dt=c["h"]*c["courant"]/c["c"],faraday_residual=residual))
                check(label,"spectral_edge_and_flux",max(abs(v-float(expected[k])) for k,v in vals.items()),"lt",2e-12)
                check(label,"faraday",abs(residual),"lt",2e-12)
                target={"pos_neighbor":.25,"neg_neighbor":-.25,"pos_center_late":-.75,"neg_center_late":.75,"outside":0.}[label]
                check(label,"bench_corrected_flux",abs(vals["flux"]-target),"lt",1e-12)
            b,ex,ey=nextb,nextex,nextey
        check(kind,"all_probe_components_vs_modes",maxerr,"lt",2e-12)
        check(kind,"energy_drift",drift,"lt",2e-12)
        check(kind,"change_in_discrete_Gauss",maxdiv,"lt",2e-12)
        if kind!="defect":
            check(kind,"absolute_vacuum_Gauss",max(r["max_divergence"] for r in diag if r["case"]==kind),"lt",2e-12)
        else:
            check(kind,"defect_peak",abs(np.max(abs(div0))-.5),"lt",2e-12)
            check(kind,"transverse_signal_and_static_gradient",isoerror,"lt",2e-12)
            check(kind,"auto_cleaning_rival_miss",np.max(abs(div)),"gt",.1)
        if kind=="plus":
            check(kind,"frozen_B_rival_miss",static_miss,"gt",.2)
            for n in (0,3,8,16):
                for i in range(c["N"]):
                    points.append(dict(n=n,x=i,y=c["source_y"],B=plus_states[n][0][i,c["source_y"]]))
    ratios=[]
    dp={int(r["N"]):r for r in rows(reference/"dispersion_forecast.csv")}
    for size in c["refinement_N"]:
        p,q=c["refinement_mode"]
        ix,iy=np.indices((size,size))
        mode=np.cos(2*np.pi*(p*ix+q*iy)/size)
        b,ex,ey=mode.copy(),np.zeros_like(mode),np.zeros_like(mode)
        amp=[]
        for n in range(3):
            amp.append(float(np.sum(mode*b)/np.sum(mode*mode)))
            b,ex,ey=advance(b,ex,ey,c["courant"])
        omega=np.arccos((amp[2]+amp[0])/(2*amp[1]))
        dt=c["courant"]*c["refinement_width"]/(size*c["c"])
        denominator=dt*c["c"]*2*np.pi*np.hypot(p,q)/c["refinement_width"]
        ratio=omega/denominator
        expected=float(dp[size]["phase_speed_ratio"])
        ratios.append(ratio)
        dispersion.append(dict(N=size,projected_B0=amp[0],projected_B1=amp[1],projected_B2=amp[2],
                               omega_per_front=omega,phase_speed_over_c=ratio,continuum_error=abs(1-ratio)))
        check(str(size),"dispersion",abs(ratio-expected),"lt",1e-12)
    for (size,lo,hi) in zip(c["refinement_N"][1:],ratios,ratios[1:]):
        check(str(size),"continuum_error_improvement",abs((1-lo)/(1-hi)),"gt",3.)
    order={label:i for i,(label,*_) in enumerate(c["samples"])}
    samples.sort(key=lambda r:order[r["sample"]])
    for name,data in (("observations.csv",obs),("diagnostics.csv",diag),("field_samples.csv",samples),
                      ("dispersion.csv",dispersion),("profiles.csv",points),("checks.csv",checks)):
        write(out,name,data)
    plt.rcParams["svg.hashsalt"]="G98"
    fig,(ax,ax2)=plt.subplots(1,2,figsize=(9,3.3),layout="constrained")
    for n in (0,3,8,16):
        ax.plot(range(c["N"]),[r["B"] for r in points if r["n"]==n],label=f"n={n}",lw=1.5)
    ax.set(xlabel="Cell x at row y=8",ylabel="Signed B (normalized)",title="A local magnetic preparation")
    ax.legend(fontsize=8)
    ax2.plot(c["refinement_N"],ratios,"o-",color="#156d80")
    ax2.axhline(1,color="#ac623c",ls="--")
    ax2.set(xticks=c["refinement_N"],xlabel="Cells per side",ylabel="Discrete phase speed / supplied c",
            title="Fixed physical oblique wavelength",ylim=(.94,1.01))
    fig.savefig(out/"figure.svg",metadata={"Date":None})
    plt.close(fig)
    total=sum(r["pass"] for r in checks)
    print(f"{total}/{len(checks)} checks passed")
    if total!=len(checks):
        print([r for r in checks if not r["pass"]])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--reference",type=Path,default=HERE)
    a=p.parse_args()
    main(a.out,a.reference)
