"""Algebraic Laplace-domain precursor of a finite two-clock exchange."""
import argparse,json
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
D=json.loads((HERE/"design.json").read_text())
C=json.loads((HERE/"calibration.json").read_text())


def invert(p):
    ka,kb,s=-np.log(p[:3])
    return {"ka":ka,"kb":kb,"stop":s,"g":np.arcsin(np.sqrt(p[3]))/.4,
            "delta":np.arcsin(2*p[4]-1)/.2,"mid":-np.log(2*p[5]-1)/.25-ka/2,
            "strong":-np.log(2*p[6]-1)/.025-ka/2,"carrier":D["nominal"]["carrier"]}


def outcome(c,v,blind=False,lock_hop=False):
    g=v["g"]*c["g_factor"]
    delta=c["detune"]*v["delta"]
    gm=0. if blind or c["gamma"]=="off" else v[c["gamma"]]
    s,a,b,e=[v[k] for k in ("stop","ka","kb","carrier")]
    base_gate=s
    s*=c.get("stop_factor",1)
    width=s+(a+b)/2+gm
    hop_width=base_gate+(a+b)/2+gm if lock_hop else width
    r=2*g*g*hop_width/(hop_width*hop_width+delta*delta)
    den=(s+a)*(s+b)+r*(2*s+a+b)
    # Integrated excited populations and Re rho_AB until an independent exponential stop.
    ia,ib=r/den,(s+a+r)/den
    ix=-g*delta*(ib-ia)/(width*width+delta*delta)
    cells=[s*ia,s*ib,a*ia,b*ib]
    qedA=a*((e+delta)*ia+g*ix)
    qedB=b*(e*ib+g*ix)
    w=-2*gm*g*ix
    finalE=s*((e+delta)*ia+e*ib+2*g*ix)
    return {"fate_A_B_escapeA_escapeB":list(map(float,cells)),"measurement_work_in":float(w),
            "reservoirA_energy_out":float(qedA),"reservoirB_energy_out":float(qedB),
            "stored_terminal_energy":float(finalE),"average_stopped_real_coherence":float(s*ix),
            "total_energy_residual":float(finalE+qedA+qedB-e-w)}


def summary():
    p=np.array(list(C["counts"].values()))/C["n_each"]
    rates=invert(p)
    cases={k:{"candidate":outcome(c,rates),"monitor_blind":outcome(c,rates,True),
              "classical_hop_at_reference_gate":outcome(c,rates,lock_hop=True)["fate_A_B_escapeA_escapeB"],
              "nominal":outcome(c,D["nominal"])} for k,c in D["cases"].items()}
    def vector(pp):
        model=invert(pp)
        out=[]
        for c in D["cases"].values():
            row=outcome(c,model)
            out.extend(row["fate_A_B_escapeA_escapeB"]+[row["measurement_work_in"]])
        return np.asarray(out)
    j=np.column_stack([(vector(p+e*1e-6)-vector(p-e*1e-6))/2e-6 for e in np.eye(len(p))])
    cov=(j*(p*(1-p)/C["n_each"]))@j.T
    for i,(name,rec) in enumerate(cases.items()):
        cell=np.array(rec["candidate"]["fate_A_B_escapeA_escapeB"])
        cov[i*5:i*5+4,i*5:i*5+4]+=(np.diag(cell)-np.outer(cell,cell))/D['issued_per_case']
        setting=D["cases"][name]
        gm=0 if setting["gamma"]=="off" else rates[setting["gamma"]]
        scale=gm*rates["g"]*setting["g_factor"]/(rates["stop"]*setting.get("stop_factor",1))
        x=rec["candidate"]["average_stopped_real_coherence"]
        cov[i*5+4,i*5+4]+=scale**2*(cell[:2].sum()-4*x*x)/D["tomography_per_case"]
    return {"rates":rates,"cases":cases,"covariance_order":"one five-element block per design case, A,B,escapeA,escapeB,work inferred by a separate coherence cohort",
            "shared_predictive_covariance":cov.tolist()}


if __name__=="__main__":
    pp=argparse.ArgumentParser()
    pp.add_argument("--out",type=Path,required=True)
    pp.parse_args().out.write_text(json.dumps(summary(),indent=2,allow_nan=False)+"\n")
