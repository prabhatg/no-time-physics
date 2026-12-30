"""LAW-0495 independent Project 8 audit, SI. Rounded working constants."""
from math import pi, sin, radians, exp
from decimal import Decimal as D, localcontext

e=1.602176634e-19
hbar=6.62607015e-34/(2*pi)
rest_eV=510998.95
E=rest_eV*e
T=hbar/E
alpha=1/137.035999
# Asner et al. arXiv:1408.5362v2 Eq. 2, p.4
fc1=2.799249110e10
obs=1.61
err=.04
ref=1.74
P=ref*1.5/alpha
print('ratio to Larmor %.10g inferred fW %.9g quoted err %.6g free fW %.6g strong fW %.9g'%(1.5/alpha,obs,err,ref,P))
print('suppress to %.8g of strong, or %.8g at +3 quoted errors'%(obs/P,(obs+3*err)/P))
def sample(energy_ev,freq,pitch):
    gamma=1+energy_ev/rest_eV
    w=2*pi*freq*gamma
    x=T*w
    u2=(gamma**2-1)*sin(radians(pitch))**2
    pred=hbar*w**2*u2/(1+x*x)
    rate=freq*pred/(gamma*E)
    return pred,rate,x,u2
def chirp_mhz(fw,energy_ev,f):
    return f*fw*1e-15/((energy_ev+rest_eV)*e)/1e6
K=30000
g=1+K/rest_eV
f=fc1*.9421/g
print('illustrative f %.7g GHz, slopes from reported power obs,err,free,strong MHz/s'% (f/1e9),*['%.8g'%chirp_mhz(z,K,f) for z in [obs,err,ref,P]])
for k,B,p in [(K,.9421,90),(K,.9467-.0082,85),(30477,.9467,90)]:
    ff=B*fc1/(1+k/rest_eV)
    loss,slope,x,u2=sample(k,ff,p)
    print('K %g eV B %.7g T pitch %g x %.8g strong fW %.8g MHz/s %.8g drift per 32.8 us in 30.52 kHz bins %.7g'%(k,B,p,x,loss*1e15,slope*1e-6,slope*32.8e-6/30520))
    # Pure B field consistency. Start near slowly varying solution for R.
    with localcontext() as ctx:
        ctx.prec=68
        z=D(str(x))**2
        b=D(str(u2))
        R=1+z*b
        for _ in range(4):
            R=1+z*b/(R**2+z)
        assert abs((R-1)/(z*b/(1+z))-1)<D('1e-16')
        assert abs(1/(R**2+z)-1)<D('1e-16')
# Fixed 90-degree pitch, uniform reference field. Solve d gamma/dt=-T w^2(gamma^2-1).
q=(g-1)/(g+1)
a=T*(2*pi*fc1*.9421)**2
for label,scale in [('strong',1),('free',2*alpha/3)]:
    b=q*exp(-2*a*scale*.015)
    g1=(1+b)/(1-b)
    print('ideal 15 ms %s final energy %.8g eV frequency change %.9g MHz'%(label,(g1-1)*rest_eV,(g/g1-1)*f*1e-6))
# arXiv:2303.12055 Fig.26a field-shifted K line.
for f in (25.8e9,26e9):
    loss,slope,x,u2=sample(17800,f,90)
    print('K line GHz %.4g strong MHz/s %.8g free MHz/s %.8g factor over plotted 700 MHz/s %.8g'%(f/1e9,slope*1e-6,slope*2*alpha/3*1e-6,slope/7e8))
