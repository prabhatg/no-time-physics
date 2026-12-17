"""Sensitivity calculation, indicative inputs only. All energies in GeV."""
from math import pi,sqrt
mp,mK=0.93827,0.49368
hbar=6.582119569e-25 # GeV s
year=365.25*86400
alpha=1/30
hadron=0.10 # illustrative GeV^2
A=1 # illustrative matching/running factor
Cmax=sqrt(hbar/(year*1e34)*32*pi/mp)/(1-(mK/mp)**2)/hadron
print('effective four-fermion cutoff coefficient GeV^-2 %.6g'%Cmax)
def benchmark(Mc,ratio,msoft,y):
 M=Mc*ratio
 loop=A*alpha/(4*pi*msoft)
 C6=abs(y)*loop/M
 tau=hbar/(year*mp/(32*pi)*(1-(mK/mp)**2)**2*(hadron*C6)**2)
 bound=Cmax*M/loop
 print('Mc %.4g rho %.4g soft %.4g y %.4g C6 %.6g tau_yr %.6g max_y %.6g'%(Mc,ratio,msoft,y,C6,tau,bound))
 assert (tau>=1e34)==(abs(y)<=bound)
 return tau
a,b,c=[benchmark(2e16,1,s,1e-6) for s in (1e4,1e5,1e6)]
assert a<1e34<c
for r in (0.1,10):benchmark(2e16,r,1e5,1e-6)
print('CKM central-value illustrative factor',0.0411/2)
