from flint import ctx,arb as A
import numpy as np

def metric(k,c,s):
 x=1+.03*c
 b=.03*k
 u=(b*s)**2/(4*x)
 v=np.sqrt(x+u)
 h=(x+3*u+.015*k*k*c)/v**3
 return v,h,v*h**2*(h-1)**2

def integral(n,k):
 b=A('.03')*k
 total=A(0);q=A(0);hmax=A(0);hmin=A(100)
 for i in range(n):
  ang=A.pi()*A(2*i+1,1)/n
  c,s=ang.cos(),ang.sin()
  x=1+A('.03')*c
  u=(b*s)**2/(4*x)
  v=(x+u).sqrt()
  h=(x+3*u+k*b*c/2)/v**3
  hmax=hmax.max(h.upper());hmin=hmin.min(h.lower())
  total+=v;q+=v*h**2*(h-1)**2
 return total/n,q/n,hmin,hmax

for prec in [128,192]:
 ctx.prec=prec
 print('precision',prec)
 curves={}
 for k in (4,8,5,7):
  L,Q,hmin,hmax=integral(4096,k)
  u=np.linspace(0,2*np.pi,8192,endpoint=False)
  v,h,q=metric(k,np.cos(u),np.sin(u))
  print(k,'L, Q, min, max',*[x.str(10) for x in (L,Q,hmin,hmax)],'periodic check %.10f %.10f'%(v.mean(),q.mean()))
  assert L.contains(float(v.mean())) and Q.contains(float(q.mean()))
  assert hmin>0 and hmax<A('2.1') and L<A('1.005')
  curves[k]=L,Q
 for i,j,gap in [(4,8,'.002'),(5,7,'.001')]:
  l,q=curves[i];L,Q=curves[j]
  a=(L-l)/(Q-q)
  print(i,j,'delta, tuning, reading, max response distortion bound',*[x.str(10) for x in [L-l,a,L-a*Q,a*A('2.1')**2*A('1.1')**2]])
  assert L-l>A(gap) and a>0 and a<A('.02')
  assert (L-a*Q).overlaps(l-a*q)
 e=A('.03')
 phi=A('.6')*(e/2+e**3/8)*(A.pi()/4).sin()/(A.pi()/4)
 assert phi>A('.0081')
 print('harmonic split',phi.str(12))
