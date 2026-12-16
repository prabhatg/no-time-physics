"""Positive spin-summed poles and exact Schur reduction. q already in each Gram."""
from scores import *
from collections import namedtuple
def ident(n):
 I=arb_mat(n,n)
 for i in range(n):I[i,i]=1
 return I
def inner(x,y):return (x.transpose()*y)[0,0]
width=A('1e-25')
bracket=A('1e-13')
def norm0(M):
 for b in M.entries():assert b.contains(0) and abs(b)<width,b
def spec(i,j,a):
 p,E,F,h,X,B,u,f,rv,rw=i
 q,G,H,k,Y,L,v,g,sv,sw=j
 Q=sub(p,q)
 K=Q if a==0 else tuple(2*(a*l/2).sin()/a for l in Q)
 d=norm(K)
 w=d.sqrt() if a==0 else 2*(a*d.sqrt()/2).asinh()/a
 Z=A(1) if a==0 else a*w/(a*w).sinh()
 n=scale(K,1/d.sqrt())+(A(0),)
 def T(x,y):return dot(x,y)-x[-1]*y[-1]-dot(n,x)*dot(n,y)
 m=dot(X,Y);b=dot(B,L);l=dot(X,L);o=dot(B,Y)
 spin=m*T(B,L)-l*T(B,Y)-o*T(X,L)+b*T(X,Y)
 jj=-(h*k-dot(u,v)+T(u,v)+m*b-l*o-spin)/(2*(h*k).sqrt())
 r=(rv+sv)/2; s=(rw+sw)/2
 a1=(1-b+T(B,L))*r*r
 a2=(1-m+T(X,Y))*s*s
 z=-jj*r*s
 # In an exact collinear equality the analytic Gram proof applies.
 assert a1>0 and a2>0
 assert a1*a2-z*z > -width
 fac=Z/(16*w)
 for energy,selfi,selfj in [(G+F+w,a1,a2),(E+H+w,a2,a1)]:
  assert energy>E+F and energy>G+H
  yield energy, g*g*selfi*fac, f*f*selfj*fac, f*g*z*fac
class Sector:
 def __init__(self,n,N,P,k):
  a=A(0) if k==0 else 1/A(k)
  D,C,T,f=get(n,N,P,k,2)
  states=modes(n,N,A(P),a,A(2))
  dim=D.nrows()
  self.I=I=ident(dim)
  self.D=D;self.f=f;self.C=C
  self.lab=C+T
  X,U,G=(arb_mat(dim,dim) for _ in range(3))
  records=[];data=[]
  self.T=2*pole((A(0),A(0),A(P)/2),a)
  self.pair=[(i[0][0],sub((A(0),A(0),A(P)),i[0][0])) for i in states]
  # One representative per row orbit. Include both self-energy squares.
  for i,si in enumerate(states):
   x=si[0]
   for j,sj in enumerate(states):
    ratio=(A(len(si))/len(sj)).sqrt()
    for y in sj:
     if x is y:continue
     for r,b,h,c in spec(x,y,a):
      l=1/(r-D[i,i]);t=1/(r-D[j,j])
      m=c*ratio
      X[i,i]+=b*l
      G[i,i]+=b*l*l
      U[i,j]-=m*(l+t)/2
      G[i,j]+=m*l*t
      records.append((i,j,r,b,m,l,t))
      data.append([i,j,*map(float,(r,b,m,l,t))])
  norm0(U-T);norm0(G-G.transpose())
  self.G=G
  self.rec=records
  self.N=X
  self.H=D+C+X
  self.data=np.array(data).T
  self.b=(I+G*(A(1)/4)).solve(f)
  self.a=2*self.b-f
  assert (inner(self.a,self.a)+inner(self.b,G*self.b)-inner(f,f)).contains(0)
  self.floats=list(map(midpoint,(self.H,self.a,self.b,f)))
 def vector(self,z,cloud):
  # Bracketing proposal only.
  H,a,b,f=self.floats
  i,j,r,g,h,l,t=self.data
  if not cloud:a=f;b=b*0
  i=i.astype(int);j=j.astype(int)
  n=len(f)
  def mat(v,w):
   return np.bincount(i*n+j,weights=w,minlength=n*n).reshape(n,n)+np.diag(np.bincount(i,weights=v,minlength=n))
  d=1/(r-z)
  M=mat(g*d,h*d)
  B=mat(g*d*l,h*d*t)
  Z=mat(g*d*l*l,h*d*l*t)
  u=a+B@b
  return (u.T@np.linalg.solve(H-np.eye(n)*z-M,u)+b.T@Z@b)[0,0]
 def evaluate(self,z,cloud,slope=False):
  n=self.D.nrows()
  a=self.a if cloud else self.f
  b=self.b if cloud else self.b*0
  U=self.H-self.I*z
  u=arb_mat(a);v=A(0)
  for i,j,r,g,h,l,t in self.rec:
   assert r>z
   d=1/(r-z)
   U[i,i]-=g*d;U[i,j]-=h*d
   if cloud:
    e=d*(g*l*b[i,0]+h*t*b[j,0])
    u[i,0]+=e
    v+=e*l*b[i,0]
  assert all(x.contains(0) for x in (U-U.transpose()).entries())
  spd(U)
  x=U.solve(u)
  deriv=inner(x,x)
  if slope:
   for i,j,r,g,h,l,t in self.rec:
    y=x[i,0]+l*b[i,0]
    deriv+=y*(g*y+h*(x[j,0]+t*b[j,0]))/(r-z)**2
  return inner(u,x)+v,deriv
 def read(self,z,cloud,slope=False):
  p,q=self.evaluate(z,cloud,slope)
  r,t=self.evaluate(-z,cloud,slope)
  return p+r,(q-t)/(2*z)
 def root(self,c,m,P,cloud):
  def eq(x):return self.vector(x,cloud)+self.vector(-x,cloud)-float(c)
  y=float((m*m+P*P).sqrt())
  # Newton supplies no sign or identification of the lowest pole.
  from scipy.optimize import newton
  u=A(str(newton(eq,y,tol=1e-13,maxiter=30)))
  eps=bracket
  assert self.read(u-eps,cloud)[0]<c<self.read(u+eps,cloud)[0]
  z=u+A(0,eps)
  return z,self.read(z,cloud,True)[1]
