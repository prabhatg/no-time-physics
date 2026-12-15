"""Twist susceptibility, direct acosh derivatives in angle units."""
from flint import arb as A,ctx
ctx.prec=220
def test(L,W):
 a=2*A.pi()/W
 def d(t):
  b=2+t.cos()
  c=3*(a.cosh()+2)/b
  u=(c-2).acosh()
  dc=c*t.sin()/b
  v=dc/u.sinh()
  ddc=c*(t.cos()/b+2*(t.sin()/b)**2)
  j=(ddc-u.cosh()*v*v)/u.sinh()
  return (u/a)**2-1,2*u*v/a**2,2*(u*j+v*v)/a**2
 x=[d(2*A.pi()*j/L) for j in range(L//2+1)]
 y=[d((2*j+1)*A.pi()/L)[0] for j in range(L//2)]
 w=[(x[j][0],1 if j==0 or 2*j==L else 2) for j in range(L//2+1)]
 z=[(r,2) for r in y]
 signed=z+[(p,-g) for p,g in w]
 e=sum((p+q+r+1).sqrt()*(m*n*k) for p,m in w for q,n in w for r,k in signed)
 h=A(0)
 for p,m in w:
  for q,n in w:
   for (r,k),(_,d1,d2) in zip(w,x):
    E=(p+q+r+1).sqrt()
    h+=(d2/(2*E)-d1**2/(4*E**3))*m*n*k/L**2
 def tick(z):
  k=int((z*10**20).floor().unique_fmpz())
  assert k*(k+1)>0
  return k
 print(W,L,tick(e),tick(h))
for W in [8,12,16]:
 for L in [4,8,16,32]:test(L,W)
