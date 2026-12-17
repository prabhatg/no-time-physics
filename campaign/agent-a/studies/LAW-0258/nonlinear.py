from thermal import *
from concurrent.futures import ThreadPoolExecutor
line=c.CDLL('./line.so').line
line.argtypes=[c.c_int,c.c_int,c.c_double,c.c_double,c.c_double,c.c_double,c.c_double,P,P];line.restype=None
def run(job):
 n,res=job
 out=np.zeros((s,4));line(n,s,N[1],res,k,ini,seed,mat,out)
 assert np.isfinite(out).all()
 return n,res,out
with ThreadPoolExecutor(3) as pool,open('dispersion.log','w') as d,open('line.log','w') as l:
 print('mode n res seed firstN firstT maxDispersion maxLink maxEnergyFraction endDispersion',file=d)
 print('mode n res N T dispersion link energyFraction homogeneousX',file=l)
 for mode in (-1,0):
  a=model(mode,100,5e-5);N,t,H,co,omega=[a[k] for k in 'N t H co omega'.split()]
  K=(np.exp(-N)*H0/H)**2;k=1000.;s=np.searchsorted(N,.29)
  mat=np.column_stack((co[:,:3],K,co[:,3:],(-2-a['sp'])*K))
  ini=np.arctan2(chi*(1+np.cos(.005)),4*eps*R+chi*np.sin(.005))
  seed=H0/(2*pi*f)*(k**3/np.sqrt(k*k+omega[0]**2))**.5
  for n,res,out in pool.map(run,[(32,5),(64,5),(128,5),(64,10)] if mode else [(64,5)]):
   out[:,2]*=f2/(3*M*M)
   r=np.flatnonzero(out[:,0]>.1)
   j=r[0]+1 if len(r) else -1
   emit(d,mode,n,res,seed,N[j] if j>0 else -1,t[j] if j>0 else -1,*out[:,:3].max(0),out[-1,0])
   for j in range(0,s,20):emit(l,mode,n,res,N[j+1],t[j+1],*out[j])
