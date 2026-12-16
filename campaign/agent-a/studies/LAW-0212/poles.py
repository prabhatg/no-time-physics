# Reduced mass model. All gaps in electron mass units (binding printed in 10^-6).
from forward import excess,alpha,A
import numpy as np
from scipy.linalg import eigh,expm
c=float(alpha)
def response(N):
 x=np.linspace(np.log(1e-11),np.log(260),N)
 return x,np.array([float(excess(A(float(np.exp(u))).sqrt())) for u in x])
def one(n,screen,steps,spec):
 lo=np.log(1e-5);h=(np.log(8)-lo)/n
 p=np.exp(lo+h*(np.arange(n)+.5))
 E=np.hypot(1,p)
 g=2*p*p/(1+E)
 a=p[:,None];b=p[None,:]
 d=(g[:,None]-g[None,:])
 ee=E[:,None]*E[None,:]
 l=np.log((a-b)**2+screen**2)
 r=np.log((a+b)**2+screen**2)
 w=-c*h*np.sqrt(a*b)*(r-l)/(4*np.pi)
 x,u=np.polynomial.legendre.leggauss(steps)
 V=np.zeros_like(w);B=V.copy()
 for z,y in zip(x,u):
  lr=(l+r+z*(r-l))/2
  t=np.exp(lr)
  A0=(1+(1+(a*a+b*b+screen**2-t)/2)/ee)/2
  F=2-1/ee-A0*d*d/(4*t)
  Z=w*y*F*(1+np.interp(lr,*spec))
  V+=Z
  B+=Z/(1+d*d/t)
 assert np.max(abs(V-V.T))<1e-14
 S=np.divide(V-B,d,out=np.zeros_like(V),where=d!=0)
 D=np.diag(g)
 def comm(X,Y):return X@Y-Y@X
 assert np.max(abs(comm(S,D)-(B-V)))<1e-14
 U=expm(S);T=D+V;R=U@T@U.T
 J=comm(S,V+B)/2
 def low(H):
  e,u=eigh(H,subset_by_index=(0,0),driver='evr')
  assert e[0]<0
  return e[0],u[:,0]
 e,v=low(T);eb,_=low(D+B);ej,_=low(D+B+J);er,vr=low(R)
 assert abs(er-e)<1e-11 and abs(abs(vr@U@v)-1)<1e-9
 source=p**1.5*np.exp(-.5*(2*p/c)**2)
 source/=np.linalg.norm(source)
 r0=(v@source)**2
 assert abs((vr@U@source)**2-r0)<1e-8
 def lapse(q):return q@T@q/e-1
 assert abs(lapse(U.T@vr))<1e-8
 print(n,screen,steps,'binding',*(round(-f*1e6,6) for f in (e,eb,ej,er)),
       'residue',round(r0,7),'fixed source ppm',round(1e6*((vr@source)**2/r0-1),2),
       'fixed lapse binding ppm',round(1e6*lapse(vr),2))
 print('P bare fourth exact static (% gap error)')
 for P in range(4):
  def gap(s):return -s*(4+s)/(np.hypot(2,P)+np.hypot(2+s,P))
  wrong,_=low(np.diag(np.hypot(2+g,P)-np.hypot(2,P))+V)
  err=np.array([gap(eb),gap(ej),gap(er),-wrong])/gap(e)-1
  print(P,*[f'{t*100:.5f}' for t in err])
if __name__=='__main__':
 sp=response(2048)
 for mu in (1e-4,1e-3,1e-5):
  for n in (64,128,256):one(n,mu,40,sp)
 one(256,1e-4,80,response(4096))
