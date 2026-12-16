from model import *
import sys
import numpy as np
from scipy.integrate import quad
M,G,R,c0,W,m0,m1=inputs()
def line(z):
 t=z*electron**2
 total=A(0)
 for a,u,c,d in R:
  if t<a*A('1e-20'):
   total+=moment((a,u,c,d))*t*A(1).union(a/(a+t))
  else:
   total+=at0(a,u,c,d)-value(-t,(a,u,c,d))
 delta=total/Z
 return 1/(z*(1-delta))-c0*electron**2
def d(z,model):
 if model==0:return 15.75/((z+.25)*(z+16))
 return float(line(A(float(z))+.25)-line(A(float(z))+16))
def angular(z,w,X,W):
 a=(1+w)/2;b=1-a
 one=2/(z+np.sqrt(z*z+4*z))
 r=z+4*a
 if b>0:
  limit=np.arcsinh(np.sqrt(4*b/abs(r)))
  active=r<0
  limit[active]=np.arccosh(np.sqrt(4*b/abs(r[active])))
  u=limit*X[:,None]
  vals=np.cosh(u)
  vals[:,active]=np.sinh(u[:,active])
  two=(W@(limit/(z+np.sqrt(z*abs(r))*vals)))/np.sqrt(b*z)
  if mode=='exact':
   h=2*np.sqrt(b)
   D=-4*a
   t=np.sqrt((h-np.sqrt(-r[active]))/(h+np.sqrt(-r[active])))
   g=(np.sqrt(D)+np.sqrt(-r[active]))/np.sqrt(z[active])
   two[active]=(np.log1p(t*g)-np.log1p(-t/g))/(z[active]*np.sqrt(b*D))
   t=h/(np.sqrt(r[~active]+4*b)+np.sqrt(r[~active]))
   two[~active]=2*np.arctanh(t*np.sqrt(D)/(np.sqrt(z[~active])+np.sqrt(r[~active])))/(z[~active]*np.sqrt(b*D))
  two=two.astype(complex)
  two[active]+=(-np.arctanh(np.sqrt(-r[active]/(-4*a)))+1j*np.pi/2)/(z[active]*np.sqrt(-4*a*b))
 else:
  two=(np.arcsinh(np.sqrt(-b))-np.arcsinh(np.sqrt(-z*b/(z+4*a))))/(-2*z*np.sqrt(-a*b))
 D=2+(8-16*w-4*z)*one+(16*w*w+8*w*z+2*z*z-8*z)*two
 S=2*(w+(1-w)*z*one)+2*z*one+(8*z-z*z)*two
 return np.array([D,D+S])
def expected(w,i):
 beta=np.sqrt((w-1)/(w+1))
 def kernel(z,j):
  return d(z,i)**2*([2*((2*w)**2+(2*w-z)**2-4*z),(4*w-z)**2][j])
 return np.pi*beta*np.array([quad(lambda x:kernel(2*(w-1)*x,j),0,1,epsrel=1e-11)[0] for j in (0,1)])
mode=sys.argv[1]
for w in ((1.5,) if mode=="coarse" else (1.5,2.)):
 ref=[expected(w,i) for i in [0,1]]
 prior=None
 for n in (24,48,96):
  X,Wg=np.polynomial.legendre.leggauss(n)
  X=(X+1)/2;Wg=Wg/2
  # z=z0*(1±exp(t)), logarithmic division of the cut. end pieces omitted.
  b=2*(w-1)
  z=[];weights=[]
  for sign,end in [(-1,0),(1,32)]:
   x=(X[:,None]+np.arange(-30,end)).ravel()
   weights0=np.repeat(Wg,end+30)
   if sign<0 and mode!='coarse':
    weights0[29::30]*=2*X
    x[29::30]=-X**2
   z.extend(b*(1+sign*np.exp(x)))
   weights.extend(b*np.exp(x)*weights0)
  z=np.array(z)
  F=(angular(z,w,X,Wg)+angular(z,-w,X,Wg))*z*np.array(weights)
  out=[]
  for i in [0,1]:
   line2=np.array([d(t,i)**2 for t in z])
   amp=F@line2
   print(w,n,['Maxwell','projected'][i],'Re Dirac scalar, Im Dirac scalar, optical',*[round(x,8) for x in [*amp.real,*amp.imag,*ref[i]]])
   out.append(amp)
   if n==96:assert max(abs(amp.imag/ref[i]-1))<1e-6
  if prior is not None:
   err=np.max(abs(np.array(out)/prior-1))
   print('change',round(err,9))
   if n==96:assert (err<1e-6)==(mode!="coarse")
  prior=np.array(out)
