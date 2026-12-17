"""Causal proper-time cells with Gaussian count increments on disjoint radial shells."""
import numpy as np,sys,hashlib
N=4096
U=.7262260397
nodes,weights=np.polynomial.legendre.leggauss(4)
nodes=(1+nodes)/2; weights=weights/2
def trial(n,m):
 dt=U/n; rng=np.random.Generator(np.random.PCG64(171000+n))
 xi,wi=np.polynomial.legendre.leggauss(m)
 xi=(1+xi)/2; wi=wi/2
 y=np.ones(N); loga=np.zeros(N); C=np.zeros(N)
 S=np.zeros((N,2*n));V=np.zeros_like(S)
 B=np.zeros_like(S); W=np.zeros(2*n)
 a=np.ones((N,2*n,m)); v=np.zeros_like(a)
 slices=np.arange(-n,n)[:,None]*dt+dt*xi
 a[:,:n]=np.exp(slices[:n]);v[:,:n]=1-np.exp(-slices[:n])
 f=np.zeros(N);fir=np.zeros(N);first=np.zeros(N);M=np.zeros(N)
 live=np.ones(N,dtype=bool);avg=np.zeros(N)
 low=np.ones(N); hi=low.copy()
 minV=np.full(N,1.e10);maxV=0*minV
 for j in range(n):
  t=j*dt; s=slice(j,j+n)
  vol=np.zeros((N,n))
  for k in range(m):
   R=a[:,s,k]*(C[:,None]-v[:,s,k])
   vol+=wi[k]*(4*np.pi/3*dt)*R**3
  dv=vol-V[:,s]
  assert np.all(dv[live]>=0)
  V[:,s]=vol
  vb=(4*np.pi/3*dt)*np.sum((1-np.exp(slices[s]-t))**3*wi,axis=1)
  db=vb-W[s];assert db.min()>0
  W[s]=vb
  z=rng.standard_normal((N,n))
  S[:,s]+=np.sqrt(np.maximum(0,dv))*z;B[:,s]+=np.sqrt(db)*z
  x=vol.sum(1)
  assert np.all(x[live]>0)
  minV=np.where(live,np.minimum(minV,x),minV)
  maxV=np.where(live,np.maximum(maxV,x),maxV)
  chi=S[:,s].sum(1)/(3*np.where(live,x,1))
  f=np.exp(-4*dt)*f+(1-np.exp(-4*dt))*.5*B[:,s].sum(1)/(3*vb.sum())
  k0=np.where(live,1+chi,1)
  amp=np.sqrt(abs(k0))
  theta=2*amp*dt
  # z=a^2, z''=4 k0 z. A first zero is an endpoint of validity.
  end=np.where(k0>=0,np.inf,(np.pi/2+np.arctan2(y,amp)))
  def factors(h):
   r=2*h*amp
   c=np.where(k0>=0,np.cosh(r),np.cos(r))
   b=np.where(k0>=0,np.sinh(r),np.sin(r))/np.where(amp==0,1,amp)
   b=np.where(amp==0,2*h,b)
   return c+y*b,k0*b+y*c
  den,num=factors(dt)
  bad=(theta>=end)|(den<=0)
  assert np.isfinite(den).all() and np.isfinite(num).all()
  fir=np.where(live&bad,j+1,fir)
  live=live&~bad
  def evals(h):
   den,num=factors(h)
   d=np.where(live,den,1)
   return np.exp(loga)*np.sqrt(d),np.where(live,num/d,1)
  def conform(h):
   return h*sum(w/evals(h*l)[0] for l,w in zip(nodes,weights))
  avg+=sum(w*(evals(dt*l)[1]-1)**2 for l,w in zip(nodes,weights))/n
  for k in range(m):
   a[:,j+n,k]=evals(dt*xi[k])[0];v[:,j+n,k]=C+conform(dt*xi[k])
  C+=conform(dt)
  loga+=np.log(np.where(live,den,1))*.5
  y=np.where(live,num/np.where(live,den,1),1)
  first=np.where((first==0)&((y<=0)|bad),j+1,first)
  low=np.minimum(low,y); hi=np.maximum(hi,y)
  M=np.maximum(M,abs(y-1))
  assert np.isfinite(C).all() and np.isfinite(y).all()
 y=np.where(live,y,np.nan)
 # Failures remain in every threshold denominator. Capped quantity includes a unit penalty on death.
 vals=np.column_stack([first,fir,y,f,np.sqrt(avg),low,hi,minV,maxV])
 raw=''.join(','.join('%.8g'%u for u in row)+'\n' for row in vals)
 if '--export' in sys.argv:
  open(f'paths{n}_{m}.csv','w').write('turn,singular,y,linear_delta,time_rms_partial,min_y,max_y,min_x,max_x\n'+raw)
 print('steps nodes turn dead offBand.1,.2 timeRMSabove.1,.2 endpointOff.1,.2',n,m,np.sum(first>0),np.sum(~live),
       *[np.sum((arr>q)|~live) for arr in (M,np.sqrt(avg),abs(y-1)) for q in (.1,.2)])
 def mean(z):return '%.7f'%np.mean(z)
 def rms(z):return mean0(np.sqrt(np.mean(z*z)))
 def mean0(z):return '%.7f'%z
 print('linear mean,rms; live delta mean,sd,rms, time rms, diff rms; capped rms (full)',
    mean(f),rms(f),mean(y[live]-1),mean0(y[live].std()),rms(y[live]-1),mean0(np.sqrt(avg[live].mean())),rms(y[live]-1-f[live]),rms(np.where(live,np.minimum(abs(y-1),1),1)))
 print('SHA256',hashlib.sha256(raw.encode()).hexdigest(),flush=True)
 return vals
for n in [8,32,128]:
 a=trial(n,1)
 if n==32:
  b=trial(n,3)
  print('paired node shift rms','%.8f'%np.sqrt(np.nanmean((a[:,2]-b[:,2])**2)))
