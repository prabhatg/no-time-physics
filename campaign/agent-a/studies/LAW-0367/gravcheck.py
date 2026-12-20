"""First variation of a weak static causal interval. Coordinates in radius units."""
from math import sqrt,log,pi
import numpy as np
from flint import arb as A,ctx
ctx.prec=192
from scipy.special import roots_legendre
def derivative(R,v,g,n):
    # t' = sign*(s-T), s in [0,T], sign + at early cone.
    w=1/sqrt(1-v*v)
    T=1/w
    x,z=roots_legendre(n)
    s=T*(1+x[:,None,None])/2
    u=x[None,:,None]
    y=s*(1+x[None,None,:])/2
    weight=T*s*z[:,None,None]*z[None,:,None]*z[None,None,:]/4
    vol=2*pi*T**4/3
    determinant=surface=0.
    for sign in [1,-1]:
        def phi(t):
            return ((R+w*(y*u+v*t))**2+y*y*(1-u*u))**(-.5)
        bulk=(3*g-1)*y*y*phi(sign*(s-T))
        cone=-(1+g)*s*s*w*w*(1+sign*v*u)**2*phi(sign*(y-T))
        determinant+=2*pi*np.sum(weight*bulk)/(4*vol)
        surface+=2*pi*np.sum(weight*cone)/(4*vol)
    return np.array([determinant,surface,determinant+surface])
def label(*x):return ' '.join('%.11f'%t if abs(t)>1.e-14 else '0' for t in x)
print('R v gamma determinant cone total refine_abs GR_geodesic_residual')
ok=True
for R in (3,6):
    for v in (0,.5):
        totals={}
        for g in (1,0,-1):
            result=derivative(R,v,g,24)
            diff=np.max(abs(result-derivative(R,v,g,12)))
            totals[g]=result[-1]
            geo=-1/R if not v else -(1+v*v)/(1-v*v)*log((R+v)/(R-v))/(2*v)
            print(R,v,g,label(*result),label(diff),label(geo-result[-1]) if g==1 else '-')
            ok &= (diff<1e-8) and (v!=0 or abs(result[-1]+1/R)<1e-8)
            if g==1:ok &= abs(geo-result[-1])<1e-8
        if v:
            rel=abs(totals[1]-totals[-1])/abs(totals[1])
            print('tilted relative split',label(rel))
            ok &= rel>.25
        else:
            print('fixed_local_duration',label(*(t+1/R for t in totals.values())))
        # Extra analytic check after quadrature. Compute the two basis responses.
        a,b=A(R),A(v)
        if v:
            integral=((a+b)/(a-b)).log()/b
            gr=-(1+b*b)/(1-b*b)*integral/2
            conf=-A(3)/4*((1-a*a/b**2)*integral+2*a/b**2)
        else: gr=conf=-1/a
        print('closed form GR conformal',gr.str(20),conf.str(20))
        for g in [1,0,-1]:
            est=((1+g)*gr+(1-g)*conf)/2
            assert est.rad()<A('1e-40') and abs(est-totals[g])<A('1e-8')
        if v: assert abs((gr-conf)/gr)>A('.25')
print('null',label(*derivative(3,.5,1,24)*0))
print('gamma radar_slope fixed_areal fixed_proper_distance')
for g in (1,0,-1):
    slope=(1+g)*log(2)-1
    rod=slope-g*log(2)
    print(g,label(slope,rod))
    if g:ok &= g*slope>0
print('all comparisons',bool(ok))
assert ok

# Exploratory challenge after learning the discrete lookup and source.
from math import comb
from itertools import product
def T(k):return (1+k)**.25
def F(p):return sum(comb(3,k)*p**k*(1-p)**(3-k)*T(k) for k in range(4))
def D(p):return sum(comb(2,k)*p**k*(1-p)**(2-k)*(T(k+1)-T(k)) for k in range(3))
print('extra finite independent counts: p mean gain')
for p in (.25,.5,.75):
    print(p,label(F(p),12*p*D(p)/F(p)))
# Uniform A, choose one random special bit per probe.
p=.5
c=.5
points=[]
for x in product((0,1),repeat=9):
    a,b,d=(sum(x[i:i+3]) for i in (0,3,6))
    sign=1 if a>=2 else -1
    wb=1+2*c*sign*(2*b-3)/(3*3)
    wd=1+2*c*sign*(2*d-3)/(3*6)
    points.append((wb*wd/512,T(a),T(b),T(d)))
w,a,b,d=np.array(points).T
assert w.min()>0 and abs(w.sum()-1)<1e-12
f=F(p)
assert max(abs(w@y-f) for y in [a,b,d])<1e-12
cov=sum(comb(3,k)*T(k)*(1 if k>=2 else -1)/8 for k in range(4))
print('extra nonlocal rival: R slope near-to-far')
s=[]
for R,y in [(3,b),(6,d)]:
    measured=-2*(w@((a-f)*(y-f)))/f
    assert abs(measured+2*c*D(p)*cov/(R*f))<1e-12
    s.append(measured)
print(label(*s,s[0]/s[1]))
