"""Forecast from local data; score an exact finite evaluator in a separate command."""
import csv
import gzip
import itertools
import json
import math
import sys
from pathlib import Path
import numpy as np
import instrument as inst

def records(path):
    with open(path) as source:
        return list(csv.DictReader(source))

def write(path,columns,rows):
    with open(path,"w",newline="") as f:
        table=csv.writer(f,lineterminator="\n")
        table.writerow(columns)
        for r in rows:
            table.writerow(f"{0. if abs(x)<.5e-9 else x:.9f}" if isinstance(x,(float,np.floating)) else x for x in r)

def observations():
    rows=records("calibration_counts.csv")
    m=[(int(r["plus"])-int(r["minus"]))/int(r["launches"]) for r in rows]
    se=[math.sqrt((1-a*a)/int(r["launches"])) for a,r in zip(m,rows)]
    return m,se

def fit(m):
    theta=math.acos(m[0])
    c2=math.cos(2*theta)
    q=(m[1]-c2)/(1-c2)
    equal=(m[2]-m[0])/(math.cos(3*theta)-m[0])
    variance=equal-(1-q)**2
    if variance<0:
        raise ValueError("Calibration outside the registered positive-variance branch")
    return theta,q,math.sqrt(variance)

def rates(q,d,law):
    if law=="two_counts":
        entries=[(1.,q)]
    elif law=="skew":
        entries=[(16/17,q-d/4),(1/17,q+4*d)]
    else:
        entries=[(.5,q-d),(.5,q+d)]
    if not all(0<=x<=1 for _,x in entries):
        raise ValueError("Unphysical frozen rate family")
    return entries

def dp(v,ops,q):
    rho=np.outer(v,v.conj())
    prev=[rho/2,rho/2]
    for gate in ops:
        after=[]
        for j,s in enumerate((-1,1)):
            u=gate[s]
            incoming=(1-q)*prev[j]+q*prev[1-j]
            after.append(u@incoming@u.conj().T)
        prev=after
    return sum(prev)

def predict_readings(n,case,m,law):
    theta,q,d=fit(m)
    v,ops=inst.build(n,theta,case,"shift12" if law=="shift12" else "standard")
    rho=sum(w*dp(v,ops,x) for w,x in rates(q,d,law))
    return inst.decode(rho,n,case)

def forecasts():
    m,se=observations()
    theta,q,d=fit(m)
    write("fit.csv",["theta_rad","mean_q","sd_between_trains","ramsey_1","ramsey_2","ramsey_3","se_1","se_2","se_3"],[(theta,q,d,*m,*se)])
    rows=[]
    laws=["two_counts","symmetric","skew"]+(["shift12"] if inst.ID=="T126" else [])
    for n,case in inst.CASES:
        sig2={k:0. for k in inst.NAMES}
        for j,sd in enumerate(se):
            a,b=m.copy(),m.copy()
            a[j]+=sd
            b[j]-=sd
            hi=predict_readings(n,case,a,"symmetric")
            lo=predict_readings(n,case,b,"symmetric")
            for k in sig2:sig2[k]+=abs((hi[k]-lo[k])/2)**2
        for law in laws:
            for k,z in predict_readings(n,case,m,law).items():
                rows.append((n,case,law,k,z.real,z.imag,math.sqrt(sig2[k]) if law=="symmetric" else ""))
    write("predictions.csv",["contacts","setting","forecast","reading","real","imag","linearized_calibration_1se"],rows)

def word_classes(v,ops):
    # State vectors for individual complete polarity words, accumulated by prefix.
    vectors=v[np.newaxis,:]
    signs=np.array([0])
    flips=np.array([0])
    for i,gates in enumerate(ops):
        vectors=np.vstack([vectors@gates[s].T for s in (-1,1)])
        flips=np.concatenate([flips+((signs!=s) if i else 0) for s in (-1,1)])
        signs=np.repeat([-1,1],len(signs))
    classes={}
    for s in (-1,1):
        for k in range(len(ops)):
            keep=(signs==s)&(flips==k)
            vs=vectors[keep]
            if len(vs):
                classes[s,k]=(len(vs),vs.T@vs.conj())
    return classes

