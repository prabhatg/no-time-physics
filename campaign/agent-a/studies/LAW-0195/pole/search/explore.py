import sys
sys.path.insert(0,"..")
import numpy as np
def box(W,L,e=1/8,eta=0):
 a=2*np.pi/W;V=(a*L)**3
 i=np.arange(L);t=2*np.pi*i/L
 k=2*np.sin(t/2)/a
 w=np.arccosh(3*(np.cosh(a)+2)/(2+np.cos(t))-2)/a
 light=np.arccosh(9/(2+np.cos(t))-2)/a
 y,z=np.triu_indices(L//2+1)
 d=lambda y:1+(y%(L//2)!=0).astype(int)
 deg=d(y)*d(z)*(1+(y!=z).astype(int))
 s=k[y]**2+k[z]**2
 pot=[];G=[];O=[];jz=[];M=np.zeros(L)
 for j in i:
  om=np.hypot(light[j],np.hypot(light[y],light[z]))
  u=k[j]**2+s
  m=u>0
  pot.append((deg[m]/u[m]).sum()*e/V)
  J=(w-np.roll(w,j))/k[j] if j else (2+np.cosh(a*w))*np.sin(t)/((2+np.cos(t))*np.sinh(a*w))
  g=e*deg[m]*s[m]/(2*V*u[m]*om[m])*(1+eta*a*a*u[m]/4)**2
  M+=J**2*(g/om[m]).sum()
  G.append(g);O.append(om[m]);jz.append(J)
 I=(i[:,None]-i)%L
 U=np.array(pot)[I]
 print('M',min(M),max(M))
 def one(k,r):
  v=w[k]
  for _ in range(14):
   v=w[k]-sum(jz[j][k]**2*sum(G[j]/(O[j]+w[k-j]-M[k-j]*r-v)) for j in i)
  return v
 T=[];E=[]
 for k in (0,L//W):
  P=k*2
  T.append(2*one(k,0))
  print('one',k,T[-1],2*one(k,4))
  z=T[-1]-.004
  H=np.diag(w+w[P-i])-U
  for r in [0,3,5]:
   blocks=[]
   for j in i:
    b=(P-j-i)%L
    D,Q=np.linalg.eigh(np.diag(w+w[b]-2*(M+M[b])*r)-U)
    A=np.diag(jz[j])[(i+j)%L]-np.diag(jz[j][P-i])
    blocks.append((Q.T@A,D))
   for _ in range(5):
    v=H.copy()
    for (A,D),g,o in zip(blocks,G,O):
     v-=(A.T@((g[:,None]/(o[:,None]+D-z)).sum(axis=0)[:,None]*A))
    vals,vecs=np.linalg.eigh(v)
    z=vals[0]
   print('pair',P,r,z,'gap',T[-1]-z,'sep',vals[1]-z, 'Z',vecs[k,0]**2)
   if r==0:E.append(z)
 print('score',(T[1]-E[1])/((8)**.5-((2-T[0]+E[0])**2+4)**.5))
if __name__=='__main__':
 for W,L in ((8,16),(16,16),(8,32),(16,32),(8,48),(8,64)):box(W,L)
