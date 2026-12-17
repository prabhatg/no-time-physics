from corrected import *
from reference import Model
ctx.prec=640
def triangle(a,b,n,N):
 x,w=roots_legendre(N);v=(1+x)/2
 z=np.zeros_like(a)
 for y,h in zip(v,w):
  l=(b-a)*(1-y)-n*y
  d=np.sqrt(4*n*(1-b*y*(1-y))-l*l)
  z+=h*(np.arctan((2*n*y+l)/d)-np.arctan(l/d))/d
 return z
def rate(L,spec,n1,n2,tag):
 model=Model(tag,L.j)
 t,p=resolved(L,spec,n1)
 # The first interval includes log-resolved very small masses.
 # retain all positive open nodes
 m=tag/100;n=m*m
 good=(t<n)&(p>0)&(t>1e-9)
 t=t[good];p=p[good]
 ind,jnd=np.triu_indices(len(t))
 keep=np.sqrt(t[ind])+np.sqrt(t[jnd])<m
 ind=ind[keep];jnd=jnd[keep]
 result=0.
 for i in range(0,len(ind),24000):
  j=ind[i:i+24000];k=jnd[i:i+24000]
  u=t[j];v=t[k]
  C=triangle(u,v,n,n2)
  lam=(n-u-v)**2-4*u*v
  result+=np.sum(p[j]*p[k]*(1+(j!=k).astype(float))*C*C*lam**1.5)
 Q=float(q)
 return result*(Q/(2*np.pi**2))**2/(64*np.pi*m**3*float(model.free)*(2-m))
def run():
 for j in (2,4):
  for f in ('1','.5','.1','.01','0'):
   L=Line(j,f);spec=setup(L) if L.f!=1 else ([],[])
   for tag in (150,198,199):
    vals=[rate(L,spec,k,v,tag) for k,v in [(8,32),(16,64),(32,96)]]
    print(j,f,tag,*['%.10g'%x for x in vals],'drift','%.3g'%abs(vals[-2]/vals[-1]-1),flush=True)
if __name__=='__main__':run()
