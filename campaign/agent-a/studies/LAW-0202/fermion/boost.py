from scores import *
from math import isqrt
def sqrt_matrix(H):
 # Point proposal Y, with a Sylvester residual certificate.
 n=H.nrows()
 e,v=np.linalg.eigh(midpoint(H))
 c=(v*np.sqrt(e))@v.T
 Y=arb_mat(((c+c.T)/2).tolist())
 R=H-Y*Y
 for i in range(n):
  assert Y[i,i]>1+sum(abs(Y[i,j]) for j in range(n) if i!=j)
  assert H[i,i]>1+sum(abs(H[i,j]) for j in range(n) if i!=j)
 # inverse of X -> sqrt(H) X + X Y costs <=1/2 in F norm
 err=sum(R[i,j]*R[i,j] for i in range(n) for j in range(n))
 assert err.upper()<A('4e-24')
 for i in range(n):
  for j in range(n):Y[i,j]+=A(0,A('1e-12'))
 return Y

def ingredients(data):
 D,C,T,f=data
 h=D+C+T;d=arb_mat(D)
 for i in range(d.nrows()):d[i,i]=d[i,i].sqrt()
 return D,h,h*h-D*D,d*f,(sqrt_matrix(h)-d)*f

def model(Q,L):
 D,h,V,f0,f1=Q
 for j in range(D.nrows()):
  for i in range(j):
   if i//L!=j//L:assert D[i,i]<D[j,j]
 return V

def bound(X,u,c):
 # squared-frequency denominator X, source u
 M=midpoint(X-u*u.transpose()*(2/c))
 x=np.sqrt(np.linalg.eigvalsh(M)[0])
 y=A(str(x))
 def test(z):
  h=arb_mat(X)
  for j in range(X.nrows()):h[j,j]-=z*z
  spd(h)
  return 2*(u.transpose()*h.solve(u))[0,0]
 eps=A('2e-9')
 assert test(y-eps)<c<test(y+eps)
 return y+A(0,eps)

def run(n,N,k,R,Ps):
 base=get(n,N,0,k,R)
 d0,h0,V0,v0,u0=ingredients(base)
 masses=[A('1.50'),A('1.99')]
 costs=[susceptibility(h0,base[3],m,True) for m in masses]
 L=len(orbits(N));a=1/A(k) if k else A(0)
 for P in Ps:
  Q=ingredients(get(n,N,P,k,R));D,H,V,f,u=Q
  model(Q,L)
  off=arb_mat(V)
  for i in range(V.nrows()):
   for j in range(V.ncols()):
    if i//L!=j//L:off[i,j]=V0[i,j]
  T=2*pole((A(0),A(0),A(P)/2),a)
  for mode,Vnew,unew in [('lab',V,u),('off',off,u),('source',V,u0),('both',off,u0),('all',V0,u0)]:
   for tag,m,c in zip((150,199),masses,costs):
    y=bound(D*D+Vnew,f+unew,c)
    S=(T-y)/((4+A(P)**2).sqrt()-(m*m+A(P)**2).sqrt())
    speed=((y*y-m*m)/P**2).sqrt()
    assert abs(S-1)<A('.01') or abs(S-1)>A('.01')
    assert abs(speed-1)<A('.01') or abs(speed-1)>A('.01')
    print(n,N,k,R,P,mode,tag,*[b for x in (c,y,S,speed) for b in tick(x)],int(abs(S-1)<A('.01')),int(abs(speed-1)<A('.01')),sep=',',flush=True)
if __name__=='__main__':
 print('n,N,k,R,P,mode,m,cLow,cHigh,poleLow,poleHigh,Slo,Shi,vlo,vhi,gapPass,speedPass')
 for k in (64,128,0):run(10,26,k,2,[2,1,3])
 for k in (128,0):run(14,26,k,3,[2])
