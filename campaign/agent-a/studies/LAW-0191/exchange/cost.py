"""Independent derivatives and checks using mpmath, calibration costs."""
import mpmath as mp
from boost import symbol,prove,masses,R
mp.mp.dps=55
def energy(m,q,eta):
    t=[mp.sin(x/2)**2 for x in q]
    b=mp.fprod([1-2*u/3 for u in t])
    return 2*mp.asinh(mp.sqrt((m*m+mp.mpf('1.5')*(1-b)+4*eta*sum(t))/b))
def gate(m0,eta):
    m=mp.mpf(m0)
    M=2*mp.asinh(m)
    S=mp.sinh(M)
    C=mp.cosh(M)
    a=((C+2)/6+2*eta)/S
    b=((C+2)/72+mp.mpf(eta)/3-C*a*a/2)/S
    d=-eta/(6*S)
    r=R(m0)
    ma=2*r.asinh()
    mx=0.
    for l in (1,2):
        F=lambda x:energy(m,[x/mp.sqrt(l)]*l+[0]*(3-l),eta)
        assert abs(mp.diff(F,0,2)/2-a)<mp.mpf('1e-42')
        assert abs(mp.diff(F,0,4)/24-b-d/l)<mp.mpf('1e-42')
        for ratio in (.5,1,2):
            x=M*ratio/2
            t=x/mp.sqrt(l)
            _,w,H=symbol(ma,ma*R(ratio)/(2*R(l).sqrt()),R(eta),l)
            V=mp.diff(F,x)
            vals=[V**2,mp.diff(F,x,2)]
            if l==2:vals.append(mp.diff(lambda z:energy(m,[t+z/mp.sqrt(2),t-z/mp.sqrt(2),0],eta),0,2))
            while len(vals)<4:vals.append(mp.diff(lambda z:energy(m,[t]*l+[0]*(2-l)+[z],eta),0,2))
            mx=max(mx,max(abs(float(y)-float(a0)) for y,a0 in zip(vals,[w]+H)))
            assert w<(1-(ma*R(ratio))**2/48)**2
            assert mp.diff(F,x)<1-(2*x)**2/48
            # Same momentum single particle test at twice P/2
            charged=mp.diff(F,2*x)
            if eta and ratio==2:assert charged>1
            else:assert charged<1-(2*x)**2/48
    assert mx<1.e-10
    Rfull=(4*M*(8*a**3+5*b+3*a*d)-6*a*a)/(48*a*a)
    Rinst=(4*M*(5*b+3*a*d)-6*a*a)/(48*a*a)
    print('m %s eta %.3f c1sq %.12f recoil_coeff %.12g static_coeff %.12g Hess_err<1e-10'%(m0,eta,2*M*a,Rfull,Rinst))
    if eta==0:
        for A in [1/32,1/16,1/8]:
            B=A*A/(8*a)
            a0=4*a/A
            L=4*mp.pi/M
            print('  alpha %.5f gap %.10g onepctTime %.10g radius %.10g L200atP=M %.10g L/radius %.10g'%(A,B,100/B,a0,L,L/a0))
for eta in (0,.125):
    for m in masses:gate(m,eta)
