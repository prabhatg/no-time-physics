"""Generate localized trial amplitudes and expose unsupported settings. No proof role."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
import sys
def solve(L,res):
 M=L;muL=0
 a=np.pi/4;V=L*M**2*a**3;mu=muL/(L*a)
 i=np.arange(L);t=2*np.pi*i/L
 k=2*np.sin(t/2)/a
 w=np.arccosh(3*(np.cosh(a)+2)/(2+np.cos(t))-2)/a
 light=np.arccosh(9/(2+np.cos(t))-2)/a
 y,z=np.triu_indices(M//2+1)
 d=lambda y:1+(y%(M//2)!=0).astype(int)
 deg=d(y)*d(z)*(1+(y!=z).astype(int))
 theta=2*np.pi*np.arange(M)/M
 ky=2*np.sin(theta/2)/a
 ly=np.arccosh(9/(2+np.cos(theta))-2)/a
 s=ky[y]**2+ky[z]**2
 pot=[];bare=[];jz=[];fn=[];cloud=[]
 for j in i[:L//2+1]:
  om=np.sqrt(light[j]**2+ly[y]**2+ly[z]**2+mu**2)
  u=k[j]**2+s
  m=u>0
  bare.append((deg[m]/u[m]).sum()/(8*V))
  pot.append((deg[m]/(u[m]+mu**2)).sum()/(8*V)+(1/(8*V*mu**2) if mu and not j else 0))
  g=deg[m]*s[m]/(16*V*u[m]*om[m])
  ids=(om[m]*res*32).astype(int)
  weight=np.bincount(ids,weights=g)
  o=np.bincount(ids,weights=om[m]*g)
  o=o[weight>0]/weight[weight>0];g=weight[weight>0]
  if not j and mu:o=np.r_[o,mu];g=np.r_[g,1/(16*V*mu)]
  cloud.append((o,g))
 J=np.array([(w-np.roll(w,j))/k[j] if j else (2+np.cosh(a*w))*np.sin(t)/((2+np.cos(t))*np.sinh(a*w)) for j in i])
 from scipy.linalg import cholesky
 spl=[];mn=[]
 for o,g in cloud:
  mn.append(min(o))
  u=np.geomspace(.0001,16,res)
  val=(g/(u[:,None]+(o-min(o)))).sum(axis=1)
  spl.append(CubicSpline(np.log(u),val))
 def kernel(delta):
  out=np.empty_like(delta)
  for j in i:
   idx=min(j,L-j);t=(i-j)%L
   x=delta[i,t]+mn[idx]
   assert min(x)>.0001 and max(x)<16
   out[i,t]=spl[idx](np.log(x))
  return out
 def face(p,r,sign):
  def leg(p):
   b=(2+np.cos(p))/3;e=np.arccosh((np.cosh(a)+2)/b-2)
   return np.cos(p/2),np.cosh(e/2),e,b*np.sinh(e)
  x,y,e,b=leg(p);u,v,f,d=leg(r)
  N=3*np.sqrt(b*d);t=f-sign*e
  J=np.sin((p+r)/4)*(x+u+(x*y+u*v)*(y+v))/N/np.cos((r-p)/4)
  rho=np.sinh((f+sign*e)/4)*(y+v+(x*y+u*v)*(x+u))/N
  return J,rho*np.where(t==0,1,np.sinh(t/4)/np.where(t==0,1,t/4))
 k=i[:,None];th=(i-L*(i>L//2))*2*np.pi/L
 A=np.array(pot+pot[-2:0:-1])[(k-i)%L]
 q=th[(k-i)%L];R=th[:,None];diff=w[:,None]-w
 V0=(2+np.cosh(a*w))*np.sin(th)/((2+np.cos(th))*np.sinh(a*w))
 J=diff/np.where(q==0,1,2*np.sin(q/2)/a)
 J[i,i]=V0
 U=kernel(diff);C=kernel(w[:,None]+w)
 for model in ['append','face']:
  val={}
  for sign in [1,-1]:
   Q=np.where(np.abs(q)>np.pi-1e-10,sign*np.pi,q)
   p=R-Q
   n,r=face(p,R,1) if model=='face' else (np.where(Q==q,J,-J),np.ones_like(J))
   c,b=face(p,R,-1)
   val[sign]=n,r,c,b
  j2=sum(v[0]**2 for v in val.values())/2
  assert np.max(abs(j2-j2.T))<1e-9
  inter=[]
  for P in [0,L//4,L//2]:
   ix=np.ix_((P-i)%L,(P-i)%L)
   normal=back=0
   for sign in [1,-1]:
    j,r,c,b=val[sign];t,h,e,m=val[-sign]
    normal+=(-A*r*h[ix]+j*t[ix]*(U+U.T+U[ix]+U.T[ix])/2)/2
    back+=(-A*b*m[ix]+c*e[ix]*(C+C[ix]))/2
   for x in (normal,back):assert np.max(np.abs(x-x.T))<1e-9
   inter.append((P,normal,back))
  for g in ([.5,1.,2.] if L==384 else [1.]):
   energy=w.copy()
   for _ in range(14):
    old=energy
    energy=w-g*(j2*kernel(w[None,:]-old[:,None])).sum(axis=1)
    if max(abs(energy-old))<1e-13:break
   assert max(abs(energy-old))<1e-11
   energy+=1-energy[0]
   assert np.max(abs(energy-energy[-i]))<1e-10
   if len(sys.argv)>3:np.savetxt(sys.argv[3]+"/line-"+model+str(float(g)),energy-1+old[0],fmt="%.16g")
   for P,V,B in inter:
    D=energy+energy[P-i];H=np.diag(D)+g*V
    T=min(D);E=eigh(H,eigvals_only=True,subset_by_index=[0,0])[0]
    F=cholesky(H-g*B,lower=True)
    cholesky(H+g*B)
    E2=np.sqrt(eigh(F.T@(H+g*B)@F,eigvals_only=True,subset_by_index=[0,0])[0])
    print(L,res,model,g,8*P//L,T,D[P//2],E,E2,np.max(np.sum(abs(g*B),axis=1)),sep=',',flush=True)
if __name__=='__main__':solve(*map(int,sys.argv[1:3]))
