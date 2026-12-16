from flint import arb as A,ctx
ctx.prec=112
n=256
nodes=[((x+1)/2,w/2) for i in range(n) for x,w in [A.legendre_p_root(n,i,weight=True)]]
m=A(1)/2;L=A(4)
def run(w):
 dirac=scalar=A(0)
 for u,W in nodes:
  for v,V in nodes[:n//2]:
   a=u*v;b=u-a
   x=a+b*w;y=b+a*w;C=a*x+b*y
   D=16*w**2-(16*w-8)*(x+y)+8*w*C+8*x*y
   S=4*(x*x+y*y)-8*C-6*(x+y)*C+3*C*C
   t=C+(1-u)*m*m;B=C+(1-u)*L*L
   r=(B/t).log()/(B-t)
   J=(1/t-1/B)**2
   H=-2*(1/t+1/B-2*r)
   K=-6*(2-(t+B)*r)
   weight=2*W*V*u*(1-u)
   dirac+=weight*(D*J+10*w*H)
   scalar+=weight*((D+S)*J+(10*w-6-9*(x+y)+9*C)*H+3*K)
 return dirac,scalar
# 2 signs x 4 mass coefficients x 2 dimensions x 2 remainder norms x 2 Chebyshev.
R=A('.10').exp()
err=64*10**7*R**(-2*n+1)/(R-1)
assert err<A('1e-12')
print('pair absolute quadrature error below',err.upper().str(10))
for w in [A(0),A(1)/2,A(4)/5]:
 t=run(w);u=run(-w)
 v=[i+j+A(0,err.upper()) for i,j in zip(t,u)]
 print(w.str(5),*[i.str(15) for i in v])
 if w==0:orig=v
 else:
  assert min(i-j for i,j in zip(v,orig))>0
  print('subtracted',*[(i-j).str(13) for i,j in zip(v,orig)])
  assert all(i<j for i,j in zip(t,u))
