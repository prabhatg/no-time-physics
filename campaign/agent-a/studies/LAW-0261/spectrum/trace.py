import numpy as np
from cut import m,sqrt
I=np.eye(2);Z=I*0
pauli=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
g=np.array([np.block([[I,Z],[Z,-I]])]+[np.block([[Z,v],[-v,Z]]) for v in pauli])
J=np.eye(4)
pr=(J+1j*g[0]@g[1]@g[2]@g[3])/2
def sl(v):
    return v[0]*g[0]-sum(v[i]*g[i] for i in (1,2,3))
for l in (0,m):
 n=0
 for q in [60000.,65000.,90000.]:
  for i in range(30,66):
   for j in range(30,66):
     x=i*q/100;y=j*q/100
     A=(q*q-m*m)/2-m*(x+y);B=A+m*y
     if not x*y<A<2*x*y: continue
     v=sqrt(x*x-l*l);Q=sqrt(q*q+l*l)
     c=(x-A/y)/v
     if abs(c)>=1:continue
     s=sqrt(1-c*c)
     p=np.array([x,0,0,v])
     k=np.array([y,y*s,0,y*c])
     P=p+k+np.array([m,0,0,0])
     def trace(e):
         W=sl(e)@(sl(p+k)+l*J)@pr/(2*A)-pr@(sl(P-k)+Q*J)@sl(e)/(2*B)
         return np.trace((sl(p)+l*J)@W@(sl(P)+Q*J)@g[0]@W.conj().T@g[0])
     assert abs(trace(k/y))<1e-12
     r=trace([0,c,0,-s])+trace([0,0,1,0])
     K=(q*q-m*m+2*l*l)*m*m*(2*x*y-A-l*l*y*y/A)/(A*B**2)+2*(m*y)**2/(A*B)
     assert abs(r/K-1)<1e-12,(r,K)
     n+=1
 print('L, color Ward and chiral traces',l,n)
