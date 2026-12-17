import flow,paired
from flow import *
from concurrent.futures import ProcessPoolExecutor
def series():
 for u in (.107,.07,.064,.06,.05,.035):
  for seed in (1e-4,1e-16):
   yield (u,seed,.4,0)
  if u==.064:
   for mode in [0,1,-1]:yield (u,1e-16,.2,mode)
def sim(a):
 u,seed,step,mode=a
 flow.H0=u*5e-12
 E,_,s=flow.run('scan',seed=seed,step=step,mode=mode)
 b,Y,V,h,ratio,S,C,F=E['end'][5:]
 amp=sqrt((Y-F)**2+V**2/(1+Y))*(1/(2*h))**.75
 down=max([e for t,e in E.items() if t.startswith('170.')] or [[]])
 peak=max(y[2] for t,y in E.items() if t.startswith('peak'))
 return [*a,sqrt(sqrt(3)*M*flow.H0),peak,down[9] if down else -1,exp(S-down[10]) if down else -1,ratio,amp,C,b,Y,V]
def cap(u):
 paired.H0=u*5e-12
 return paired.go(('cap',1e6,5,18,1,2,.4,0))[0]
if __name__=='__main__':
 print('u seed step sign scaleGeV peak ratio170 Sratio endratio amp cold b Y V')
 with ProcessPoolExecutor(4) as pool:
  for result in pool.map(sim,series()):print(*['%.12g'%x for x in result],flush=True)
  for result in pool.map(cap,[.07,.064,.06,.05]):print(result)
