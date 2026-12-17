import numpy as np
import sys
sys.argv.append('/dev/null')
# Use thermal tables only
import os
os.chdir("eos")
sys.path.insert(0,os.getcwd())
from flow import bath,M,pi,target
from math import log,exp,sqrt
tr,temp,en,_=bath()
os.chdir("..")
G=1500.;v=1180484.28888;m=5.e-12;C=(M*m)**2;mi=10.7819495619
print('B*, gamma/m, H/m, M/sqrt(B), theta_half, de Sitter frequency, hard momentum')
B=C/tr(en(159.5));gam=mi**3/(64*pi*v*v*m)
print(B,gam,G**2/sqrt(3*C),M/sqrt(B),C/B,sqrt(1+4*B*G**4/C),.4*mi)
def arr(name):
 return np.genfromtxt(name+'.log',names=True,dtype=None,encoding='utf8').view(np.recarray)
g=arr('grid');assert np.all(np.isfinite(g.cold))
a,b=np.split(g,2)
print(b.dtype.names)
for name in ['cold','Tpeak','exit','down','eta','etaLate','bath']:
 x,y=a[name],b[name]
 drift=np.abs(x-y)/np.maximum(abs(y),1.e-30)
 i=np.argmax(drift)
 print(name,'max rel delta',drift[i],b.id[i],'max scaled',max(abs(x-y)/(1+abs(y))))
print('energy, S, Fourier',*(max(abs(v)) for v in (g.error,g.entErr,g.fourierErr)))
mask=(b.Brel>0)&(b.Brel<=16)&(b.c>=.3)&(b.c<=3)&(b.id<=76)
print('primary',b.id[mask],b.id[mask&(abs(b.cold-1)<=.01)])
for i in [46,47,48,49,50,58,62,83,86]:
 row=g[i]
 print(i,'deltaX',row.x10-row.x90,'etaLate',row.etaLate,'peak',row.Tpeak,'xExit',row.exit,'Sratio',row.dilution,'cold',row.cold)
print('crossings central')
for T in [.155,131.7,159.5,170,250,400,495,619]:
 print(T,en(T),tr(en(T))/en(T),tr(en(T))*B/C)
s=arr('stress')
for r in [0,.5,1]:
 base=s[(s.r==r)&(s.input=='base')&(s.mode==0)][0]
 print('r',r,'S',base.S,'dNpivot',-log(base.S)/3,'dark to baryon',base.Y*.120/.02237)
 for field in ['B','c','G','mass','v']:
  t=s[(s.r==r)&(s.input==field)]
  for pair in [t[:2],t[2:]]:
   if not len(pair):continue
   d=log(pair[1].scale/pair[0].scale)
   slope=log(pair[1].Y/pair[0].Y)/d
   print(r,field,pair[0].scale,'slope',slope,'sigma if all DM',sqrt(.038/.962*2.1e-9)/abs(slope),'deltaN',log(pair[1].S/pair[0].S)/3/d)
for row in s[(s.input=='tail')&(s.cap==.16)]:
 def ent(T):return (4*en(T)-tr(en(T)))/(3*T)
 for T in [1,.155,.03,.005]:
  cold=target*row.Y*ent(T)
  print('adiabatic',row.r,T,'deltaNJ',log(ent(row.Tf)/ent(T))/3,'rho/rad',cold/en(T),'wave',sqrt(2*cold/C),'min',-tr(en(T))/sqrt(6)/(C+row.r*B*tr(en(T))))
bands=np.loadtxt('bands.log')
print('bands max det, trace change, growing coarse count per species',max(bands[:,4]),np.max(abs(bands[1::2,5:8]-bands[::2,5:8])),(bands[1::2,8:]>.0001).sum(0))
