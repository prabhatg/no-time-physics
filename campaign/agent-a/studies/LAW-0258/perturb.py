from thermal import *
from concurrent.futures import ThreadPoolExecutor
grow=c.CDLL('./modes.so').grow
grow.argtypes=[c.c_int,c.c_double,c.c_double,c.c_double,c.c_double,P,P];grow.restype=None
def run(job):
 res,k=job
 out=np.zeros((len(N)-1,3))
 grow(len(out),N[1],res,k,ini,mat,out)
 assert np.isfinite(out).all()
 l=out[:,0]
 init=np.log10(H0/(2*pi*f)*(k**3/np.sqrt(k*k+omega[0]**2))**.5) if k else -99
 crossed=np.flatnonzero(l+init>=0)
 i=np.argmax(l)
 return (mode,g,res,k,init,l[i],l[-1],N[i+1],t[i+1],t[crossed[0]+1] if len(crossed) else -1,*out[-1,1:])
with ThreadPoolExecutor(4) as pool,open('modes.log','w') as mlog:
 print('mode g res k initialLog10 peakGainLog10 finalGainLog10 peakN peakT firstBreakT finalX finalV',file=mlog)
 for mode,g in [(-1,100),(-1,10),(0,100)]:
  a=model(mode,g,5e-5);N,t,H,co,omega=[a[k] for k in 'N t H co omega'.split()]
  K=(np.exp(-N)*H0/H)**2
  mat=np.column_stack((co[:,:3],K,co[:,3:],(-2-a['sp'])*K))
  ini=np.arctan2(chi*(1+np.cos(.005)),4*eps*R+chi*np.sin(.005))
  for row in pool.map(run,[(res,k) for res in [25,50] for k in [0,1,10,30,100,300,1000,3000,10000,30000]]):emit(mlog,*row);mlog.flush()
