from flint import arb,ctx
import numpy as np
ctx.prec=160
rng=np.random.default_rng(344112)
def fmt(x):return x.str(10)
ell=arb('1.616255e-35')/3
for scale,ap in [('1','.001'),('1e-15','1e-15')]:
    L=arb(scale);k=arb(ap)/L;ang=k*k/4
    K=(L/ell)**2
    for r in (0,1):
        I=ang*k/4*(1+k*arb(r+1)/(r+2))
        S=ang*k/4*(r+1)**2*(1/arb(2*r+1)+k/(2*r+2))
        J=ang*k*k*(1+k)**2/64
        J2=J*(r+1)**2/(2*r+1)
        assert I>J
        U=(S.sqrt()+(2*J2).sqrt())**2
        a=10**6*S/I**2
        b=2*10**6*U/(I-J)**2
        assert b>2 and b*b*(I-J)**2>2*10**6*arb(1).exp()*J2
        e=(S/K).sqrt()/I;f=(U/K+(2/K).exp()*J2/K**2).sqrt()/(I-J)
        print('L ramp K0 K1 kappa0/ell^-2 kappa1/ell^-2 directRSD massiveBound',scale,r,*[fmt(v) for v in (a,b,a/K,b/K,e,f)])
with open('counts.dat','w') as out:
    for dose in [.25,1e6]:
        n=rng.poisson(dose,2048)
        for x in n: print(int(x),file=out)
        print('dose empty meanR rmsR quantiles',dose,sum(n==0),' '.join('%.9g'%x for x in [np.mean(n/dose),np.mean((n/dose-1)**2)**.5,*np.quantile(n/dose,[.025,.975])]))
