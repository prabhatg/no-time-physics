"""Independent branch propagation. No trace reduction, symbolic inputs or predictor imports."""
import numpy as np
from math import acos,pi
from fractions import Fraction
import settings as cfg,json

def scan(case,g,w,dtype=np.complex128,control=''):
    geo,j,m=case
    a,b,h=cfg.phases[j][g-1]
    phase=complex(a,b)/h*(1j if control=='shift' else 1)
    R=np.array([[.6,.8j],[.8j,.6]],dtype=dtype)
    p=np.zeros(4)
    for bit in (-1,1):
        ref=np.eye(2,dtype=dtype)/2 # two arms and remote purification
        if control=='remote':ref=ref@R
        sig=ref.copy()
        for letter in w:
            k='ABC'.index(letter.upper())
            n,l=cfg.angles[j][k]
            angle=acos(n/l)*g*(-1 if letter.islower() else 1)
            x,y,z=np.eye(3)[0 if k==2 and geo=='plane' else k]
            if g==2 and m=='Disorder' and k==1:x,y=.6*bit,.8
            if g==2 and m=='Opposite':angle=-angle
            H=np.array([[z,x-1j*y],[x+1j*y,-z]],dtype=dtype)
            if control=='basis':H=R@H@R.conj().T
            val,vec=np.linalg.eigh(H)
            U=(vec*np.exp(-1j*angle*val))@vec.conj().T
            sig=sig@U
            if g==2 and m=='ReverseTag' and letter.islower():sig=-sig
        for i in range(4):
            v=phase*1j**i*sig
            plus,minus=[np.linalg.norm(ref+q*v)**2/2 for q in [1,-1]]
            assert abs(plus+minus-1)<5e-6
            p[i]+=float(plus)/2
    return p
def decode(v):return complex(*map(Fraction,v))
def run():
    data=[]
    precision=control=dc=0.
    for case,(rows,checks),ports in zip(cfg.cases,json.load(open('locked.json')),json.load(open('ports.json')),strict=True):
        accept=[max(map(Fraction,['0']+checks[:k]))<=Fraction(1,10**20) for k in range(5)]
        for g,inputs in enumerate(ports,1):
            for w,vals in inputs.items():
                assert np.max(abs(scan(case,g,w)-list(map(float,map(Fraction,vals)))))<1e-10
        for w in cfg.held:
            for g in (1,2):
                p=scan(case,g,w)
                precision=max(precision,max(abs(scan(case,g,w,np.complex64)-p)))
                for c in ('shift','remote','basis'):
                    target=np.roll(p,-1) if c=='shift' else p
                    control=max(control,max(abs(scan(case,g,w,control=c)-target)))
                dc=max(dc,abs(p.mean()-.5))
                F=complex(p[0]-p[2],p[3]-p[1])
                f=list(map(decode,rows[w][g-1:] if g==2 else rows[w][:1]))
                errors=[abs(F-z) for z in f]
                pe=[max(abs(p-[(1+(1j**k*z).real)/2 for k in range(4)])) for z in f]
                data.append(dict(device=case,word=w,gap=g,plus=list(p),errors=errors,port_errors=pe,accepted=accept))
    assert control<1e-10 and dc<1e-10
    return data,dict(precision=float(precision),control=float(control),dc=float(dc))
if __name__=='__main__':
    data,stats=run()
    # Round reported numerical noise only after testing against tolerance.
    def tidy(x):
        if isinstance(x,dict):return {k:tidy(v) for k,v in x.items()}
        if isinstance(x,list):return list(map(tidy,x))
        return round(x,12) if isinstance(x,float) else x
    print(json.dumps(tidy([data,stats]),separators=(',',':')))
