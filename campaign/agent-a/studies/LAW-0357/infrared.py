"""Causal compact contrast of two decays with identical asymptotic lines."""
from fractions import Fraction as Q
from math import factorial, sqrt
from cmath import exp
import numpy as np
from scipy.integrate import quad

us,uf,v=Q(1,4),Q(3,4),Q(1,2)
tau=Q(1,10)
ts=Q(0)
tf=1-us/uf
td=1-us/v
E=Q(1)
def ray(energy,velocity,charge):
    assert 0<energy and abs(velocity)<1
    return (energy,energy*velocity,Q(charge))
def balance(packets):
    return tuple(sum(sign*w[i] for sign,w in packets) for i in range(3))
def graph(k):
    # edges carry (energy, signed momentum and charge). Each vertex conserves all.
    initial=ray(2*E,0,0)
    remnant=ray(E,0,0)
    arms=[]
    for s in [-1,1]:
        slow=ray(E/2,s*us,s*k)
        fast=ray(E/2,s*uf,s*(1-k))
        out=ray(E,s*v,s)
        assert (1-ts)*us==(1-tf)*uf==(1-td)*v
        arms.append((slow,fast,out))
    a,b=arms
    direct=[(td,Q(0),[(-1,initial),(1,a[2]),(1,b[2])])]
    split=[(ts,Q(0),[(-1,initial),(1,remnant),(1,a[0]),(1,b[0])]),
           (tf,Q(0),[(-1,remnant),(1,a[1]),(1,b[1])]),
           (Q(1),-us,[(-1,a[0]),(-1,a[1]),(1,a[2])]),
           (Q(1),us,[(-1,b[0]),(-1,b[1]),(1,b[2])])]
    for t,x,lines in split+direct:
        assert balance(lines)==(0,0,0)
    return direct,split
def pulses(vertices,mu):
    for t,x,lines in vertices:
        A=H=Q(0)
        for s,(e,p,q) in lines:
            A+=s*q*p/(e-mu*p)
            H+=s*p*p/(e-mu*p)
        yield t-mu*x,A,H
def data(k,mu):
    d,g=graph(k)
    t,A,H=next(pulses(d,mu))
    assert t==td and H==E*v*A and A==2*v/(1-(mu*v)**2)
    ref=np.array([float(A)*sqrt(float(1-mu**2)),float(H*(1-mu**2))])
    if abs(mu)==1:assert max(abs(ref))==0
    elif abs(ref[1]/ref[0]-float(v)*sqrt(float(1-mu**2)))>1e-12:raise ArithmeticError
    P=[(t,a/A,h/H) for t,a,h in pulses(g,mu)]
    for j in (1,2):
        assert sum(r[j] for r in P)==1
        for n in range(1,j+1):
            assert sum(r[j]*(r[0]-td)**n for r in P)==0
    return ref,P
def bounds(P):
    return [float(sum(abs(r[j]*(r[0]-td)**(j+1)) for r in P)/factorial(j+1)) for j in [1,2]]
def cumulative(P,u):
    return np.array([float(sum(r[j]*max(0,min(1,(u-r[0])/tau)) for r in P)) for j in [1,2]])
def spectrum(P,w,j):
    L=sum(float(r[j])*exp(1j*w*float(r[0]-td)) for r in P)
    def transform(method):
        def pulse(t):return sum(float(r[j]/tau) for r in P if float(r[0])<t<float(r[0]+tau))
        cuts=sorted(set(float(r[0]+d) for r in P for d in [0,tau]))
        return quad(lambda t:pulse(t)*method(w*(t-float(td))),cuts[0],cuts[-1],points=cuts[1:-1],epsabs=1e-13)[0]
    value=transform(np.cos)+1j*transform(np.sin)
    tol=(exp(1j*w*float(tau))-1)/(1j*w*float(tau))
    assert abs(L*tol-value)<1.e-11
    return L
def display(*xs):
    print(*('%.9g'%x if abs(x)>1e-13 else '0' for x in xs))
print('cosine, hard A and H, max c2 c3, sufficient angular frequency for 1 percent ratio')
for mu in map(Q,['0.6','-0.3','0','0.99','1','-1']):
    samples=[data(k,mu) for k in (1,0,-1)]
    if abs(mu)==1:
        print('axial null',mu)
        continue
    c,d=np.max([bounds(P) for ref,P in samples],axis=0)
    steps=0
    while (1.01*c*((steps+1)/1000)**2+d*((steps+1)/1000)**3)<.01:
        steps+=1
    display(float(mu),*samples[0][0],c,d,steps/1000)
    for ref,P in samples:
        for w in [.01,.1,.5,1.,3.]:
            L,M=[spectrum(P,w,j) for j in [1,2]]
            assert abs(L-1)<=c*w**2+1e-12 and abs(M-1)<=d*w**3+1e-12
print('primary k u, cumulative A and H relative to full values')
for k in (1,0,-1):
    ref,P=data(k,Q(3,5))
    for u in map(Q,['0.25','0.75','1','1.30']):
        ratios=cumulative(P,u)
        display(k,float(u),*ratios)
    assert min(ratios)==max(ratios)==1
    if k==-1:assert cumulative(P,Q(1,4)).prod()<0
print('primary k omega |A-1| |H-1| |H/A-1|, all referred to direct pulse')
for k in (1,0,-1):
    ref,P=data(k,Q(3,5))
    for w in [.01,.1,.5,1.,3.]:
        L,M=[spectrum(P,w,j) for j in [1,2]]
        display(k,w,abs(L-1),abs(M-1),abs(M/L-1))
