"""Predict from two local Ramsey counts, or independently score the blinded apparatus."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
from instrument import CASES, READINGS, build, decode, families

SIGNS = (-1, 1)
SPREAD = 0.18
LIMIT = 0.01

def write_table(path, columns, rows):
    with open(path, "w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(columns)
        for row in rows:
            w.writerow(f"{(0. if abs(v)<0.5e-9 else v):.9f}" if isinstance(v, (float, np.floating)) else v for v in row)

def fit(m1, m2):
    theta = math.acos(m1)
    c = 2*m1*m1 - 1
    return theta, (m2-c)/(1-c)

def calibration():
    with open("calibration_counts.csv") as stream:
        rows = list(csv.DictReader(stream))
    m = [2*int(r["plus_count"])/int(r["launches"])-1 for r in rows]
    s = [math.sqrt((1-v*v)/int(r["launches"])) for r,v in zip(rows,m)]
    return m, s

def through_density(n, angle, q, case):
    v, ops = build(n, angle, case)
    rho = np.outer(v, v.conj())
    r = [rho/2, rho/2]
    for i in range(n):
        new = []
        for j,sign in enumerate(SIGNS):
            incoming = (1-q)*r[j] + q*r[1-j]
            u = ops[i,sign]
            new.append(u@incoming@u.conj().T)
        r = new
    return r[0]+r[1]

def forecast(n, m, case, habit):
    angle, q = fit(*m)
    if habit == "mixed":
        return decode((through_density(n, angle, q-SPREAD, case) +
                       through_density(n, angle, q+SPREAD, case))/2, n, case)
    return decode(through_density(n, angle, q, case), n, case)

def predict():
    m, s = calibration()
    angle, q = fit(*m)
    outputs = []
    for n,case in CASES:
        base = forecast(n, m, case, "uniform")
        alt = forecast(n, m, case, "mixed")
        derivatives = []
        for j in range(2):
            hi,lo=list(m),list(m)
            hi[j] += s[j]
            lo[j] -= s[j]
            a,b=forecast(n,hi,case,"uniform"),forecast(n,lo,case,"uniform")
            derivatives.append({k:(a[k]-b[k])/2 for k in base})
        for key,z in base.items():
            # RMS linearized displacement in the complex plane for independent shot counts.
            uncertainty = math.hypot(abs(derivatives[0][key]),abs(derivatives[1][key]))
            outputs.append((n,case,key,z.real,z.imag,alt[key].real,alt[key].imag,uncertainty))
    write_table("predictions.csv", ["contacts","setting","reading","uniform_re","uniform_im","mixed_re","mixed_im","calibration_1se"], outputs)
    write_table("calibration_fit.csv",["theta_rad","flip_probability","contrast1","contrast2","se1","se2"],[(angle,q,*m,*s)])

def enumerate_states(n, angle, q, case):
    # Trees of state vectors. No density-matrix Markov recursion enters this evaluator.
    v, ops = build(n,angle,case)
    leaves=defaultdict(list)
    def visit(i, sign, k, state):
        if i == n:
            leaves[sign,k].append(state)
            return
        for nxt in SIGNS:
            visit(i+1,nxt,k+int(nxt!=sign),ops[i,nxt]@state)
    for sign in SIGNS:
        visit(1,sign,0,ops[0,sign]@v)
    bins = {}
    for (sign,k),states in leaves.items():
        weight=.5*q**k*(1-q)**(n-1-k)
        mat=np.stack(states)
        bins[sign,k]=(len(states)*weight, weight*mat.T@mat.conj())
    return bins

def generate_held():
    # Only score reads this hidden benchmark; forecast accepts local calibration counts alone.
    params=json.loads(Path("held-source.json").read_text())
    angle=params["theta_rad"]
    q=params["q"]
    summary, raw=[],[]
    for n,case in CASES:
        for family in families(case):
            fractions = [(1.,q)] if family=="uniform" else [(.5,q-SPREAD),(.5,q+SPREAD)]
            total=None
            for fraction,rate in fractions:
                bins=enumerate_states(n,angle,rate,case)
                for (sign,k),(mass,rho) in sorted(bins.items()):
                    scaled=fraction*rho
                    total=scaled.copy() if total is None else total+scaled
                    for (i,j),val in np.ndenumerate(scaled):
                        if i<=j:
                            raw.append((n,case,family,rate,sign,k,i,j,fraction*mass,val.real,val.imag))
            readings=decode(total,n,case)
            dp=sum(f*through_density(n,angle,rate,case) for f,rate in fractions)
            closure=float(np.max(np.abs(dp-total)))
            assert closure < 5e-11,closure
            for name,val in readings.items():
                summary.append((n,case,family,name,val.real,val.imag,closure))
    write_table("raw_moments.csv", ["contacts","setting","source","component_q","last_sign","flips","row","col","bin_mass","moment_re","moment_im"],raw)
    write_table("observations.csv", ["contacts","setting","source","reading","actual_re","actual_im","matrix_residual"],summary)

def score():
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    matplotlib.rcParams.update({"svg.hashsalt":"b36-physics-calibration","font.size":10,"svg.fonttype":"none"})
    with open("predictions.csv") as f:
        pred={(r["contacts"],r["setting"],r["reading"]):r for r in csv.DictReader(f)}
    rows=[]
    with open("observations.csv") as f:
        for r in csv.DictReader(f):
            p=pred[r["contacts"],r["setting"],r["reading"]]
            z=complex(float(r["actual_re"]),float(r["actual_im"]))
            errors=[abs(z-complex(float(p[h+"_re"]),float(p[h+"_im"]))) for h in ("uniform","mixed")]
            rows.append((int(r["contacts"]),r["setting"],r["source"],r["reading"],*errors,*(int(e<=LIMIT) for e in errors)))
    write_table("scores.csv",["contacts","setting","source","reading","uniform_error","mixed_error","uniform_pass","mixed_pass"],rows)
    groups=sorted({(r[1],r[2]) for r in rows})
    fig,ax=plt.subplots(figsize=(7.2,3.65))
    for setting,source in groups:
        ns=sorted({r[0] for r in rows if r[1:3]==(setting,source)})
        for col,style,label in [(4,"o-","fixed flip rate"),(5,"s--","mixture")]:
            ys=[max(r[col] for r in rows if r[:3]==(n,setting,source)) for n in ns]
            ax.plot(ns,np.maximum(ys,1e-8),style,label=f"{setting}, {source} source, {label}",markersize=4)
    ax.axhline(LIMIT,color="#444",linewidth=1.,linestyle=":",label="0.01 criterion")
    ax.set(xlabel="Number of local contacts",ylabel="Largest readout error",yscale="log")
    ax.set_xticks(sorted({r[0] for r in rows}))
    ax.legend(fontsize=7,frameon=False,loc="best")
    ax.grid(axis="y",which="major",alpha=.2)
    fig.tight_layout()
    fig.savefig("figure.svg",metadata={"Date":None})
    plt.close(fig)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("phase",choices=["predict","held"])
    phase=parser.parse_args().phase
    if phase=="predict":
        predict()
    else:
        generate_held()
        score()
