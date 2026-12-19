"""Inference receives only six common calibration triples. No fitting priors."""
from fractions import Fraction as F
from math import prod
from pathlib import Path
import hashlib
def weights(x):
    return [prod(t/(t-s) for t in x if t!=s) for s in x]
def dot(w,u):return sum(a*b for a,b in zip(w,u))
def interval(rows,eps):
    x,g,h=zip(*rows)
    w=weights(x)
    assert sum(w)==1
    assert all(dot(w,[s**i for s in x])==0 for i in range(1,len(x)))
    err=eps*sum(map(abs,w))
    A=4*dot(w,h)-3*dot(w,g);B=dot(w,h)
    sign=[1 if z>0 else -1 for z in w]
    assert dot(w,[4*(u-eps*d)-3*(v+eps*d) for u,v,d in zip(h,g,sign)])==A-7*err
    assert dot(w,[u+eps*d for u,d in zip(h,sign)])==B+err
    return A-7*err,B+err
def run():
    p=Path('blind.dat')
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='f5e35d36e1de278b9c3982ff1ae17e6cd5bc19b53eeea70ca68c6778d00bbb88'
    rows=[tuple(map(F,z.split())) for z in p.read_text().splitlines()]
    assert [row[0] for row in rows]==[F(1,2**i) for i in range(6)]
    for n in range(3,7):
        x=[row[0] for row in rows[:n]]
        print(n,'l1',sum(map(abs,weights(x))))
        for e in (0,F(1,1000),F(1,100000)):
            lo,hi=interval(rows[:n],e)
            print('epsilon',e,*map(float,(lo,hi,hi-lo)))
    print('primary',lo,hi,'positive',lo>0,'narrow',hi-lo<F(1,10))
    return rows
if __name__=='__main__':run()
