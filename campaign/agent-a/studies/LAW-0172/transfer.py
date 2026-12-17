"""Conditional components. Every row is a separate calculation. No summing spectra."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from joint import wake,F
    import model as m
    import thermal.thermal as th
from collision import power,report,A,ctx
import numpy as np
ctx.prec=180
P=A.pi()
f0=17845000
edge=m.mass*m.ar/(4*P*m.hb)
def iso(f):
    f=A(f)
    return 12*m.K*m.q/(edge*f*f)*(1-f/edge)**2 if hasattr(m,'q') else 12*m.K*(m.mass**2/(8*P**2*m.M**2))/(edge*f*f)*(1-f/edge)**2
def components(f):
    r=A(f)/f0
    ret={}
    for z in ['.1','1','10']:
        ret['flight-'+z]=power((r*A(z)).mid().str(28,radius=False))
    for law in ['Gamma','Two','Gauss']:
        ret[law]=power(r.mid().str(28,radius=False),None,1,'res'+law)
    # first hard splitting used as stopping benchmark only
    gw=th.gW2
    qhat=sum(gg*c/(4*P)*(11*gg/6)*(1+6/(11*gg)).log() for gg,c in [(th.gY2,A(1)/4),(gw,A(3)/4)])
    z=th.k/(th.alpha*(qhat*th.T**3/th.p).sqrt())
    ret['split-proxy']=power((r*z).mid().str(28,radius=False))
    # fixed T_R estimate of viscosity, same as thermal/thermal.py
    w=th.u*r*15*th.Hy/(4*(A('5.25')*P**2/30))
    pref=th.C*th.Hy/th.dec*r*r*((1-th.x)/(1-r*th.x))**2
    ret['thermal-RTA']=pref*th.ang(w)
    for label,t in [('A',F(1,10)),('B',F(4,5))]:
        y,g,_=wake(F(f,f0),t,96)
        ret['wake-'+label]=y
        g=wake(F(5699785178,10**10)*F(f,f0),t,96)[1]
        ret['thermal-'+label]=pref*g
    return ret
p,z,n=f0,675000,10000
d=2*P*(p-n)
freq=[p,2*p,p-n,p+z,2*z,2*10**6,15600000]
data={f:components(f) for f in freq}
ctx.prec=144
print('conditional powers relative to isolated decays, frequencies',freq)
for label in data[p]:
    report(label,*[data[f][label] for f in freq])
def tidal(f):return (2*P*f)**4*iso(f)/10
print('conditional 17.845MHz Sh, f^2 Sh/(100^3 S_i), n_gamma/(Tm)^2, BASE plus/h, 2MHz cross m²/Hz, 15.6MHz disp m/sqrtHz')
for label in ['iso']+list(data[p]):
    def fac(f):return A(1) if label=='iso' else data[f][label]
    heat=3600*(tidal(2*p)*fac(2*p)/(2*d*d)+tidal(p-n)*fac(p-n)/(12*d*d)+tidal(p+z)*fac(p+z)/(8*d*2*P*z))
    sh=iso(p)*fac(p)
    report(label,sh,p**2*sh/(100**3*m.spec(A(100))[2]),A('1.15556946428e-41')*fac(p),heat,A('1.22282146e-77')*fac(2000000),A('5.74816755e-41')*fac(15600000).sqrt())
# Compare horizon growth and the full reversible thermal entropy available.
S=8*P**2*m.M**2/m.rate**2
N=4*P*m.M**2/(m.rate*m.mass)
Sb=4*N*m.mass/(3*m.temp)
report('S, b_R, N, S_bath, S_bath/b_R, per parent required, per parent available',S,4*S,N,Sb,Sb/(4*S),4*S/N,Sb/N)
assert (Sb/(4*S)-m.rate/(6*P*m.temp)).contains(0)
report('probe half-wave metres, tensor L,T',m.C/(2*f0),45/P**4,A(15)/8*(-2/P**2+9/P**4))
