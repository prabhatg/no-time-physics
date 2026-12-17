"""Positive joint measure plus small-wave diagnostics. No time interpretation in this file."""
from common import *
from scipy.linalg import solve_triangular
from scipy.sparse.csgraph import connected_components
import csv
h=.25;m=.1
def group(D):
 buckets=[];busy=[]
 for i,col in enumerate(D.T):
  x=col!=0
  for k,b in enumerate(busy):
   if not (b&x).any():buckets[k].append(i);b|=x;break
  else: buckets.append([i]);busy.append(x)
 return [(np.array(g),*np.nonzero(D[:,g])) for g in buckets]
def run(d,k,p,R,smear):
 N=len(R);E,Q,n=diamonds(R);i,j=E.T;M=len(E)
 w=(.75**(n-2)) if smear else (n==2).astype(float)
 D=np.zeros((len(Q),M));D[np.arange(len(Q))[:,None],Q]=[1,1,-1,-1]
 D=D[w>0];w=w[w>0]
 B=np.eye(N)[i]-np.eye(N)[j]
 assert not (D@B).any() and not (D@np.ones(M)).any()
 c=connected_components(csr_matrix(np.abs(B).T@np.abs(B)),directed=False)[0]
 cycles=M-N+c
 rank=np.linalg.matrix_rank(D) if len(D) else 0
 # exact rank check via independent GF(large prime) lower bound and real SVD estimate
 A=D.astype(np.int64);r=0;prime=1000003
 for t in range(M):
  idx=np.flatnonzero(A[r:,t])
  if not len(idx):continue
  l=idx[0]+r;A[[r,l]]=A[[l,r]]
  a=A[r,t:]*pow(int(A[r,t]),-1,prime)%prime
  mask=np.flatnonzero(A[r+1:,t])+r+1
  A[mask,t:]=(A[mask,t:]-A[mask,t,None]*a)%prime;r+=1
 assert r==rank
 diag=m*m+h*np.bincount(E.flatten(),minlength=N)
 def H(theta):
  mat=np.diag(diag).astype(complex);mat[i,j]=-h*np.exp(1j*theta);mat[j,i]=mat[i,j].conj()
  return mat
 G=np.linalg.inv(H(0)).real
 first=np.zeros_like(G);first[i,j]=-h;first[j,i]=h
 lift=np.trace(G@np.abs(first)+G@first@G@first)
 dd=(np.linalg.slogdet(H(.0001))[1]-np.linalg.slogdet(H(0))[1])*2e8
 assert abs(dd-lift)<.001*(1+lift)
 null=np.linalg.lstsq(B,np.ones(M),rcond=None)[1]
 assert (np.linalg.norm(B@np.linalg.lstsq(B,np.ones(M),rcond=None)[0]-1)<1e-7)==(abs(lift)<1e-7)
 # static susceptibility in spacelike and causal pairs (external only)
 space=np.triu(~(R|R.T),1)
 rng=np.random.default_rng([185,d,k+1,int(smear)])
 a=rng.normal(size=N);t=rng.normal(size=M)
 assert np.max(np.abs(H(t+B@a)-np.exp(1j*a[:,None])*H(t)*np.exp(-1j*a)))<1e-12
 # curl source from exact line integral of A_y=e^{ipx} for transverse y
 # second and fourth action coefficients along k, t, null
 coeff=[]
 if k>=0:
  dy=p[j,-1]-p[i,-1]
  for x in (p[:,0],p[:,1],p[:,0]-p[:,1]):
   u,v=x[i],x[j];delta=v-u
   coeff.append((np.sum(delta**2),-np.sum(delta**4)/12))
   M1,M2,M3=[D@(dy*sum(u**a*v**(r-a) for a in range(r+1))/(r+1)) for r in (1,2,3)]
   coeff.append((w@(M1**2),w@(M2**2/4-M1*M3/3)))
  if d==4:
   assert min(z[0] for z in coeff)>1e-8
  sym.writerow([d,k,int(smear),*(round(t,10) for z in coeff for t in z)])
 out.writerow([d,k,int(smear),M,cycles,len(D),rank,cycles-rank,round(lift,8),round(np.mean(G[space]**2),7),round(np.mean(G[R]**2),7)])
 groups=group(D)
 for hot in [0,1]:
  phase=hot*rng.uniform(-np.pi,np.pi,M);data=[]
  for step in range(200):
   L=np.linalg.cholesky(H(phase))
   phi=solve_triangular(L.conj().T,(rng.normal(size=N)+1j*rng.normal(size=N))/np.sqrt(2),check_finite=False)
   base=2*h*phi[i].conj()*phi[j]
   curl=D@phase
   for g,u,z in groups:
    sign=D[u,g[z]]
    assert len(u)==len(set(u))
    b=base[g].copy()
    np.add.at(b,z,w[u]*np.exp(1j*(sign*curl[u]-phase[g[z]])))
    new=rng.vonmises(-np.angle(b),np.abs(b))
    curl[u]+=sign*(new[z]-phase[g[z]]);phase[g]=new
   assert np.max(abs(D@phase-curl),initial=0)<1e-10
   if step>=40 and step%4==3:
    inv=np.linalg.inv(H(phase))
    data.append([w@np.cos(curl)/w.sum(),np.mean((np.exp(1j*phase)*inv[j,i]).real),np.mean(abs(inv[space])**2),np.mean(abs(inv[R])**2)])
  for b,v in enumerate(np.array(data).reshape(4,10,4).mean(1)):
   mc.writerow([d,k,int(smear),hot,b,*np.round(v,9)])
with open('rank.csv','w') as f,open('waves.csv','w') as g,open('bath.csv','w') as l:
 out,sym,mc=[csv.writer(x,lineterminator='\n') for x in (f,g,l)]
 out.writerow('d rep smear edges cycles faces rank missing hopLift space causal'.split())
 sym.writerow('d rep smear St2 St4 Ft2 Ft4 Sx2 Sx4 Fx2 Fx4 Sn2 Sn4 Fn2 Fn4'.split())
 mc.writerow('d rep smear hot block cos transport space causal'.split())
 for d in [2,4]:
  for k in range(-1,4):
   p,R=grid(d,round(81**(1/d))) if k<0 else sample(d,81,k,'fixed')
   for s in range(1 if k<0 else 2):run(d,k,p,R,s)
for file in ['rank','waves','bath']:
 a=np.loadtxt(file+'.csv',delimiter=',',skiprows=1)
 for d in [2,4]:
  for g,s in [(True,0),(False,0),(False,1)]:
   M=a[(a[:,0]==d)&((a[:,1]<0)==g)&(a[:,2]==s),3:]
   if not len(M):continue
   print(file,d,'grid' if g else 'Poisson fixed',s)
   if file=='rank':print(M.mean(0).round(6))
   if file=='waves':
    for i in range(1 if d==2 else 2):
     y=M[:,2*i::4];q=M[:,2*i+1::4]
     print('wave',i,'x/t, null/t, null4/null2',np.column_stack([y[:,1:]/y[:,:1],q[:,2]/y[:,2]]).round(5).T)
   if file=='bath':
    for v in [0,1]:print('start',v,M[M[:,0]==v,2:].mean(0).round(7))
