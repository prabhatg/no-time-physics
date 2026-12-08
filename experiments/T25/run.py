"""Score the analytic forecasts with field reversal and finite-field extrapolation."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from transfer import input_bank,ports,read

HERE=Path(__file__).resolve().parent


def dump(path,rows):
    with path.open("w",newline="") as out:
        w=csv.DictWriter(out,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k:format(x,'.16g') if isinstance(x,(float,np.floating)) else x for k,x in r.items()})


def figure(out,summary):
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams["svg.hashsalt"]="T25"
    import matplotlib.pyplot as plt
    cases=list(dict.fromkeys(r["case"] for r in summary))
    fig,ax=plt.subplots(figsize=(8,3.9),layout='constrained')
    x=np.arange(len(cases))
    for channel,offset,color,marker in (("pooled",-.19,"#294d73","o"),
                                         ("T",0,"#19826b","s"),("R",.19,"#af5031","^")):
        mask=[r for r in summary if r["species"]=="A" and r["channel"]==channel]
        ax.scatter(x+offset,[r["weak_tau"] if r["weak_tau"] is not None else np.nan for r in mask],
                   marker=marker,s=45,color=color,label={"pooled":"Both exits","T":"Transmitted","R":"Reflected"}[channel])
    ax.axhline(0,color="#888",lw=.8)
    ax.set(xticks=x,xticklabels=cases,ylabel="Normalized weak-clock slope (ℏ/J)")
    ax.legend(frameon=False,ncol=3)
    fig.savefig(out/"T25_scattering.svg",metadata={'Date':None})
    plt.close(fig)


def run(out,lock):
    out.mkdir(parents=True,exist_ok=True)
    for line in (lock/"lock.sha256").read_text().splitlines():
        digest,file=line.split()
        if hashlib.sha256((lock/file).read_bytes()).hexdigest()!=digest:
            raise ValueError("Frozen input digest mismatch: "+file)
    with (lock/"forecast.csv").open() as f:
        ref={(r["case"],r["channel"]):r for r in csv.DictReader(f)}
    with (lock/"calibration.csv").open() as f:
        cal=list(csv.DictReader(f))
    rates={r["species"]:float(r["g_fit"]) for r in cal}
    raw,matrices,fields,summaries,tests=[],[],[],[],[]
    def test(case,label,value,op,limit):
        ok=value<limit if op=="<" else value>limit
        tests.append(dict(scope=case,test=label,value=value,relation=op,threshold=limit,passed=int(ok)))
    for c in cal:
        test(c["species"]+"/"+c["u"]+"/"+c["field"],"rest_forecast",
             abs(float(c["Q"])-float(c["Q_forecast"])),"<",1e-10)
    for case,onsite,k in input_bank():
        collected={}
        for probe,g in rates.items():
            measured={}
            for field in [0.]+[sgn/(2**j) for j in range(4,9) for sgn in (-1,1)]:
                density,pos,neg=ports(onsite,k,field,probe)
                for label,amplitudes in (("up",pos),("down",neg)):
                    test(f"{case}/{probe}/{field}/{label}","incident_flux_closure",
                         abs(sum(abs(a)**2 for a in amplitudes)-1),"<",1e-10)
                for channel in ("pooled","T","R"):
                    p,n,q,x,z=read(density[channel])
                    measured[channel,field]=(p,n,q)
                    row=dict(case=case,species=probe,channel=channel,field=field,P=p,
                             raw_Q=n,Q=q,X=x,Z=z)
                    raw.append(row)
                    matrix=density[channel]
                    for i,l in enumerate(("up","down")):
                        for j,h in enumerate(("up","down")):
                            matrices.append(dict(case=case,species=probe,field=field,channel=channel,
                                             row=l,col=h,real=matrix[i,j].real,imag=matrix[i,j].imag))
                    if q is not None and channel!="pooled":
                        test(f"{case}/{probe}/{field}/{channel}","bloch_purity",
                             abs(q*q+x*x+z*z-1),"<",1e-10)
            for channel in ("pooled","T","R"):
                target=ref[case,channel]
                p0=measured[channel,0.][0]
                dwell=float(target["dwell"])
                tau_ref=float(target['tau']) if target['tau'] else None
                test(f"{case}/{probe}/{channel}","zero_field_probability",
                     abs(p0-float(target["prob"])),"<",1e-10)
                if p0<=1e-12:
                    assert tau_ref is None
                    summaries.append(dict(case=case,species=probe,channel=channel,
                                          P0=p0,dwell=dwell,analytic_tau=None,weak_tau=None,
                                          signed_slope=None,weak_minus_dwell=None,weak_minus_analytic=None,
                                          refinement_difference=None))
                    collected[probe,channel]=(p0,None)
                    continue
                previous=None
                extrapolations=[]
                for exponent in range(4,9):
                    h=1/(2**exponent)
                    dy=(measured[channel,h][2]-measured[channel,-h][2])/(2*h)
                    tau=dy/g
                    extra=(4*tau-previous)/3 if previous is not None else None
                    fields.append(dict(case=case,species=probe,channel=channel,h=h,
                                       signed_central_slope=dy,tau_central=tau,tau_extrap=extra))
                    previous=tau
                    if extra is not None:
                        extrapolations.append(extra)
                weak=extrapolations[-1]
                shift=weak-extrapolations[-2]
                summaries.append(dict(case=case,species=probe,channel=channel,
                                      P0=p0,dwell=dwell,analytic_tau=tau_ref,weak_tau=weak,
                                      signed_slope=weak*g,weak_minus_dwell=weak-dwell,
                                      weak_minus_analytic=weak-tau_ref,refinement_difference=shift))
                collected[probe,channel]=(p0,weak)
                scope=f"{case}/{probe}/{channel}"
                test(scope,"channel_derivative_error",abs(weak-tau_ref),"<",2e-5)
                test(scope,"last_two_extrapolations",abs(shift),"<",1e-4)
                if channel=="pooled":
                    test(scope,"density_per_incident_flux",abs(weak-dwell),"<",1e-6)
            sum_tau=sum(p*tau for chan in ("T","R") for p,tau in [collected[probe,chan]] if tau is not None)
            test(f"{case}/{probe}","zero_field_weighted_rule",abs(sum_tau-collected[probe,"pooled"][1]),"<",2e-5)
            if case=="free":
                test(probe,"free_R",collected[probe,"R"][0],"<",1e-12)
                test(probe,"free_T",collected[probe,"T"][0],">",1-1e-12)
                test(probe,"free_dwell",abs(collected[probe,"pooled"][1]-.5),"<",1e-6)
            if case=="centered":
                ts=[collected[probe,c][1] for c in ("T","R","pooled")]+[dwell]
                test(probe,"centered_common_dwell",max(ts)-min(ts),"<",2e-5)
            if case=="downstream":
                tr=collected[probe,"R"][1]
                test(probe,"downstream_reflected_signed_time",tr,"<",-.1)
                test(probe,"downstream_detector_masses",min(collected[probe,c][0] for c in ("T","R")),">",.05)
                test(probe,"downstream_pooled_positive",collected[probe,"pooled"][1],">",0.)
                test(probe,"downstream_channel_split",abs(collected[probe,"T"][1]-tr),">",.25)
        for chan in ("pooled","T","R"):
            a,b=collected["A",chan][1],collected["B",chan][1]
            if a is not None:
                test(f"{case}/{chan}","two_species_agreement",abs(a-b),"<",2e-5)
    for filename,rows in (("fields.csv",raw),("density.csv",matrices),("extrapolation.csv",fields),
                          ("slopes.csv",summaries),("checks.csv",tests)):
        dump(out/filename,rows)
    figure(out,summaries)
    print(f"{sum(r['passed'] for r in tests)}/{len(tests)} checks passed")
    for r in tests:
        if not r["passed"]:
            print("Frozen miss:",r)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=HERE)
    ap.add_argument("--lock",type=Path,default=HERE)
    args=ap.parse_args()
    run(args.out,args.lock)
