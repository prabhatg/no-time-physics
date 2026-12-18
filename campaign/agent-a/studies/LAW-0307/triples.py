"""Exact conditional moments vs independent Cartesian diamond sampler."""
from fractions import Fraction as F
from math import sqrt,comb
import numpy as np
q=F(1,10)
p2=F(1,3)*(2*F(1,7)*F(1,5)+2*F(3,70)*F(1,30))
chain=6*F(1,3)*F(3,70)*F(1,30)
two=3*p2-3*chain
one=3*q-2*two-3*chain
p=[1-one-two-chain,one,two,chain]
assert one==F(33,175) and chain==F(1,350) and p2==F(1,50)
print('P0 P1 P2 P3',*p)
g=np.random.default_rng(307101)
def sample():
    t=(1-g.random(2048)**.25)*g.choice([-1,1],2048)
    r=(1-abs(t))*g.random(2048)**(1/3)
    n=g.normal(size=(2048,3))
    v=n/np.linalg.norm(n,axis=1)[:,None]*r[:,None]
    return np.column_stack((t,v))[:2046].reshape(682,3,4)
def count(tags):
    d=tags-np.roll(tags,1,axis=1)
    s=d[:,:,0]**2-(d[:,:,1:]**2).sum(axis=2)
    return np.bincount((s>0).sum(axis=1),minlength=4)
T=np.zeros(4,dtype=int);U=T.copy()
for i in range(128):
    z=count(sample());T+=z
    w=g.random((682,3))<(1-sqrt(.8))/2
    h=np.bincount((w!=np.roll(w,1,axis=1)).sum(axis=1),minlength=4)
    U+=h
    print('run',i,*z,*h)
for name,H in [('flat',T),('twoLayer',U)]:
    print('summary',name,*H,'q %.9f P1 %.9f'%(H@np.arange(4)/(3*sum(H)),H[1]/sum(H)))
    if name=='flat':
        for x,y in zip(H,p):
            se=sqrt(sum(H)*float(y*(1-y)))
            assert abs(x-sum(H)*float(y))<5*se
    else:assert H[1]==0
for n in [3,6,128,2048]:
    u=sum(F(n-d,1<<d) for d in range(1,n))
    assert u==n-2+F(1,1<<(n-1))
    print('fair q',n,'%.12f'%float(1-u/comb(n,2)))
# Worst adversarial change per triple <=3% by union bound.
# Binomial tails require independent triples including their faults.
A=F(3,100);B=one-A
def tails(n,p):
    v=[(1-p)**n]
    for k in range(1,n+1):v.append(v[-1]*(n-k+1)*p/(k*(1-p)))
    assert sum(v)==1
    return v
for n in range(1,683):
    a,b=tails(n,A),tails(n,B)
    alpha=1;beta=0
    for k in range(1,n+1):
        alpha-=a[k-1];beta+=b[k-1]
        if alpha<=F(1,1000) and beta<=F(1,100):
            print('plan triples threshold false_alarm miss',n,k,'%.10g %.10g'%(float(alpha),float(beta)))
            raise SystemExit
raise AssertionError
