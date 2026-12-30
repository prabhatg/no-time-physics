"""Exploratory analysis after seeing the scans. Unknown-load wrapped phase bound."""
from math import *
from statistics import NormalDist
from itertools import product
from cmath import exp as cexp
import csv
h=6.62607015e-34
m=2.207e-25;c=299792458;dt=5.391247e-44
r=-expm1(-9.8*6.37e6/c**2)
theta=2*pi*m*c*c*dt/h
rate=r*(1-r)*theta**2/dt
rows=[tuple(map(float,x)) for x in list(csv.reader(open('Xu2b.csv')))[1:]]
print('rows',len(rows),'rate %.12g'%rate)
cut=NormalDist().inv_cdf(1-.0125/len(rows))
print('one-sided simultaneous lower normal threshold %.9g'%cut)
for mode,c0 in [('local',1),('joint',1),('joint',.5)]:
    # If reported C ≤ c0 |G| (joint) or c0 |G1 G2| (independent)
    scores=[];needs=[]
    for launch,hold,C,err in rows:
        A=rate*hold/1000
        cap=c0/(1+A) if mode=='local' else c0/sqrt(1+2*A)
        Z=(C-cap)/err
        low=max(0,(C-cut*err)/c0)
        need=A*low/(1-low) if mode=='local' else 2*A*low**2/(1-low**2)
        scores.append((Z,launch,hold,cap,C,err))
        needs.append((need,hold,launch))
        if mode=='local':
            print('T %.6g t %.6g cap %.9g observed %.9g z %+.7g'%(launch,hold,cap,C,Z))
    mx=max(scores)
    print('%s c0 %.2g fail %d peak z %.9g launch %.6g t %.6g cap %.9g obs %.9g sigma %.9g'%(mode,c0,sum(x[0]>cut for x in scores),*mx))
    print('max necessary information multiple %.9g hold %.7g launch %.6g'%max(needs))
    print('adjusted Gaussian p upper %.8g log profile ceiling vs passive (diagonal) %.8g'%(min(1,len(rows)*.5*erfc(mx[0]/sqrt(2))),-.5*fsum(max(0,z[0])**2 for z in scores)))
# Direct enumeration through all strings with a nonlinear wrapped readout.
checks=0
for n,r0,angle in product(range(1,10),(.1,.3,.6),(.02,.6,2.1)):
    def evalp(p):
        v=s=0j
        for bits in product((0,1),repeat=n):
            k=sum(bits)
            z=cexp(1j*angle*(k*k+bits[-1]-2*bits[0]))
            wt=p**k*(1-p)**(n-k)
            v+=wt*z
            s+=wt*z*(k-n*p)/(p*(1-p))
        return v,s
    v,s=evalp(r0)
    assert abs(s)**2<=n/(r0*(1-r0))*(1-abs(v)**2)+1e-10
    assert abs(v)**2*(1+(s/v).imag**2*r0*(1-r0)/n)<=1+1e-11
    assert abs((evalp(r0+1e-5)[0]-evalp(r0-1e-5)[0])/2e-5-s)<1e-7
    checks+=1
print('enumerated score models',checks)
# Sharp example at a symmetric Bernoulli point: two phasors with opposite angles.
for a in (.1,.5,1.1):
    V=cos(a)
    d=2*tan(a)
    assert abs(V*V*(1+d*d/4)-1)<1e-14
print('one-bit equality at r=.5 checked')
# Sharper JOINT bound by thinning to a simple symmetric random walk.
# K1−K2 has variance 2 n r(1−r). No Gaussian approximation to flags.
for ell in range(201):
    exact=sum(comb(ell,k)*abs(2*k-ell) for k in range(ell+1))/2**ell
    j=(ell+1)//2
    assert abs(exact-2*j*comb(2*j,j)/4**j)<1e-12
    assert exact<=sqrt(2*(ell+1)/pi)
print('201 simple walk identities checked')
jj=[]
for launch,hold,C,err in rows:
    n=floor(hold*.001/dt)
    variance=2*n*r*(1-r)
    psi=2*n*theta
    wallis=sqrt(2*(variance+1)/pi)/(r*(1-r)*psi)
    old=1/sqrt(1+2*rate*hold/1000)
    bound=min(old,wallis)
    z=(C-bound)/err
    low=max(0,C-cut*err)
    allowable=min(wallis/low if low else inf,sqrt((1/low**2-1)/(2*rate*hold/1000)) if low else inf)
    jj.append((z,hold,launch,C,err,bound,allowable))
    if z>cut:print('joint sharp hold %.6g launch %.5g cap %.9g obs %.9g err %.9g z %.7g slope <= %.9g'%(hold,launch,bound,C,err,z,allowable))
print('joint sharp number',sum(x[0]>cut for x in jj),'peak z %.9g min slope ceiling %.10g adjusted p upper %.9g'%(max(jj)[0],min(x[-1] for x in jj),len(jj)*.5*erfc(max(jj)[0]/sqrt(2))))
# Unequal arm check. Upper arm sees a slightly smaller terrestrial load.
# Slope for veto parameters r1+z and r2-z must be 2 n theta in magnitude.
asym=[]
for launch,hold,C,err in rows:
    n=floor(hold*.001/dt)
    r1=r
    r2=-expm1(-9.8*6.37e6/c**2/(1+83e-6/6.37e6))
    # Inflate I to cover any height between 0 and 83 micrometres.
    Imax=2*n/(r2*(1-r2))
    Imin=2*n/(r1*(1-r1))
    B=1/(sqrt(Imin)*r2)
    eps=1e-5
    maha=sqrt(2/pi)+eps+(1+sqrt(8/pi))*B/(2*eps*eps)
    assert B<1e-15 and maha<.798
    d=2*n*theta/sqrt(Imax)
    v=min(1/sqrt(1+d*d),.798/d)
    z=(C-v)/err
    sl=.798/d/(C-cut*err) if C>cut*err else inf
    asym.append((z,hold,launch,C,err,v,sl))
    if z>cut:print('unequal hold %.6g launch %.5g cap %.9g z %.7g max required-slope fraction %.9g'%(hold,launch,v,z,sl))
print('unequal number',sum(x[0]>cut for x in asym),'peak z %.9g family p upper %.9g strongest slope bound %.9g'%(max(asym)[0],len(rows)*.5*erfc(max(asym)[0]/sqrt(2)),min(x[-1] for x in asym)))
