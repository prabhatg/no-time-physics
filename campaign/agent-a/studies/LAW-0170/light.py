"""Free Maxwell field in a local inertial frame. One-sided per-component SI PSD."""
from flint import ctx,arb as A
ctx.prec=200
pi=A.pi();c=A(299792458);h=A('6.62607015e-34');e=A('1.602176634e-19')
mp=A('1.67262192369e-27');me=A('9.1093837015e-31')
eps=A('8.8541878128e-12');kb=A('1.380649e-23')
D=A('3.711911458e-9')
E=2*D*(mp/e)**2
fc=A(17845000)
k=lambda energy:energy*e/h
cap=A('3.2e-11')
u=3*eps*E
U=A('2.5e-11')/A('.69991')*e/(A('1.973269804e-7')**3)
def band(lo,hi,col):
 return fc*((hi/fc).atan()-(lo/fc).atan()) if col else hi-lo
def show(label,*xs):print(label,*[A(x).str(9) for x in xs])
show('one-sided PSD, rms/rtHz, critical SI',E,E.sqrt(),U)
show('1 axis proton,electron,ratio, common-charge heating W/kg (p,e)',D,D*(mp/me)**2,(mp/me)**2,3*D/2,3*D*(mp/me)**2/2)
for col in (False,True):
 dep=u*(pi*fc/2 if col else k(30000))
 ratio=dep/U
 delta=u*band(k(3000),k(20000),col)
 flux=delta*c/(4*pi)*(pi/180)**2*1000
 show('colored='+str(col)+' total J/m3, fraction, band J/m3, intensity, ratio',dep,ratio,delta,flux,flux/cap)
 if col:assert flux<cap
 else:
  assert flux>cap
  show('white D cap, white photon equivalent trap heating cap',D*cap/flux,D*mp/(h*(fc-10000))*3600*cap/flux)
 for freq in (fc,k(10),k(3000)):
  L=1/(1+(freq/fc)**2) if col else A(1)
  n=u*L*c**3/(8*pi*h*freq**3)
  show('Hz, L, occupation, brightness K (RJ)',freq,L,n,n*h*freq/kb)
  if freq==fc:show('penetrating E ratio to BASE reference and quanta/hr',L*E/A('7.5e-20'),L*D*mp/(h*(fc-10000))*3600)
show('density cap Hz, energy eV',U/u,h*U/(u*e))
# Maximum Lorentzian width which passes integrated ceiling.
def err(x):
 w=A(x)
 s=w*((k(20000)/w).atan()-(k(3000)/w).atan())
 return s*u*c/(4*pi)*(pi/180)**2*1000-cap
lo=A(1);hi=A('1e20')
for i in range(145):
 t=(lo+hi)/2
 if err(t)>0:hi=t
 else:assert err(t)<0;lo=t
show('limiting width Hz eV',lo.union(hi),lo.union(hi)*h/e)
# Pair and spatial radio covariance
for R in (A('.376'),c/(2*fc),A('5.29e-11')):
 a=2*pi*fc*R/c
 j0=a.sin()/a
 j2=(3/a**2-1)*j0-3*a.cos()/a**2
 rL=j0+j2;rT=j0-j2/2
 show('baseline, longitudinal mismatch, transverse mismatch',R,1-rL,1-rT)
 assert 0<rL<1 and -1<rT<1
# B review constant-rate 99% degradation control. Exact root by monotonicity.
lo=A(1);hi=A(12)
for i in range(130):
 t=(lo+hi)/2
 if (-t).exp()*(1+t+t*t/2)>A('.01'):lo=t
 else:hi=t
for lam,R in ((A('.0007'),A('2.090392')),(A('.00002'),A('1.706442'))):
 t=lo.union(hi)/R
 show('cascade duration H^-1, lambda for 1/H and .01/H',t,lam*t.sqrt(),10*lam*t.sqrt())
