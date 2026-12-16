"""LAW-0203 rival. Only the orbital/exchange generator is inherited."""
from model import *
import sys
soft=len(sys.argv)>1
hidden="hidden" in sys.argv
ctx.prec=180
n,N=10,26
D,C,T,f=construct(n,N,0,A(0))
H=D+C+T
X=H*H
dim=X.nrows()
I=arb_mat(dim,dim)
for i in range(dim):I[i,i]=1
def dotm(u,v):
 return (u.transpose()*v)[0,0]
def normed(v):return v/dotm(v,v).sqrt()
def midpoint(M):
 return np.array([[float(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())])
def verify(Y,floor=0):
 # Approximate triangular inverse is just a proposal for a congruence.
 nmat=Y.nrows()
 L=arb_mat(np.linalg.inv(np.linalg.cholesky(midpoint(Y-I*floor))).tolist())
 G=L*(Y-I*floor)*L.transpose()
 for i in range(nmat):assert G[i,i]>sum(abs(G[i,j]) for j in range(nmat) if j!=i)
def sqrt_H(H):
 Y=I*2
 for k in range(8):
  Z=Y+Y.solve(H)
  Y=(Z+Z.transpose())/4
  for i in range(dim):
   for j in range(dim): Y[i,j]=Y[i,j].mid()
 verify(Y,1);verify(H,1)
 assert sum(z*z for z in (Y*Y-H).entries())<A('1e-68')
 for i in range(dim):
  for j in range(dim):Y[i,j]+=A(0,A('1e-34'))
 return Y
u=sqrt_H(H)*f
deep=A('1.50')
def eigen(m):
 L=X-I*(m*m)
 verify(L)
 d=L.solve(u)
 return normed(d),2*dotm(u,d)
d,cd=eigen(deep)
q=A(1)/8
b=D*D*u
z=u
if soft:
 L=X-I*(4-q*q)
 verify(L)
 z=L.solve(u)
 b=u
v=normed(z-d*dotm(z,d))
w=normed(b-d*dotm(b,d)-v*dotm(b,v))
J=v*v.transpose()-w*w.transpose()
assert abs(dotm(u,v))>0
if soft:assert abs(dotm(u,w))>0
for x in [dotm(v,w),dotm(w,d),dotm(v,d),dotm(w,u) if not soft else dotm(w,v),sum(J[i,i] for i in range(dim))]:
 assert x.contains(0) and abs(x)<A('1e-24')
def read(M,c):
 z=A(str(np.linalg.eigvalsh(midpoint(M-u*u.transpose()*(2/c)))[0]))
 ep=A('1e-12')
 L=M-I*z
 verify(L-I*ep)
 assert 2*dotm(u,(L+I*ep).solve(u))<c<2*dotm(u,(L-I*ep).solve(u))
 z=z+A(0,ep)
 vec=normed((M-I*z).solve(u))
 return z.sqrt(),dotm(u,vec)**2
def ticks(x):
 return [int(a.unique_fmpz()) for a in ((x*10**8).lower().floor(),(x*10**8).upper().ceil())]
def passed(x):
 assert abs(x-1)<A('.01') or abs(x-1)>A('.01')
 return int(abs(x-1)<A('.01'))
def extend(mat,row=False):
 out=arb_mat(dim+1,1 if row else dim+1)
 for i in range(dim):
  for j in range(1 if row else dim):out[i,j]=mat[i,j]
 return out
if hidden:
 # Rephase the Fourier amplitude of the longitudinal member to a real coupling.
 # The two transverse members decouple.
 I=extend(I)
 I[dim,dim]=1
 u=extend(u,True)
 X=extend(X)
 X[dim,dim]=5
 J=arb_mat(dim+1,dim+1)
 for i in range(dim):
  J[i,dim]=J[dim,i]=v[i,0]
print('m100,P,unit,energyLo,energyHi,Slo,Shi,resLo,resHi,vmaxLo,vmaxHi,gapOK,resOK')
for tag in [150,199]:
 m=A(tag)/100
 state,c=eigen(m)
 if not hidden:assert abs(dotm(v,state))>0 or tag==150
 rest=dotm(u,state)**2
 for P in (1,2,3):
  edge=A(4+P*P).sqrt()
  ref=(m*m+P*P).sqrt()
  for h in ([0,1] if hidden else ([64,-64,4,-4,2,-2,1,-1] if soft else [0,1,-1])):
   xi=A(0) if hidden else A(h)/(512 if soft else 8)
   speed=I+J*(xi*q*q)
   verify(speed)
   e,r=read(X+speed*(P*P)+J*(h*q*q*P if hidden else A(0)),c)
   s=(edge-e)/(edge-ref)
   a=r/rest
   if h==0 or tag==150:assert s.contains(1) and a.contains(1)
   assert e<edge
   print(tag,P,h,*[t for z in [e,s,a,(1+abs(xi)*q*q).sqrt()] for t in ticks(z)],passed(s),passed(a),sep=',')
