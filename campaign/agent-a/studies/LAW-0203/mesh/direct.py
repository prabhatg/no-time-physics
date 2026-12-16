import numpy as np
from scipy.linalg import polar
from spin import test,A
L=8
I=np.eye(L)
Z=np.array([[1,0],[0,-1]])
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
D=np.roll(I,-1,axis=0)-I
def calc(t,h,n):
 z=np.arange(L)*2*np.pi*n/L
 u=h*np.cos(z)
 r=h*np.cos(z+np.pi*n/L)
 a=(np.exp(-3*r)+np.roll(np.exp(-3*r),1))/2
 out=np.zeros(2)
 for g in (0,1):
  f=np.exp(-u) if g==0 else a**(1/3)
  b=1/f if g==0 else f
  c=np.ones(L) if g==0 else np.exp(2*r)
  C=np.diag(c)@(D+I)
  for x in np.arange(L)*2*np.pi/L:
   for y in np.arange(L)*2*np.pi/L:
    w=D.T@np.diag(c*c)@D/2+np.diag((1-np.cos(x))*f*f+(1-np.cos(y))*b*b)-I
    H=np.kron(w,np.eye(2))+1j*(np.kron(np.diag(f*np.sin(x)),X)+np.kron(np.diag(b*np.sin(y)),Y))+np.kron((C-C.T)/2,Z)
    U=polar(H)[0]
    G=4*np.eye(2*L)+(t*t-1)*(2*np.eye(2*L)+U+U.conj().T)
    e,V=np.linalg.eigh(G)
    out[g]-=np.sum((abs(V)**2@np.sqrt(e))*(1 if g==0 else np.repeat(np.cos(z),2)))
 return out/L**3
for t in [2,4,8]:
 h=.0005
 a,b=test(t,L,1,[A(4)])[0][:2]
 q=4*t*t*np.sin(np.pi/L)**2
 x,y=calc(t,h,1)
 v=calc(t,h,0)[0];w=calc(t,0,0)[0]
 d=4*t**3*(x-(v+w)/2)/(q*h*h)
 g=2*t**3*y/(q*h)
 assert abs(d/float(a)-1)<1e-4 and abs(g/float(b)-1)<1e-4,(a,b,d,g)
 print('Direct amplitude passed',t)
