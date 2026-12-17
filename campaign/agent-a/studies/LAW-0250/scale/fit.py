from plasma import *
from scipy.optimize import brentq
def f(u):
 a=sim((u,1e-16,.4,0))
 return a
if __name__=='__main__':
 print('u amp C penalty_1percent peak ratio170 Sratio')
 def emit(a):
  print(*['%.12g'%x for x in (a[0],a[9],a[10],.5*((a[10]-1)/.01)**2,a[5],a[6],a[7])],flush=True)
 with ProcessPoolExecutor(4) as pool:
  for a in pool.map(f,[.051,.052,.054,.056,.058,.061,.062,.063,.065,.066]):emit(a)
 def res(u):
  a=f(u);emit(a);return log(a[10])
 u=brentq(res,.06,.064,xtol=2.e-9)
 a=sim((u,1e-16,.2,0))
 print('fitted check',*['%.12g'%v for v in a],flush=True)
