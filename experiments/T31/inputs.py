"""Calibrated materials, frozen G93 carrier settings, and separate Ramsey specimens."""
import csv
from pathlib import Path
import numpy as np
from scipy.linalg import expm

ROOT=Path(__file__).resolve().parent
N=80
DOSES=(.0001,.002,.01,.03)
GAINS={"visit":2/3,"mass":5/4}
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])


def table(path,rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,rows[0],lineterminator="\n");w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".16g") if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def read(file):
    with (ROOT/file).open(newline="") as f: return list(csv.DictReader(f))


def cases():
    mats={r["material"]:r for r in read("T28_calibration.csv")}
    result=[]
    selected={"M1_s1_v0","M1_s1_v6","M1_s1_v8","M2_s1_v0","M2_s1_v6","M2_s1_v8",
              "M1_s8_v8","M2_s8_v8"}
    for r in read("G93_predictions.csv"):
        if r["case"] not in selected: continue
        material=r["material"]; cal=mats[material]
        theta=float(r["scale"])*np.arctan2(float(cal["sin"]),float(cal["cos"]))
        assert abs(theta-float(r["theta"]))<1e-13
        theta=float(theta)
        spec=dict(case=r["case"],material=material,scale=float(r["scale"]),theta=theta,
                  k=float(r["k"]),v=float(r["v"]),carrier_R=float(r["R"]),sigma=48/theta,region="uniform")
        result.append(spec)
        if r["case"]=="M2_s1_v8":
            result.extend(({**spec,"case":"M2_narrow","sigma":12/theta},
                           {**spec,"case":"M2_patch","sigma":10.,"region":"patch"},
                           {**spec,"case":"M2_empty","sigma":10.,"region":"empty"}))
    return result


def calibrate():
    rows,gains=[],{}
    plus=np.array([1,1],complex)/np.sqrt(2)
    launch=np.kron(plus,plus)
    # Material phase at a resting collision is common to both auxiliary-spin paths.
    for tag,gamma in GAINS.items():
        op=np.eye(2) if tag=="visit" else X
        signal=[]
        for dial in (0.,.25,.5):
            h=.2*np.kron(np.eye(2),X)+(dial*gamma/2)*np.kron(Z,op)
            psi=(expm(-1j*h)@launch).reshape(2,2)
            f=2*np.vdot(psi[1],psi[0])
            signal.append((dial,f))
        fitted=-np.angle(signal[1][1])/.25
        gains[tag]=fitted
        for dial,f in signal:
            rows.append(dict(tag=tag,dial=dial,X=f.real,Y=-f.imag,visibility=abs(f),gamma_fit=fitted,
                             rest_prediction_error=abs(f-np.exp(-1j*dial*fitted))))
    return rows,gains


def launch(spec):
    k,theta,sigma=spec["k"],spec["theta"],spec["sigma"]
    size=1<<int(np.ceil(np.log2(2*(8*sigma+N+5))))
    pos=np.arange(-size//2,size//2)
    orbital=np.exp(-pos*pos/(4*sigma**2) + 1j*k*pos)
    orbital/=np.linalg.norm(orbital)
    coin=np.cos(theta)*np.eye(2)-1j*np.sin(theta)*X
    eig,vec=np.linalg.eig(np.diag(np.exp(np.array([-1j*k,1j*k])))@coin)
    pol=vec[:,np.argmin(eig.imag)]
    pol/=np.linalg.norm(pol)
    return pos,orbital,pol


def support(spec,pos):
    if spec["region"]=="uniform": return np.ones(len(pos),dtype=bool)
    if spec["region"]=="patch": return (pos>=8)&(pos<=24)
    return np.zeros(len(pos),dtype=bool)
