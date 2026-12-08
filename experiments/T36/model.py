import numpy as np
from base import load,ROOT
N=192;L=1024;X=np.arange(-L//2,L//2);AP=abs(X)<=16
def constants():
    row=next(r for r in load(ROOT/"T28_calibration.csv") if r["material"]=="B")
    theta=np.arctan2(float(row["sin"]),float(row["cos"]))
    row=next(r for r in load(ROOT/"G93_predictions.csv") if r["case"]=="M2_s1_v8")
    gains={}
    for r in load(ROOT/"tag_calibration.csv"):
        if float(r["dial"])==.25: gains[r["tag"]]=np.arctan2(float(r["Y"]),float(r["X"]))/.25
    return theta,float(row["k"]),gains
def drive(case):
    _,k,_=constants()
    if case=="home":return np.zeros(N)
    if case=="abrupt":return np.r_[np.full(N//2,k),np.full(N//2,-k)]
    return (1 if case=="smooth" else -1)*k*np.sin(2*np.pi*(np.arange(N)+.5)/N)
def initial():
    g=np.exp(-X*X/(4*12.**2));g=g/np.linalg.norm(g)
    return np.stack([g,g]).astype(complex)/np.sqrt(2)
def readout(minus,plus,mask):
    m=minus[:,mask];p=plus[:,mask]
    pr=(np.vdot(m,m).real+np.vdot(p,p).real)/2
    return pr,np.vdot(m,p)/pr
