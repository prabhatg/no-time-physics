"""Constructive inverse matching plus an independent no-isolation test."""
from data import interp,ckm
import numpy as np
from scipy.optimize import brentq
from flint import arb as T,ctx
ctx.prec=160
from data import raw,err
M=513974356.2636227
def fmt(*v):return ' '.join('%.9g'%(x if abs(x)>1e-13 else 0.) for x in v)
def build(Y,k,choice):
 V=ckm(Y)
 d=(Y[[1,2,4]]/Y[4])**2
 m,t=(Y[11:]/Y[4])**2
 H=(V*d)@V.conj().T
 h=H[k,k].real
 if choice=='external-tau':
  r=t-1/(abs(V[k])**2@(1/(t-d)))
 else:r=m if choice=='mu' else t
 if r<=h:return None
 x=(r*np.eye(3)-H)[:,k]/np.sqrt(r-h)
 R=H+np.outer(x,x.conj())
 i,j=(k+1)%3,(k+2)%3
 P=np.eye(3,dtype=complex)
 P[i,i]=np.exp(-1j*np.angle(R[i,j]))
 R=P@R@P.conj().T
 assert np.max(abs(R.imag))<1e-10
 R=R.real
 # Clear exact isolation remnants before factorization.
 assert np.max(abs(R[[i,j],k]))<1e-10
 R[[i,j],k]=0;R[k,[i,j]]=0
 Y0=np.linalg.cholesky(R)
 q=np.linalg.solve(Y0,P@x)
 b=q.conj()/np.sqrt(1-np.vdot(q,q).real)
 rec=Y0@(np.eye(3)-np.outer(b.conj(),b)/(1+np.vdot(b,b)))@Y0.T
 assert np.linalg.norm(rec-P@H@P.conj().T)/np.linalg.norm(H)<1e-8
 return np.linalg.svd(Y0,compute_uv=False)[::-1]*Y[4]/Y[10:],Y0*Y[4],b
for k in range(3):
 for c in ['mu','tau','external-tau']:
  p=build(interp(M)[0],k,c)
  if p: print('central isolated',k+1,c,'singular ratios to e,mu,tau',fmt(*p[0]))
def witness(get,k,a,b):
 c='mu' if k==1 else 'tau'
 r=brentq(lambda u:build(get(u),k,c)[0][3-k]-1,a,b,xtol=1e-13)
 scale,Y,B=build(get(r),k,c)
 assert max(abs(scale[1:]-1))<1e-8
 print('solution row parameter, ratios, norm, anisotropy',k+1,fmt(r,*scale,np.linalg.norm(B),abs(B@B)/np.vdot(B,B).real))
 print('Y',fmt(*Y.ravel()),'b real/imag',fmt(*B.real,*B.imag))
for k in [1,2]:
 print('free log10 matching scale')
 witness(lambda z:interp(10**z)[0],k,9,12)
 for mass,sign in [(1e9,1)]+([(1e12,-1)] if k==2 else []):
  y,e=interp(mass)
  print('node',mass,'multiple of signed error')
  witness(lambda z:y+z*sign*e*np.array([0,-1,-1,0,-1,0,1,-1,-1,1,0,1,1]),k,0,5)
# Any real Y, no isolation. Squared Yukawas in units 1e-4.
for mass in ['513974356.2636227','10000000','1000000000','1000000000000']:
 j=0 if float(mass)<1e9 else 1
 w=(T(mass).log()/T(10).log()-[7,9][j])/[2,3][j]
 for width in [0,5]:
  def val(i,p):
   def yn(l):return T(str(raw[i,l]))+T(0,width)*T(str(err[i,l]))
   return (((1-w)*yn(j)+w*yn(j+1))*T(10)**p)**2
  d,s,b,m,t=[val(i,p) for i,p in [(1,-3),(2,-2),(4,0),(11,-2),(12,0)]]
  # bound pointwise for all r >= d, D<=L, L^-1 <=4e-6
  floor=(1-s/m)*(b-m)/(t-m)*(1-T('.000004')*m)
  print('mu fraction lower endpoint, anisotropy lower',mass,width,fmt(float(floor.lower()),max(0,float((2*floor-1).lower()))))
  if j==0:assert floor>T('.5')
  if width==0:
   da,sa,ba,ma,ta=map(float,(d,s,b,m,t))
   r=np.sqrt(da*sa*ba/ta)
   a=np.array([r,ma,ta]);l=np.array([da,sa,ba])
   assert da<r<sa
   p=np.array([np.prod(z-l)/(z*np.prod(z-np.delete(a,i))) for i,z in enumerate(a)])
   assert min(p)>0 and sum(p)<1
   # Full rank-one inverse for the leading mass-only problem
   v=np.sqrt(p*a)
   assert np.max(abs(np.linalg.eigvalsh(np.diag(a)-np.outer(v,v))-l))<1e-12
   print('optimal light squared, normalized weights, minimum anisotropy',fmt(r,*(p/sum(p)),max(0,2*max(p)/sum(p)-1)))
   if max(p)<sum(p)/2:
    z=(p[2]**2-p[1]**2-p[0]**2)/(2*p[0]*p[1])
    u=np.array([p[0],p[1]*np.exp(1j*np.arccos(z))])
    q=np.sqrt(np.r_[u,-sum(u)])
    assert abs(q@q)<1e-13 and np.allclose(abs(q)**2,p)
    print('circular spectrum-only witness',fmt(*q.real,*q.imag))
