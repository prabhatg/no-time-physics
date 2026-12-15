import numpy as np
def run(W):
 L=16*W;a=np.pi*2/W
 f=(np.arccosh(3*(2+np.cosh(a))/(2+np.cos(np.arange(L)*a/16))-2)/a)**2-1
 T=2*np.sqrt(1+f[16])
 u,v=np.triu_indices(L//2+1)
 mult=(1+((u>0)&(2*u<L)))*(1+((v>0)&(2*v<L)))*(1+(u!=v))
 base=1+f[u]+f[v]
 masses=np.array([1.5,1.99])
 gap=(T-(np.sqrt(8)-np.sqrt(4+masses**2))*(1+np.array([.01021,.03823])*(32/W)**2))**2
 for _ in range(2):
  r=np.zeros(2);dr=r.copy()
  for i in range(L):
   j=(-i-32)%L
   if i>j:continue
   x=np.sqrt(base+f[i]);y=np.sqrt(base+f[j]);s=x+y;S=s*s
   t=(1+(i!=j))*mult/2
   for h,c in enumerate(masses):
    V=t*s/(x*y*(S-gap[h]))
    r[h]+=np.sum(V-t*(1/(x*(4*x*x-c*c))+1/(y*(4*y*y-c*c))))
    dr[h]+=np.sum(V/(S-gap[h]))
  gap-=r/dr
 print(W,*np.round(1e9*gap).astype(int))
for W in [48,64]:run(W)
