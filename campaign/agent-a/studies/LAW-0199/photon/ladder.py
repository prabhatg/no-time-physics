"""Generate localized trial amplitudes and expose unsupported settings. No proof role."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
import sys
def solve(L,W,beta,res):
 cut=beta>=100
 M=L;muL=0
 a=2*np.pi/W;V=L*M**2*a**3;mu=muL/(L*a)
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
 deg=deg*np.exp(-(beta==1)*s)
 pot=[];bare=[];jz=[];fn=[];cloud=[]
 for j in i[:L//2+1]:
  om=np.sqrt(light[j]**2+ly[y]**2+ly[z]**2+mu**2)
  u=k[j]**2+s
  if cut and beta!=200:om=(1 if beta==201 else beta/10000)*np.sqrt(u)
  m=u>0
  bare.append((deg[m]/u[m]).sum()/(8*V))
  pot.append((deg[m]/(u[m]+mu**2)).sum()/(8*V)+(1/(8*V*mu**2) if mu and not j else 0))
  g=deg[m]*s[m]/(16*V*u[m]*om[m])
  if not cut or beta==200:
   r=z[m]
   sel={200:True,0:False,2:True,3:r<=48,4:r<=L//4,5:r>L//4,6:r>48}[beta]
   g*=np.where(sel,om[m]**2/u[m],1)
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
  u=np.geomspace(.0001,32,res)
  val=(g/(u[:,None]+(o-min(o)))).sum(axis=1)
  spl.append(CubicSpline(np.log(u),val))
 def kernel(delta):
  out=np.empty_like(delta)
  for j in i:
   idx=min(j,L-j);t=(i-j)%L
   x=delta[i,t]+mn[idx]
   x=np.maximum(x,.00011)
   assert max(x)<32
   out[i,t]=spl[idx](np.log(x))
  return out
 k=i[:,None];th=(i-L*(i>L//2))*2*np.pi/L
 A=np.array(pot+pot[-2:0:-1])[(k-i)%L]
 q=th[(k-i)%L];R=th[:,None];diff=w[:,None]-w
 V0=(2+np.cosh(a*w))*np.sin(th)/((2+np.cos(th))*np.sinh(a*w))
 J=diff/np.where(q==0,1,2*np.sin(q/2)/a)
 J[i,i]=V0
 U=kernel(diff);C=kernel(w[:,None]+w)
 den=2*np.sqrt(w[:,None]*w)
 R=(w[:,None]+w)/den
 b=diff/den
 J=J*R
 j2=J**2
 # Nyquist is shared with opposite orientations
 weights=np.array([sum(g) for o,g in cloud])
 G=weights[np.minimum((k-i)%L,(i-k)%L)]
 sg=(w**2-w[:,None]**2)/(2*np.sin(np.where(q==0,1,q)/2)/a)**2
 f=2+np.cos(th)
 sg[i,i]=V0**2+w*a*((2+np.cosh(a*w))*(np.cos(th)/f+2*(np.sin(th)/f)**2)-np.cosh(a*w)*V0**2)/np.sinh(a*w)
 line=(A*(R**2+b**2)/2+sg*G/(2*w[:,None])-j2*(U.T+C)).sum(axis=1)
 for model in ['line']:
  for g in ([1.,2.] if cut else [1.]):
   energy=w if model=='tree' else w+g*(line-line[0]/w)
   for P in ([0,L//W,2*L//W,3*L//W] if cut else [0,2*L//W]):
    keep=(abs(th)<=a*2.500001)&(abs(th[P-i])<=a*2.500001) if cut and beta!=201 else i>=0
    sub=np.ix_(keep,keep)
    ix=np.ix_((P-i)%L,(P-i)%L)
    JJ=J*J[ix]*np.where(abs(q)>np.pi-1e-10,-1,1)
    D=energy+energy[P-i];T=min(D[keep])
    for style,lam in settings(L,W,beta,model,g,P):
     B=g*(-A*b*b[ix]+lam**2*JJ*(C+C[ix]))
     B=B[sub]
     fixed=np.diag(D)-g*A*R*R[ix]
     E2=T-.001
     for it in range(15):
      if style=='ret':
       mixed=kernel(w[:,None]+w[P-i]-E2)
       exchange=mixed+mixed.T
      else:exchange=(U+U.T+U[ix]+U.T[ix])/2
      H=(fixed+g*lam**2*JJ*exchange)[sub]
      F=cholesky(H-B,lower=True)
      old=E2
      E2=np.sqrt(eigh(F.T@(H+B)@F,subset_by_index=[0,0],eigvals_only=True)[0])
      if style!='ret' or abs(old-E2)<2e-12:break
     else:raise ValueError((old,E2))
     E=0
     print(L,W,beta,model,g,P*W//L,style,lam,T,E,E2,sep=',',flush=True)
def settings(L,W,beta,model,g,P):
 yield 'avg',1.
 if beta>=100:yield 'ret',1.
if __name__=='__main__':solve(*map(int,sys.argv[1:5]))