def measure():
    actual=json.loads(Path("held.json").read_text())
    theta,q,d=actual["theta"],actual["q"],actual["radius"]
    observed,raw=[],[]
    for n,case in inst.CASES:
        for action in inst.worlds():
            v,ops=inst.build(n,theta,case,action)
            paths=word_classes(v,ops)
            for family in ("symmetric","skew"):
                total=np.zeros((len(v),len(v)),complex)
                for (s,k),(mult,moment) in paths.items():
                    weight=sum(w*.5*x**k*(1-x)**(n-1-k) for w,x in rates(q,d,family))
                    total+=weight*moment
                    rd=inst.decode(weight*moment,n,case)
                    for name,z in rd.items():
                        raw.append((n,case,action,family,s,k,mult,mult*weight,name,z.real,z.imag))
                check=sum(w*dp(v,ops,x) for w,x in rates(q,d,family))
                residual=np.max(np.abs(check-total))
                assert residual<2e-10,(n,residual)
                for k,z in inst.decode(total,n,case).items():
                    observed.append((n,case,action,family,k,z.real,z.imag,residual))
    write("observations.csv",["contacts","setting","action","source","reading","real","imag","matrix_residual"],observed)
    write("raw.csv",["contacts","setting","action","source","terminal_sign","flip_count","word_count","bin_mass","reading","weighted_real","weighted_imag"],raw)
    with open("raw.csv.gz","wb") as stream:
        with gzip.GzipFile(filename="",mode="wb",fileobj=stream,mtime=0) as compressed:
            compressed.write(Path("raw.csv").read_bytes())
    Path("raw.csv").unlink()

def score():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"svg.hashsalt":"B40","svg.fonttype":"none","font.size":10})
    pred=records("predictions.csv")
    obs=records("observations.csv")
    sc,by={},{}
    for row in obs:
        key=(row["contacts"],row["setting"],row["reading"])
        z=complex(float(row["real"]),float(row["imag"]))
        by[(key,row["action"],row["source"])]=z
        for p in pred:
            if (p["contacts"],p["setting"],p["reading"])!=key:continue
            err=abs(complex(float(p["real"]),float(p["imag"]))-z)
            sc[(key[0],key[1],row["action"],row["source"],key[2],p["forecast"])]=(err,int(err<=.01))
    write("scores.csv",["contacts","setting","action","source","reading","forecast","error","pass"],[(*k,*v) for k,v in sc.items()])
    floor=[]
    for (key,a,f),v in by.items():
        if f=="symmetric":
            bound=.5*abs(v-by[(key,a,"skew")])
            floor.append((*key,a,bound,int(bound>.01)))
    write("ambiguity.csv",["contacts","setting","reading","action","common_prediction_lower_bound","exceeds_0p01"],floor)
    fig,axes=plt.subplots(1,2,figsize=(8.0,3.5),sharey=True)
    for ax,source in zip(axes,("symmetric","skew")):
        ns=sorted(set(int(r["contacts"]) for r in obs))
        for rule,style in (("two_counts","o--"),("symmetric","^-"),("skew","s-.")):
            ys=[max(v[0] for k,v in sc.items() if int(k[0])==n and k[2:4]==("standard",source) and k[-1]==rule) for n in ns]
            ax.plot(ns,np.maximum(ys,1e-6),style,label=rule.replace("_"," "),ms=4)
        ax.set_title(source+" source")
        ax.set(xlabel="Local contacts",yscale="log",xticks=ns)
        ax.axhline(.01,color=".3",lw=.8,ls=":")
        ax.grid(axis="y",alpha=.22)
    axes[0].set_ylabel("Largest readout error")
    axes[-1].legend(fontsize=8,frameon=False)
    fig.tight_layout()
    fig.savefig("figure.svg",metadata={"Date":None})
    plt.close(fig)
if __name__=="__main__":
    if sys.argv[1]=="predict":forecasts()
    elif sys.argv[1]=="held":measure();score()
    else:raise ValueError("Use predict or held")
