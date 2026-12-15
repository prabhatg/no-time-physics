"""Full independent asinh sums and divided differences. hol.log units 10^-20."""
from flint import arb as A,ctx
ctx.prec=300
h=A('1e-22')
def check(W,L,j,k):
 a=A.pi()/(W//2)
 def symbol(i,phase):
  t=(2*A.pi()*i+phase)/(2*L)
  b=3-2*t.sin()**2
  return (2*((3*(a/2).sinh()**2+3*t.sin()**2)/b).sqrt().asinh()/a)**2
 bare=[symbol(i,0) for i in range(L)]
 def energy(phase):
  twisted=[symbol(i,phase) for i in range(L)]
  return sum((s+t+u-2).sqrt() for s in bare for t in bare for u in twisted)
 zero=energy(0)
 d=energy(A.pi())-zero
 err=2*30*L**3*10**12*h**2/(1-(1000*h)**2)
 q=(energy(h)+energy(-h)-2*zero)/h**2+A(0,err.upper())
 for val,n in [(d,j),(q,k)]:
  assert n<val*10**20<n+1
 return int(k<0)
rows=[list(map(int,r.split())) for r in open('hol.log')]
assert [(r[0],r[1]) for r in rows]==[(w,l) for w in [8,12,16] for l in [4,8,16,32]]
print('negative curvature cases',sum(check(*row) for row in rows),'of',len(rows))
from itertools import product
def cross(W):
 a=A.pi()/(W//2)
 def f(i,n):
  u=(A.pi()*i/n).sin()
  x=((3*(a/2).sinh()**2+3*u**2)/(3-2*u**2)).sqrt()
  return (2*x.asinh()/a)**2
 e=[f(i,192) for i in range(192)]
 def c(k):return sum(e[j]*(A.pi()*j*k/96).cos() for j in range(192))/192+A(0,'1e-75')
 assert 482*A(-190).exp()/(1-A(-192).exp())<A('1e-75')
 U=3*e[96]-2
 E=c(1)**2/(8*U**2*U.sqrt())
 B=5*c(1)**4/(128*U**3*U.sqrt())
 # Pauli color trial, independent characteristic polynomial of 2x2 at each point
 vals=[f(i,8) for i in range(8)]
 d=0
 for i,j,k in product(range(8),repeat=3):
  odd=[(vals[t]-vals[(t+4)%8])/2 if t%4!=2 else A(0) for t in (i,j,k)]
  root=vals[i]+vals[j]+vals[k]-2
  x,y,z=odd
  upper=root-x-y
  lower=upper-2*z
  det=upper*lower-x*x-y*y
  d+=(upper+lower+2*det.sqrt()).sqrt()/2-root.sqrt()
 d/=512
 return -c(1),c(2),B,E,d,d/(12*B)
t=open('bulk.log').read().splitlines()
for i,w in enumerate([8,12,16]):
 row=t[2*i].split()[2::2]+[t[2*i+1].split()[4],t[2*i+1].split()[-1]]
 for x,u in zip(cross(w),row,strict=True):
  assert int(u)<x*10**10<int(u)+1
print('bulk floors, range-two terms and Pauli trials verified')
fr=[r.split() for r in open('finite.log')]
for row,raw in zip(fr,rows,strict=True):
 W,L,_,v=raw
 assert row[:2]==[str(W),str(L)] and row[-1]==('all' if v>0 else 'partial')
 a=2*A.pi()/W
 def b(t):
  y=(t/2).sin()
  return (2*((3*(a/2).sinh()**2+3*y*y)/(3-2*y*y)).sqrt().asinh()/a)**2-1
 c=d=A(0)
 for i in range(L):
  t=2*A.pi()*i/L
  c-=b(t)*t.cos()/L
  d+=(b(t+h)-b(t-h))*t.sin()/(2*L*h)
 d+=A(0,'1e-40')
 m=1+3*b(A.pi())
 assert c>d>0
 C=5*c*c*d*d/(128*m**3*m.sqrt())
 for x,z in zip((c,d,C),row[2:5],strict=True):assert int(z)<x*10**10<int(z)+1
print('finite first-link derivatives and Hessian constants verified')
