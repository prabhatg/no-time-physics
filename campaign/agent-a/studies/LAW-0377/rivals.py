"""Post-score adversarial checks. All stochastic probabilities conditional on today's endpoint."""
from flint import arb as R,ctx
from pathlib import Path
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import census as cc
ctx.prec=256
def out(*args):
    print(*(x.str(13) if isinstance(x,R) else x for x in args))
def tiny(x): assert abs(x)<R('1e-50'),x
pi=R.pi()
V0=cc.V0
q0=R(0)
coefs=[]
for z,_,_,D,S,_ in cc.raw:
    q=V0/cc.volume(z)-1
    b=R('.3')*(1+z)**3+R('.7')
    lo,hi=(D-3*S)*b.sqrt(),(D+3*S)*b.sqrt()
    out('z, allowed common scale at zero noise',z,lo,hi)
    assert lo<R('29.5')<hi
    if q0>0:
        width=((cc.d+3*cc.sd)/(D-3*S))**2-((cc.d-3*cc.sd)/(D+3*S))**2
        coefs.append(width/(2*pi*(q-q0)).sqrt())
    q0=q
lam=R('.0001')
out('last q, no-jump probability, excess kurtosis',q,(-lam*q).exp(),1/(lam*q))
assert (-lam*q).exp()>R('.95')
# First innovation CDF discrepancy costs eps by monotonicity after clipping.
# The later interval probabilities each cost at most 2 eps.
for C in [1,4]:
    alpha=96*pi**2/C
    A=alpha*cc.conv
    out('C, Das alpha, geometric alpha / (8pi x .02)',C,alpha/(8*pi),alpha/(8*pi*R('.02')))
    for eps in map(R,['0','.001','.01','.05']):
        coeff=[R(1)]
        for k in coefs:
            coeff=[a*k+b*2*eps for a,b in zip([R(0)]+coeff,coeff+[R(0)])]
        # E[max(0,Z)^j] for j=0 (constant term),1,...5
        moment=[R(1),1/(2*pi).sqrt(),R('.5')]
        for j in range(3,6):moment.append((j-1)*moment[-2])
        from math import comb
        total=eps
        for j,a in enumerate(coeff):
            total+=a*sum(comb(j,i)*(cc.b1/A)**(j-i)*cc.q1.sqrt()**i*moment[i] for i in range(j+1))
        out('cdf tolerance, box upper',eps,total)
        if eps.is_zero():assert total<R('.0007')
# Adversarial shared supports and symmetric setting-dependent slopes.
u,v,L=R('.7'),R('.7002'),9
def J(x): return x.sinh()/x
p=[((v-u)*L/2).exp()*J(i*u)/J(i*v) for i in range(1,4)]
out("charge ratios",*p)
for i,a in enumerate(p,1):
    for j,b in enumerate(p,1):
        tiny(a*b*J(i*v)*J(j*v)*(-L*v).exp()-J(i*u)*J(j*u)*(-L*u).exp())
out('displacement and force ratios', (u-v).exp(),(1+L*v)/(1+L*u))
# Normalize lambda^2 so f(9)=.1, and vary it only away from calibration.
for l in range(7,12):
    f0=R('.1')*9/l*((9-l)*u).exp()
    f=f0*(1+R('.01')*(l-9)**2)
    assert 0<f<1
    for i in range(1,4):
        for j in range(1,4):
            a,b=J(i*u),J(j*u)
            x,y=a+f*b,b+f*a
            tiny((x*x+y*y-2*f*x*y)/(2*(1-f*f))-a*x-b*y+(a*a+b*b)/2+f*a*b)
    out('step, support f, ratio',l,f,f/f0)
ctx.prec=640
hc=R('6.62607015e-34')*299792458/(2*R.pi()*R('1.602176634e-19'))
for u in [R('1e-20')*R('.01')/hc,R('.7')]:
    d=J(2*u)-J(u)
    X=2*(R('.28898')*R('1e-6'))**2*d*d*(-9*u).exp()
    force=X*(1+9*u)*R('6.67430e-11')*R('.01')**2/R('.09')**2
    out('mass eV, u, X, force N',u*hc/R('.01'),u,X,force)
    assert force>0
