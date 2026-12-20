"""Additional U(1) ensemble audit. Run with python -B review_physics.py."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import product
from math import comb, fsum, log, pi
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre

def network(L,s,flux,bits):
    n = 8 + 6*L
    rows = []
    def edge(i,j,z=1):
        b=np.zeros(n,complex)
        b[j]=1
        b[i]=-z
        rows.append(b)
    # Common terminals 0,1. Twist every outgoing edge of the root
    # for a given arm, including both paths when L=0 in the diamond.
    for r,bit in enumerate(bits):
        start=2+r*(2*L+2)
        nodes=[0]+list(range(start,start+2*L+2))+[1]
        z=np.exp(2j*pi*r*flux/3)
        def segment(i,j):
            edge(nodes[i],nodes[j],z if i==0 else 1)
        for i in range(L): segment(i,i+1)
        if bit:
            for d in (1,2):
                segment(L,L+d)
                segment(L+d,L+3)
        else:
            for i in range(L,L+3): segment(i,i+1)
        for i in range(L+3,2*L+3): segment(i,i+1)
    A=np.asarray(rows)
    K=A.conj().T@A
    K[0,0]+=s
    return K

def logdet(K):
    return 2*np.log(np.diag(np.linalg.cholesky(K)).real).sum()

def classical(K,v):
    # Density of the conserved charge at zero and beta=1.
    n=len(v)
    val,err=quad(lambda u:np.exp(-np.log1p(u*u/v).sum()),0,np.inf,
                 epsabs=1e-13,epsrel=1e-12)
    assert err<1e-8*val
    # Independently use direct grounded determinants under u=tan(theta).
    theta,weights=rule[256]
    angle=(1+theta)*pi/4
    ref=logdet(K)
    chk=pi/4*fsum(w*np.exp(ref-logdet(K+np.tan(y)**2*np.eye(n)))/np.cos(y)**2
                 for y,w in zip(angle,weights))
    assert abs(val/chk-1)<1e-8
    return val/pi

def project(v,beta,N):
    # cotangent substitution resolves the peak even at high temperature.
    x,w=rule[N]
    a=(1+x)*pi/4
    y=np.tan(a)
    B=1+(beta*y/2)**2
    h=(beta/(2*np.sinh(.5*beta*np.sqrt(v))))**2
    V=np.log1p((y*y/B)[:,None]*h).sum(1)
    return beta/4*np.dot(w,np.exp(-V)*(1+y*y)/B)

def odds(cols):
    return fsum((-1)**(3-sum(k))*val for k,val in cols.items())

rule={N:roots_legendre(N) for N in (128,256,512,1024,2048)}
peak=0
maxhigh=0
for L,s,flux in product((0,1,2,4,8),(.0625,1,16),(0,1)):
    weights={}
    logdensity={}
    roots={}
    for bits in product((0,1),repeat=3):
        K=network(L,s,flux,bits)
        v=np.linalg.eigvalsh(K)
        assert min(v)>0
        roots[bits]=v
        weights[bits]=-logdet(K)
        logdensity[bits]=log(classical(K,v))
    C=odds(weights)
    shift=odds(logdensity)
    a,b=1/(2*L+3),1/(2*L+1)
    if flux==0: assert abs(C-log(a*(a+2*b)**3/(b*(2*a+b)**3)))<1e-9
    if L==0: peak=max(peak,abs(shift))
    print('C',L,s,flux,*('%.10g'%x for x in (C,shift,C+shift)))
    if L>2:continue
    for beta in (.001,1.,4.):
        target=odds({k:-2*np.log(2*np.sinh(.5*beta*np.sqrt(v))).sum()
                     for k,v in roots.items()})
        prev=None
        for N in rule:
            p0={k:project(v,beta,N) for k,v in roots.items()}
            assert all(0<x<1 for x in p0.values())
            value=odds({k:log(x) for k,x in p0.items()})
            if prev is not None and abs(value-prev)<1e-8:break
            prev=value
        else:raise ArithmeticError('angular projection did not resolve')
        if beta==.001:
            maxhigh=max(maxhigh,abs(value-shift))
            assert abs(value-shift)<.0001
        print('Q',L,s,flux,beta,N,*('%.10g'%x for x in (target,value,target+value)))
assert peak>1e-6
print('peak at L=0 %.8g max high-T shift error %.6g'%(peak,maxhigh))

# Exploratory discriminator at and near the classical 120-degree zero.
for s in (1.68,3**.5,1.8):
    raw={}; density={}; quantum={}; qden={}
    for bits in product((0,1),repeat=3):
        K=network(0,s,1,bits)
        v=np.linalg.eigvalsh(K)
        raw[bits]=-logdet(K)
        density[bits]=log(classical(K,v))
        quantum[bits]=-2*np.log(2*np.sinh(2*np.sqrt(v))).sum()
        qden[bits]=log(project(v,4,256))
    print('post',s,*('%.11g'%x for x in (odds(raw),odds(raw)+odds(density),
                                            odds(quantum),odds(quantum)+odds(qden))))

# Arb enclosure of the post-score L=0 sign reversal at s=42/25, 120 degrees.
from flint import acb, ctx, fmpz_poly
ctx.prec=128
z=fmpz_poly([0,1])
t=z+2
d=t*t-1
raw=[]; projected=[]
for k in range(4):
    # P(z)=25 det(K+zI) after exact two-site elimination.
    C=z*d*t+(3-k)*(d-t)*t+k*(2*t-2)*d
    B=(t-2*d if k in (1,2) else 0)
    numerator=(C*(25*C+42*d*t)-25*B*B)*d**(3-k)*t**(2*k)
    P,rem=divmod(numerator,(d*t)**2)
    assert rem==0 and P.degree()==8 and P[8]==25
    def evalpoly(x,rev):
        v=acb(0)
        for j in (range(9) if rev else range(8,-1,-1)):
            v=v*x*x+int(P[j])
        return v
    low=acb.integral(lambda u,analytic:1/evalpoly(u,False),0,1)
    high=acb.integral(lambda u,analytic:u**14/evalpoly(u,True),0,1)
    I=low+high
    assert I.imag.contains(0) and I.real.rel_accuracy_bits()>75
    raw.append(1/acb(int(P[0])).real)
    projected.append(I.real)
    print('25det',k,P)
for j,weights in enumerate([raw,projected]):
    a,b,c,d=weights
    result=(d*b**3/(a*c**3)).log()
    if j==0: standard=result
    print('Arb log R',j,result.str(20))
    assert result>0 if j==0 else result<0
# Optimistic iid noise cost of separating the two post-score predictions.
delta=float(standard-result)
for j,weights in enumerate([raw,projected]):
    coeff=sum(comb(3,k)*float(x) for k,x in enumerate(weights))
    var=coeff*sum(comb(3,k)/float(x) for k,x in enumerate(weights))
    print('multinomial log-variance times N, 3sigma/delta count',j,'%.7g %.7g'%(var,9*var/delta**2))
