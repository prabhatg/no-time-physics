from inverse import *
from sympy import symbols, cancel, diff
r,z=symbols('r z')
p=2*r/(1-r**2)
e=(1+r**2)/(1-r**2)
assert cancel((3-1/e)/2-(2-1/e-(1+1/e)*(e-1)**2/(2*p**2)))==0
assert cancel(diff(p,r)/(p*p*2*(e-1))*(1-1/(1+z*r*r)**2)-(1-r**4)*z*(2+z*r*r)/(8*r*r*(1+z*r*r)**2))==0
print('exact singlet and substitution')
L=sum(moment(a) for a in R)*electron**2/Z
# Stable 1-X for k in electron units. For distant rows use inverse-moment enclosures.
def excess(k):
 t=(k*electron)**2
 total=A(0)
 for a,u,c,d in R:
  if t<a*A("1e-6"):
   total+=moment((a,u,c,d))*t*A(1).union(a/(a+t))
  else:
   total+=at0(a,u,c,d)-value(-t,(a,u,c,d))
 delta=total/Z
 return delta/(1-delta)-c0*t
def trap(n):
 # Using u mesh, monotone Y and last-cell weight W. First interval uses 0≤Y≤Lp².
 def term(u):return (1-u**4)*4*(2+4*u**2)/(8*(1+4*u**2)**2)*((3-(1-u**2)/(1+u**2))/2)**2
 def mass(u):return 2*u/(1-u*u)
 a=A(1)/n
 b=4*L/(1-a*a)**2
 ans=A(0).union(b*(2+b*a*a)*term(A(0).union(a)).upper())/n
 x=excess(mass(a))
 for j in range(1,n):
  l=A(j)/n
  h=A(j+1)/n
  y=excess(mass(h)) if j<n-1 else W-1
  assert 0<x<y
  v=x.union(y)
  u=l.union(h)
  ans+=term(u)*v*(2+v)/u**2/n
  x=y
 pr('uniform mesh, subtracted difference times m², endpoints',A(n),8*alpha**2*ans.lower(),8*alpha**2*ans.upper())
def fine(n):
 # Use geometric endpoint meshes to control both tails.
 umin=A(1)/10**5;umax=1-A(1)/10**7
 def term(u):return (1-u**4)*4*(2+4*u**2)/(8*(1+4*u**2)**2)*((3-(1-u**2)/(1+u**2))/2)**2
 def mass(u):return 2*u/(1-u*u)
 b=4*L/(1-umin*umin)**2
 ans=A(0).union(b*(2+b*umin**2)*term(A(0).union(umin)).upper())*umin
 grid=[umin*(A(1)/2/umin)**(A(j)/n) for j in range(n)]+[1-A('.5')*(2*(1-umax))**(A(j)/n) for j in range(n+1)]+[A(1)]
 x=excess(mass(umin))
 for l,h in zip(grid,grid[1:]):
  y=excess(mass(h)) if h<1 else W-1
  assert 0<x<y
  v=x.union(y)
  u=l.union(h)
  ans+=term(u)*v*(2+v)/u**2*(h-l)
  x=y
 pr('graded cells, subtracted difference times m², endpoints',A(2*n+2),8*alpha**2*ans.lower(),8*alpha**2*ans.upper())
trap(512)
fine(3000)
