import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
 import audit as a
from audit import A,show,check
kb=A('8.617333262e-14')
N=87
m=N*a.m0
kN=a.factor*m**3*(m/a.M)**(A(8)/3)
k0=a.factor*a.m0**3*(a.m0/a.M)**(A(8)/3)
rate=A('5e-7')
show('Rb m, k, constituent k',m,kN,k0)
for name,k in [('atom',kN),('independent',N*k0),('aligned',N*N*k0)]:
 dE=3*k/(a.hb*m*kb)
 show(name+' K/s injection, Kelvin in 0.3s, effective C/kB needed, dT/dt at 12kB',dE,dE*3/10,dE/rate,dE/12)
dE=3*kN/(a.hb*m*kb)
show('fraction at 12kB, minimum T boost',12*rate/dE,(dE/(12*rate))**(A(3)/11))
assert dE>12*rate and N*N*k0<kN/1000
check('thermal rate',a.K>1000,a.U>=1/50,a.V<=12,a.K*a.U<=a.V)
show('k_atom/max k_CM',kN/(N*N*k0))
check('composite variance',a.U>1,a.K>0,a.U**17*a.K**3<=(a.U**2*a.K)**3)
