from scipy.integrate import DOP853
from concurrent.futures import ThreadPoolExecutor
import numpy as np,ctypes as ct,sys
P=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
f=ct.CDLL(sys.argv[1]).solve
f.argtypes=[ct.c_double]*8+[P]*5
def jobs():
 for r in [.005,.01]:
  for k in [1,3,6]:
   for m in [0,200,400,600,800,1200]:yield r,k,m,1,1,1
 for m in (200,400,600):
  for h,s,a in [(0,1,1),(3,1,1),(1,.001,1),(1,1,-1)]:yield .005,3,m,h,s,a
def run(job):
 i,j,t=job
 out=np.zeros(19);p=np.zeros((1000,14))
 n=f(*j,t,480.,np.ascontiguousarray(DOP853.A),DOP853.B,DOP853.E5,out,p)
 line=' '.join('%.11g'%x for x in [i,*j,t,n,*out])
 return line,p[:max(n,0)]
print('id r k mass lambda acceptance phase tol rows stop trials rejected exit birth hit peakField nMax numberGeV3 peakU peakQ peakTotal deposited birthEnergy pump err Y V maxE')
with ThreadPoolExecutor(4) as pool,open('paths.csv','w') as dest:
 print('id,x,N,q,l,Y,V,e,b,n,P,U,Qvis,h,S',file=dest)
 for i,(line,p) in enumerate(pool.map(run,[(i,j,t) for t in [1.e-7,2.e-9] for i,j in enumerate(jobs())])):
  print(line,flush=True)
  if i in (6,7,8,9,10,11,12,13):
   for row in p[::4]:print(i,*['%.10g'%x for x in row],sep=',',file=dest)
