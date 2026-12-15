"""Certified bare oscillator vacuum, energies in rest-mass units."""
from flint import arb as A,ctx

def report(k,x):
    assert x.rel_accuracy_bits() >= 64
    print(' ',k,x.str(13))

def sea(W,L):
    ctx.prec=1536
    a=2*A.pi()/W
    b=2*A.pi()/L
    h=2*(b/2).sin()
    M=3*(2+a.cosh())
    print('W',W,'L',L)
    p=[i*b for i in range(L)]
    w=[]; J=[]; D=[]
    for i,t in enumerate(p):
        s,c=t.sin_cos()
        z=2+c
        C=M/z-2
        g=(C*C-1).sqrt()
        u=M*s/z**2
        v=M*(c+2*s*s/z)/z**2
        w.append(C.acosh()/a)
        J.append(u/(a*g))
        D.append((v-C*u*u/(g*g))/(a*g))
        assert (i==0 and w[i].contains(1)) or w[i]>1
    twist=sum((M/(2+(t+b/2).cos())-2).acosh()/a for t in p)-sum(w)
    curve=sum(D)/L**2
    for k,x in [('Delta(pi)',twist),('d2E/dFlux2',curve)]:
        report(k,x)
        assert 0<x<A('1e-40')
    K=[x*x for x in w]
    for q in (0,1):
        left=[]; right=[]; slope=[]; unit=[]
        for i,x in enumerate(w):
            if q==0:
                source=J[i]*J[i]/x
                contact=D[i]+source
                pair=2*x
            else:
                j=(i+1)%L
                pair=x+w[j]
                contact=(K[j]+K[i-1]-2*K[i])/(2*h*h*x)
                source=(K[j]-K[i])**2/(2*h*h*x*w[j]*pair)
            left.append(contact); right.append(source)
            slope.append(a*source/pair**2)
            unit.append(a*source/(pair**2+1))
        seagull,sub,Z,F=(sum(vals)/L for vals in (left,right,slope,unit))
        print(' axial index',q)
        for k,x in [('contact',seagull),('pair',sub),('Z',Z),('finite',F)]:
            report(k,x)
        assert seagull>0 and sub>0 and Z>F>0
        residual=seagull-sub-(0 if q else curve*L)
        assert residual.contains(0) and abs(residual)<A('1e-30')
    for d in (1,8):
        wt=[(d*t).cos() for t in p]
        assert sum(wt).contains(0)
        kd=sum(z*k for z,k in zip(wt,K))/L
        report(f'K({d})',kd)
        for time in (0,a/2):
            real=imag=A(0)
            for x,z in zip(w,wt):
                s,c=(x*time).sin_cos()
                real+=c*z/(2*x)
                imag-=s*z/(2*x)
            response=4*real*imag/L**2
            if time==0:
                assert response.is_zero()
            else:
                report(f'ret({d})',response)
                assert abs(response)>A('1e-25')
for W,L in [(8,384),(8,512),(8,768),(16,768)]:
    sea(W,L)
