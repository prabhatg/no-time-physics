import numpy as np
from scipy.integrate import quad
from math import sqrt
tab=np.genfromtxt('table.log',names=True).view(np.recarray)
def p(y):return y*y*sqrt(2-y**4)/4
H=1500**2/(sqrt(3)*2.435e18*10.7819495619)
top=2**.25
area=32*sum(quad(p,y,top,epsabs=1e-13)[0] for y in [.25,1])
print('area',area)
def fmt(arr):return ' '.join('%.10g'%x for x in arr)
data=open('paths.log','w');waves=open('locations.log','w')
print('i t y sd ymin ymax U K D R T plus minus expansion heat work intT intD intR peak err gwerr E G0 steps intCoupling intY8 intM absoluteWork M',file=data)
print('id j hits z1 dir1 z2 dir2 z3 dir3 z4 dir4',file=waves)
print('i predicted actual ratio switch firstPulse virialErr absWork gain zA lateT y8 lateD lateR w minT')
for i,r in enumerate(tab):
 a=np.load('case%d.npz'%i)
 b=a['rows'];e=a['events']
 if i in [0,1,2,4,6,7,8]:
  for row in np.r_[b[:-1:12],b[-1:]]:print(i,fmt(row),file=data)
  for j in range(0,e.shape[1],max(1,e.shape[1]//128)):print(i,j,fmt(e[:9,j]),file=waves)
 t=b[:,0]
 delta=b[-1]-b[t.searchsorted(900)-1]
 dt=delta[0];T=delta[15]/dt
 active=(e[2:65:2]*e[2]==-1).any(0)
 ve=b[:,15]-4*(t-t[0]-b[:,25])-b[:,24]+3*H*b[:,26]+b[:,28]-b[0,28]
 err=max(abs(ve))
 print(fmt([i,area*r.curvature,r.loss,r.loss/(area*r.curvature),active.mean(),e[1].max(),err,b[-1,27],r.peak/r.G0,1000-dt,T,delta[25]/dt,delta[16]/dt,delta[17]/dt,(1-T)/3,min(b[t>=900,9])]))
 assert r.err<1e-6 and r.gaugeErr<1e-6 and r.maxhits<=32 and err<1e-5
