"""Issue independently bounded physical references and private case labels."""
import argparse
import math
import random
from fractions import Fraction as F
from pathlib import Path

from numerics import dump,enclosing,root_bounds
from covariance import reference_ground

SEED=761207
H=F(1,2)
TERMS=160


def uid(rng):
    return f"{rng.getrandbits(48):012x}"


def derivative(w,m,k):
    n=len(m)
    f=[F(0)]*n
    for e,a in enumerate(k):
        torque=a*w[n+e]
        f[e]+=torque
        f[e+1]-=torque
    return f+[w[e+1]/m[e+1]-w[e]/m[e] for e in range(n-1)]


def benchmark(m,k,side,sensors):
    n=len(m)
    rows=[F(0)]*n
    for e,value in enumerate(k):
        rows[e]+=value
        rows[e+1]+=value
    rho=max(rows+[1/F(a)+1/F(b) for a,b in zip(m[:-1],m[1:],strict=True)])
    powers=[[F(i==side) for i in range(2*n-1)]]
    for _ in range(TERMS):
        powers.append(derivative(powers[-1],m,k))
    out={}
    for rank in range(1,5):
        h=rank*H
        argument=h*rho
        first=argument**(TERMS+1)/math.factorial(TERMS+1)
        radius=first/(1-argument/(TERMS+2))
        coeff=[h**j/math.factorial(j) for j in range(TERMS+1)]
        out[str(rank)]={key:enclosing(sum(c*p[i] for c,p in zip(coeff,powers,strict=True)),radius)
                        for key,i in sensors.items()}
    return out


def cosine(w_squared):
    x=H*H*w_squared
    value=sum((-x)**j/math.factorial(2*j) for j in range(49))
    radius=x**49/math.factorial(98)/(1-x/(99*100))
    return value,radius


def spectrum(m,k,z_re):
    left,right=root_bounds((1+z_re)/2)
    intervals=[]
    for minus in (-1,1):
        eig=sorted([2*k/m*(1+minus*left),2*k/m*(1+minus*right)])
        lo,loerr=cosine(eig[1])
        hi,hierr=cosine(eig[0])
        intervals.append([enclosing(lo,loerr)[0],enclosing(hi,hierr)[1]])
    return intervals[::-1]


def issue(public,vault):
    rng=random.Random(SEED)
    cases,modes={},{}
    truth,spectral,ground={},{},{}
    matched,long=[],[]
    for j,n in enumerate([*range(8,20),57,59]):
        m=[rng.randint(2,4)**2 for _ in range(n)]
        k=[rng.randint(1,3)**2 for _ in range(n-1)]
        side=rng.choice((0,n-1))
        sensors={"left_p":0,"right_p":n-1,"left_x":n,"right_x":2*n-2}
        label=uid(rng)
        record={"masses":m,"springs":k,"impulse":side,"sensors":sensors}
        cases[label]=record
        truth[label]=benchmark(m,k,side,sensors)
        (long if j>=12 else matched).append(label)
        if j<12:
            ground[label]=reference_ground(m,k)
    circles=[(1,0),(F(3,5),F(4,5)),(0,1),(F(-5,13),F(12,13)),(F(-4,5),F(3,5)),(-1,0)]
    for m,k in [(4,1),(4,4),(9,4),(4,9)]:
        for a,b in circles:
            label=uid(rng)
            modes[label]={"mass":m,"spring":k,"z":[str(a),str(b)]}
            spectral[label]=spectrum(F(m),F(k),F(a))
    dump(public,{"pitch":str(H),"substeps":16,"pin":"1/64","tolerance":{"boundary":"1/500","half_trace":"1/1000",
                 "cov_relative":"1/500","cov_full":"1/180"},"covariance_cases":matched,
                 "cases":cases,"modes":modes})
    dump(vault,{"boundary":truth,"spectrum":spectral,"ground":ground,"short":matched,"long":long})
    vault.chmod(0o600)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("public",type=Path)
    p.add_argument("vault",type=Path)
    a=p.parse_args()
    issue(a.public,a.vault)
