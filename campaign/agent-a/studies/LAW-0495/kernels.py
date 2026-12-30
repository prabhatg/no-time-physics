"""Exploratory passive alternatives to a one-pole carried charge."""
from math import sin,cos,pi,sqrt,exp,fsum,expm1
from score import me,hb,q,value,err,c
Tc=hb/me
b1=2*pi*2.799249110e10*.9421
b2=c*sqrt((91e9/me)**2-1)/value('bend')
def sinc(x):return sin(x)/x if x else 1.
def pole(x):return 1/(1+x*x)
# For passive decreasing densities, a box width L contributes
# mean lag L/2, loss ratio sinc^2(b L/2) per unit of mean.
for b,label,cap in [(b1,'track +3 errors',(value('track')+3*err('track'))*q/value('reference')),
                    (b2,'conditional tune band',(1+value('band'))*q)]:
    short=cap/sinc(.5)**2
    print('%s b %.9g/s width %.9g s short fraction of lag <= %.10g long fraction >= %.10g'%(label,b,1/b,short,1-short))
    assert short<.006
# Equal mean T_c. Ordinary short charged scale plus a tiny 1-microsecond component.
slow=1e-6
fast=q*Tc
eps=(Tc-fast)/(slow-fast)
assert abs((1-eps)*fast/Tc+eps*slow/Tc-1)<1e-14
print('retained 1 us tail weight %.10g'%eps)
for b,g in [(b1,1+30000/me),(b2,91e9/me),(1e5,2.)]:
    scale=((1-eps)*fast*pole(b*fast)+eps*slow*pole(b*slow))/Tc
    A=(1-eps)*(b*fast)**2*pole(b*fast)+eps*(b*slow)**2*pole(b*slow)
    print('b %.10g ratio to Lienard %.10g R-1 %.10g'%(b,scale/q,(g*g-1)*A))
# Same low-frequency coefficient, split into an instantaneous fraction 1-q
# and one exponential with lag Tc, versus a full exponential with lag q*Tc.
for x in (1e-5,.1,1,10):
    for weight,t in [(q,1),(1,q)]:
        print('bTc %.6g w %.9g relative power %.9g normalized shift %.9g'%(x,weight,pole(x*t),weight*(x*t)**2*pole(x*t)))
# frequency-integrated weight from normalized loss h/p^2/b^2
from math import atan
for w,t in ((1,1),(.17,.03),(.001,12)):
    for N in [1000,3000,9000]:
        # substitution b=tan(v) to cover positive frequency axis
        dv=pi/(2*N)
        a=fsum(w*t/(cos((i+.5)*dv)**2+t*t*sin((i+.5)*dv)**2)*dv for i in range(N))
        assert abs(2*a/pi-w)<1e-10
    print('dissipative integral %.9g recovered weight %.10g'%(a,2*a/pi))
# finite weak drive with switching envelopes. At resonance of a rectangular
# kernel the steady loss can vanish, not at an incommensurate second drive.
for b in [1,sqrt(2)]:
    print('box check b %.8g radial %.10g fractional loss %.10g'%(b,sinc(2*pi*b),sinc(pi*b)**2))
# identical small-b slopes. Test how much instantaneous inertia is hidden.
for x in [.1,1,4]:
    v=[-expm1(-x),min(x/2,1),q*(-expm1(-x*q))]
    print('L/(qTc) %.3g H/(2A) short %.8g box %.8g mixed %.8g'%(x,*v))
