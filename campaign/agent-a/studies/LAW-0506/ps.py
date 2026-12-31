"""Orthopositronium cycle test. Frequencies in MHz, rates in 10^6 / s."""
from math import hypot, exp, pi, cos, e, sqrt, log
from statistics import NormalDist
from decimal import Decimal as D, localcontext

ainv=137.035999206
alpha=1/ainv
g=7.0401
sg=hypot(.0006,.0009)
nu=1233607216.4
snu=3.2
gQ=7.039972
nuQ=1233607222.12
R=g/nu
sR=R*hypot(sg/g,snu/nu)
sMax=R*(sg/g+snu/nu)
RQ=gQ/nuQ
sQ=RQ*hypot(.000011/gQ,.58/nuQ)
c=64*(pi*pi-9)/27
R0=c*alpha**4
assert abs(2*(pi*pi-9)*alpha**6/(9*pi)/(3*alpha**2/(32*pi))/R0-1)<1e-14
print("R measured %.11g sigma %.9g worst %.9g rel_ppm %.8g"%(R,sR,sMax,1e6*sR/R))
print("cycles %.10g sigma %.8g"%(1/R,sR/R**2))
print("R tree %.11g ratio %.9g fractional_R_shift_needed %.9g alpha_inverse_needed %.10g"%(R0,R0/R,R/R0-1,(c/R)**.25))
print("R bound_QED %.11g theory_part %.8g residual_ppm %.8g"%(RQ,sQ,(RQ/R-1)*1e6))
for tag,f,df,h,dh in [('Kataoka_Fee',g,sg,nu,snu),('Kataoka_Borges',g,sg,1233607224.1,6.0),('Vallery',7.0404,hypot(.001,.0008),nu,snu),('JPET_stat',7.04,.006,nu,snu)]:
    r=f/h
    sr=r*hypot(df/f,dh/h)
    print(tag,"R %.10g z_tree %.7g z_QED %.7g"%(r,(R0-r)/sr,(RQ-r)/hypot(sr,sQ)))
print("log L_tree/L_QED %.8g"%(((RQ-R)**2-(R0-R)**2)/(2*sR**2)))
nd=NormalDist()
z=nd.inv_cdf(.9875)+nd.inv_cdf(.9)
print("absolute se sufficient %.8g fractional departure 90pct design %.9g"%((R0-RQ)/z,hypot(sR,sQ)*z/RQ))
print("trials/arm phase RMS <1 from counting %.10g"%(2*(e-1)*(2*pi/R)**2))
# Equal initial superposition, no extra dephasing. Durations expressed in
# dimensionless ground lifetimes, differential offsets in clock cycles.
r=1/8
def parity(j,k):
    u=1+j*R
    v=1+k*R
    a=exp(-.5*(u+r*v))
    b=exp(-.5*(v+r*u))
    co=cos(2*pi*(j-k))
    p=(a*a+b*b+2*a*b*co)/4
    m=(a*a+b*b-2*a*b*co)/4
    loss=1-p-m
    assert min(p,m,loss)>-1e-15
    return p,m,loss
for tag,choices in [('shared',[(1,1),(-1,-1)]),('independent',[(1,1),(-1,-1),(1,-1),(-1,1)]),('opposite',[(1,-1),(-1,1)])]:
    for i in (0,1):assert sum(q[i] for q in choices)==0
    p,m,l=[sum(vals)/len(choices) for vals in zip(*(parity(j/4,k/4) for j,k in choices))]
    print(tag,"P_plus %.9f P_minus %.9f missing %.9f"%(p,m,l))
    if tag=='independent':assert abs(p-m)<1e-14
    if tag=='shared':assert m<1e-14
    if tag=='opposite':assert p<1e-14
# Exact match of all joint population records for either input level,
# including decay losses. The four offsets are 0,1/2,1,3/2 cycles.
with localcontext() as ctx:
    ctx.prec=60
    x=(-D(str(R))/2).exp()
    y=(-D(str(R))*D(r)/2).exp()
    p=[x*y,x+y+x*y,1+x+y,D(1)]
    p=[a/sum(p) for a in p]
    d=[(-1)**i*di for i,di in enumerate(p)]
    for zeta in (D(1),x,y):
        assert abs(sum(di*zeta**i for i,di in enumerate(d)))<D('1e-50')
    for sign in (1,-1):
        J=[[a*b*(1+sign*(-1)**(i+j)) for j,b in enumerate(p)] for i,a in enumerate(p)]
        assert all(min(row)>=0 and abs(sum(row)-p[i])<D('1e-50') for i,row in enumerate(J))
        u=[1+D(i)*D(str(R))/2 for i in range(4)]
        s=D(0); q=D(0)
        for i,U in enumerate(u):
            for j,V in enumerate(u):
                a=(-(U+D(r)*V)/2).exp()
                b=(-(V+D(r)*U)/2).exp()
                s+=J[i][j]*(a*a+b*b)/2
                q+=J[i][j]*a*b*(-1)**(i+j)
        print("population_matched",sign,"Pplus %.10f Pminus %.10f double_survival %.10f conditional_parity %.9f error %.7g"%((s+q)/2,(s-q)/2,s,q/s,(1-sign*q/s)/2))
        if sign==1:save=s,q
        else:assert abs(save[0]-s)<D('1e-49') and save[1]-q>D('.64')
# Exact conservative count threshold for a fair parity null.
# Success threshold = eight like, predeclared positive signs among first
# eight double-survival events. Missing doubles count as no decision.
from math import comb
for n in range(8,100):
    power=sum(comb(n,i)*float(s)**i*(1-float(s))**(n-i) for i in range(8,n+1))
    if power>=.90:
        print("perfect readout, fair parity null size <= %.9f attempts %d power %.8f"%(2**-8,n,power))
        break
