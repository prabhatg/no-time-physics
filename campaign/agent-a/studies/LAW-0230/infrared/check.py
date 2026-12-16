"""Instrument design certificates. Decisions use Arb intervals. Display rounded."""
from flint import arb as A,ctx
import z3 as z
from math import prod
ctx.prec=224
def fmt(*xs):return ' '.join('%.10g'%float(x) for x in xs)
g2=A('13.2910390806844')
cost=g2*A('4.004')*A(8).log()
def check(tag,terms,ans=z.unsat):
    model=z.Solver()
    model.add(*terms)
    r=model.check()
    print(tag,r)
    assert r==ans
q,s,u,b,w,c=z.Reals('q s u b w c')
check('compensated record kernel',[s>0,q>0,w>0,w*q*q-w*q*(s+q)!=-w*s*(s+q)+w*s*s])
check('mixed step update',[s>0,q>=0,u!=0,u==s+q,u-s+s*c!=q+s*c])
check('truncation factors',[b>0,b<1,c>=-1,c<=1,z.Or(1+b*b-2*b*c<(1-b)**2,1+b*b-2*b*c>(1+b)**2)])
check('spatial Jensen gap',[s>0,q>=0,1+s+q>0,(q*(1+s+q)+s)*(1+s)-(s+q)*(1+s+q)!=s*q*(s+q)])
check('mixed contact calibration rival',[s>0,s<1,w==1,c==-w,w+c==0],z.sat)
print('s, T, mean operator norm bound, equal-prior error lower bound')
for j in [8,16,28]:
    s=A(10)**(-j)
    for h in [2,6,12]:
        T=A(10)**h
        norm=s*(1+s*T*T/2)
        risk=max(A(0),(1-500*norm)/2)
        print(fmt(s,T,norm,risk))
    for b in [20,10**12]:
        u=b*s.sqrt()
        if u>1000:
            # k <=2 exp(-u/sqrt(2)) by the heat integral
            print('kick at',b,'log10 upper',fmt(((2*g2).log()-u/A(2).sqrt())/A(10).log()))
        else:print('kick at',b,fmt(g2*u*u.bessel_k(1)))
# Uncompensated control, L2-normalised sin² on [0,1].
print('D-drive L2 ratio at k=0',fmt(4*A.pi()**2/A(3).sqrt()))
def L(x):return prod(1+n*n*x for n in [1,2,4,8])
def response(x):
    r=A(-5).exp()
    return prod((1+r*r-2*r*(5*n*x.sqrt()).cos())/(1-r)**2 for n in [1,2,4,8])/L(x)
for j in [8,16,28]:
    x=A(10)**(-j)
    for k in [A(0),A('.001'),A('.01'),A('.1')]:
        v=x+k*k
        h=(k*k+x*response(v))/v
        assert h>=1/L(x) and h>A('.999999') and h<=1
        print('s K light response, loss',fmt(x,k,h,1-h))
# Parent five-mass upper envelope, E rounded upwards. C(0) exact v integration.
C0=sum(((n-2*d)/A(7)+d)/y for y,n,d in [(1,64,0),(2,0,64),(4,84,0),(8,0,11),(16,2,0)])/(80*A(2).log())
E=A('2.44129e-7')
B=((1+A(-5).exp())/(1-A(-5).exp()))**8
gate=A('.01')/cost
print('C0, E cap, ripple, signal budget',fmt(C0,E,B,gate))
print('K, upper mixed, phase, sufficient n (95% coverage and pass at benchmark), pass with 1e-4 bias?')
for k in [A(0),A('.001'),A('.01'),A('.1')]:
    cap=E*B+k*k*C0
    n='open'
    if cap<gate:
        x=8*A(40).log()/(gate-cap)**2
        n=int(float(x))+1
        assert n-1<x<n and cap+2*(2*A(40).log()/n).sqrt()<gate
    print(fmt(k,cap,cost*cap),n,cap+A('.0001')<gate)
    if k>0:print('cube width lower',fmt(2*A.pi()/k))
