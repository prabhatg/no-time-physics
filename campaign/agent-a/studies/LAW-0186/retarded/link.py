from common import *
from scipy.special import j0
import csv
def one(n,k):
 P,R=sample(4,n,k);N=len(P);rho=n/(2*np.pi/3);a=np.sqrt(rho/6)/(2*np.pi)
 rng=np.random.default_rng([186,n,k])
 L=covers(R);direct=~R.any(0)
 B=csr_matrix(L.T);g=np.exp(2j*np.pi*rng.random(N))
 phases=np.exp(2j*np.pi*rng.random(B.nnz));initial=np.exp(2j*np.pi*rng.random(N))
 # columns: free, external, feedback, gauge transform of feedback
 K=np.zeros((N,4),complex)
 K[direct,0]=a;K[direct,1:3]=a*initial[direct,None];K[direct,3]=g[direct]*K[direct,2]
 for i in np.where(~direct)[0]:
  sl=slice(*B.indptr[i:i+2]);idx=B.indices[sl]
  z=K[idx].copy()
  z[:,1:]*=phases[sl,None];z[:,3]*=g[i]*g[idx].conj()
  old=z[:,2:];norm=np.sum(abs(old),0)**2
  cur=np.imag(old*old.sum(0).conj())/np.maximum(1e-100,norm)
  assert max(abs(cur.sum(0)))<1e-10
  z[:,2:]*=np.exp(-.7j*cur)
  K[i]=(-16*a/rho)*z.sum(0)
 assert np.max(abs(K[:,3]-g*K[:,2]),initial=0)<1e-9
 assert np.allclose(abs(K[direct]),a)
 # log2 boost, t'<=.5 implies t<=1
 for boost in [0,1]:
  T=P.copy()
  if boost:
   T[:,0]=(5*P[:,0]-3*P[:,1])/4;T[:,1]=(5*P[:,1]-3*P[:,0])/4
  r=np.linalg.norm(T[:,1:],axis=1)
  assert (r<T[:,0]).all()
  v=r/T[:,0];m=T[:,0]<=.5;d=m&direct
  side=np.argmax(abs(T[:,1:]),axis=1)
  sector=2*side+(T[np.arange(N),side+1]>0)
  vals=[]
  for hit in [d,*[m&(abs(z)>a*1e-10) for z in K.T[:3]]]:
   vals.extend([v[hit].max(initial=0),len(set(sector[hit]))/6])
  out.writerow([n,k,boost,m.sum(),d.sum(),*np.round(vals,10),*np.round([a*d.sum()/rho,K[m,0].real.sum()/rho,*np.sum(abs(K[m&~direct,:3])**2,axis=0)/rho],12)])
with open('link.csv','w') as f:
 out=csv.writer(f,lineterminator='\n');out.writerow('n rep boost seen links v0 cover0 vM coverM vU coverU vK coverK ret0 retM tailM tailU tailK'.split())
 for n in [128,512,2048]:
  for k in range(48):one(n,k)
D=np.loadtxt('link.csv',delimiter=',',skiprows=1)
print('continuum target 0,4',.5**2/2,(1-np.cos(2))/16)
for n in [128,512,2048]:
 for b in [0,1]:
  X=D[(D[:,0]==n)&(D[:,2]==b)]
  v=X[:,5:13:2];r=v[:,0].mean()/v.mean(0)
  print(n,b,'empty',sum(X[:,4]==0),'means',X[:,3:].mean(0).round(6))
  print(' ratios photon/others',r.round(7),'se',((v[:,:1]-r*v).std(0,ddof=1)/np.sqrt(len(X))/v.mean(0)).round(7))
  print(' integral SE', (X[:,13:].std(0,ddof=1)/np.sqrt(len(X))).round(7))
