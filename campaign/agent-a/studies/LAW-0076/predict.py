"""Local cotangent lift, exact gate checks, and certified forecast intervals."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from numerics import dump,enclosing,lower,root_bounds
from covariance import normalized_generator,prepared_ground
import numpy as np


def link(a,b,x,mi,mj,k,step):
    mid=(x+step*(b/mj-a/mi)/2)/(1+step**2*k*(1/mi+1/mj)/4)
    impulse=step*k*mid
    return a+impulse,b-impulse,2*mid-x


def schedule(n,h):
    for parity,pitch in [(0,h/2),(1,h),(0,h/2)]:
        for e in range(parity,n-1,2):
            yield e,pitch


def gate_columns(mi,mj,k,h):
    return [link(*[F(i==j) for i in range(3)],mi,mj,k,h) for j in range(3)]


def certificate(mi,mj,k,h):
    d=[1/mi,1/mj,k]
    s=gate_columns(mi,mj,k,h)
    dual=[[d[i]*col[i]/d[j] for i in range(3)] for j,col in enumerate(s)]
    metric=all(sum(d[l]*x[l]*y[l] for l in range(3))==(d[i] if i==j else 0)
               for i,x in enumerate(s) for j,y in enumerate(s))
    canonical=all(sum(s[l][i]*dual[l][j] for l in range(3))==int(i==j)
                  for i in range(3) for j in range(3))
    return metric and canonical and all(col[0]+col[1]==int(j<2) for j,col in enumerate(s))


def apply(w,m,k,gates,rounder):
    n=len(m)
    for e,h in gates:
        a,b,x=link(w[e],w[e+1],w[n+e],m[e],m[e+1],k[e],h)
        w[e],w[e+1],w[n+e]=map(rounder,(a,b,x))
    return w


def generated(w,m,k):
    n=len(m)
    p=[F(0)]*n
    for e,a in enumerate(k):
        impulse=a*w[n+e]
        p[e]+=impulse
        p[e+1]-=impulse
    return p+[w[e+1]/m[e+1]-w[e]/m[e] for e in range(n-1)]


def energy(w,metric):
    return sum(d*x*x/2 for d,x in zip(metric,w,strict=True))


def hidden_test(m,k,gates,d):
    n=len(m)
    y=[F(i==0) for i in range(2*n-1)]
    x=[a/2 for a in generated(y,m,k)]
    a,b=[apply(z.copy(),m,k,gates,lambda q:q) for z in (x,y)]
    response=[p-q/2 for p,q in zip(a,generated(b,m,k),strict=True)]
    return {
        "readout_starts_zero":all(2*p==q for p,q in zip(x,generated(y,m,k),strict=True)),
        "energy_exact":energy(x,d)+energy(y,d)==energy(a,d)+energy(b,d),
        "signed_witness":next(([i,str(q)] for i,q in enumerate(response) if q),None),
        "initial_energy":str(energy(x,d)+energy(y,d)),
        "initial_x_momentum":str(sum(x[:n])),
    }


def boundary(case,pitch,r):
    m,k=[list(map(F,case[name])) for name in ("masses","springs")]
    n=len(m)
    d=[1/value for value in m]+k
    gates=list(schedule(n,pitch/r))
    local=all(certificate(m[e],m[e+1],k[e],h) for e,h in gates)
    error_per_step=sum((3+d[e]+d[e+1]+d[n+e])*F(1,10**44) for e,_ in gates)
    state=[F(j==case["impulse"]) for j in range(2*n-1)]
    out={}
    for rank in range(1,5):
        for _ in range(r):
            apply(state,m,k,gates,lower)
        observations={}
        for label,i in case["sensors"].items():
            coordinates=(i,) if i<n else (i-n,i-n+1)
            distance=min(abs(x-case["impulse"]) for x in coordinates)
            if distance>3*r*rank:
                if state[i]:
                    raise ValueError("Register exceeded the exact local support bound")
                observations[label]=["0","0"]
            else:
                observations[label]=enclosing(state[i],rank*r*error_per_step*(1+1/d[i]))
        out[str(rank)]=observations
    return {"observations":out,"all_gates_exact":local,"hidden":hidden_test(m,k,gates,d)}


# Small exact complex arithmetic for the two-site Bloch symbol.
ZERO=(F(0),F(0))
ONE=(F(1),F(0))


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mult(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def scale(a,x):
    return a[0]*x,a[1]*x


def mix(state,positions,cols):
    old=[state[j] for j in positions]
    for i,j in enumerate(positions):
        value=ZERO
        for k in range(3):
            value=add(value,scale(old[k],cols[k][i]))
        state[j]=value


def multiply(a,b):
    answer=[]
    for row in a:
        entries=[]
        for i in range(len(b)):
            v=ZERO
            for x,y in zip(row,(r[i] for r in b),strict=True):
                v=add(v,mult(x,y))
            entries.append(v)
        answer.append(entries)
    return answer


def trace(a):
    v=ZERO
    for i,row in enumerate(a):
        v=add(v,row[i])
    if v[1]:
        raise ValueError("Reversible bulk trace must be real")
    return v[0]


def bands(mode,h,r):
    m,k=F(mode["mass"]),F(mode["spring"])
    z=tuple(map(F,mode["z"]))
    inverse=(z[0],-z[1])
    if mult(z,inverse)!=ONE:
        raise ValueError("Multiplier lies off the unit circle")
    aa=gate_columns(m,m,k,h/(2*r))
    bb=gate_columns(m,m,k,h/r)
    cols=[]
    for j in range(4):
        w=[ONE if i==j else ZERO for i in range(4)]
        mix(w,(0,1,2),aa)
        w[0]=mult(z,w[0])
        mix(w,(1,0,3),bb)
        w[0]=mult(inverse,w[0])
        mix(w,(0,1,2),aa)
        cols.append(w)
    symbol=list(zip(*cols,strict=True))
    total=[[ONE if i==j else ZERO for j in range(4)] for i in range(4)]
    for _ in range(r):
        total=multiply(total,symbol)
    sum_c=trace(total)/2
    sum_squares=(trace(multiply(total,total))+4)/4
    discriminant=2*sum_squares-sum_c**2
    lo,hi=root_bounds(discriminant)
    return [[str((sum_c-hi)/2),str((sum_c-lo)/2)],
            [str((sum_c+lo)/2),str((sum_c+hi)/2)]]


def ground(case,step,pin):
    masses,springs=case["masses"],case["springs"]
    a,d,r=normalized_generator(masses,springs)
    m,k=list(map(F,masses)),list(map(F,springs))
    gates=list(schedule(len(m),step))
    axes=[]
    for j in range(len(d)):
        e=[F(0)]*len(d)
        e[j]=1/d[j]
        end=apply(e,m,k,gates,lambda v:v)
        axes.append([scale*value for scale,value in zip(d,end,strict=True)])
    return prepared_ground(a,np.array(axes,dtype=object).T,pin,r,step)


def predict(public):
    h,r=F(public["pitch"]),public["substeps"]
    return {"boundary":{key:boundary(c,h,r) for key,c in public["cases"].items()},
            "spectrum":{key:bands(c,h,r) for key,c in public["modes"].items()},
            "ground":{key:ground(public["cases"][key],h/r,F(public["pin"]))
                      for key in public["covariance_cases"]}}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("public",type=Path)
    p.add_argument("predictions",type=Path)
    args=p.parse_args()
    dump(args.predictions,predict(json.loads(args.public.read_text())))
