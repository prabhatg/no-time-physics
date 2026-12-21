"""Certified real-cut and tail bounds, both finite lists, physical squared mass."""
from locus385 import R,C,pi,lip,scale,r0,outer
from fractions import Fraction
from math import factorial
from functools import lru_cache
ell=R(6).sqrt()/4
norm=ell*105/100
A=R('.045397047829250','1e-14') # LAW-0386 moments.log
eps=R(1)/200
a0=R(1)/10
def K(s):
    d,e,f,_=lip(s)
    return d/ell,(d+e/50+3*f/100)/norm
def densities(s):
    return [k.imag/(pi*abs(k)**2) for k in K(s)]
def repair(s):
    # Only used below s=2. Lower negative support >8 from LAW-0386.
    k=K(s)[1]
    bounds=A.union(A/(1-s/8))
    return (1+A)*k.imag/(pi*abs(k-s*bounds)**2)
def E(q,a):
    return [(4*i+a)*u-4*v for i,(u,v) in enumerate(zip(q+[0],[0]+q))]
def tail(weights,L):
    c=pi/24;m=20
    q=[Fraction(i,100*factorial(j)) for j,i in enumerate(weights)]
    for i in range(m):q=E(E(q,-2*i),-2*i+2)
    t=sum(u*v*factorial(i+j-m)/2**(i+j-m+1) for i,u in enumerate(q) for j,v in enumerate(q) if u and v)
    J=pi**2/2*c**(m-1)*R(t.numerator)/t.denominator
    return 2*J.sqrt()/L*outer**(a0-m)/(2*m-2*a0).sqrt()*(L/R('.33'))**2
# common interval integration for point potential and radial force
ratios=list(map(R,['.05','.1','.2','.3','.4','.5','.6','.8','1','1.5','3','10']))
far=tail([108,-1292,4168,-6696,5632,-1920],norm)
assert far<R('.000007')
q=4*r0/scale
assert R('1.16')/(2*scale**2*norm*(1-q))/(1-R('.012')/norm)**2<1
for lo in [1,15]:
    d=densities(R(lo).union(R(lo)+R('.01')))[1]
    assert d>0 if lo==1 else d<0
    print('band',lo,'parallel half %.8f %.8f'%(float(d.lower()/2),float(d.upper()/2)))
acc=[[R(0),R(0)] for _ in ratios]
def cell(l,r,n=0):
    s=l.union(r)
    d=densities(s)[1]
    if not d.is_finite() or not d.rad()<R('0.000003')+abs(d.mid())/250:
        assert n<30
        m=(l+r)/2
        return cell(l,m,n+1)+cell(m,r,n+1)
    root=s.sqrt()
    for pair,t in zip(acc,ratios):
        u=root*t
        v=d*(r-l)*(-u).exp()
        pair[0]+=v
        pair[1]+=v*(1+u)
    return 1
print('cells',sum(cell(R(i) if i else r0,R(i+1)) for i in range(512)))
for t,pair in zip(ratios,acc):
    out=[]
    for k,total in enumerate(pair):
        u=outer.sqrt()*t
        w=far*(-u).exp()*(1+k*u)
        b=1+total+R(0).union(r0)+R(0,w.upper())
        assert b.is_finite()
        out.extend([float(b.lower()),float(b.upper())])
    print('ratio %.3g potential %.8f %.8f force %.8f %.8f'%(float(t),*out))
