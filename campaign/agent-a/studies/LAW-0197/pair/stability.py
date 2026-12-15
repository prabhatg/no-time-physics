from flint import arb as A,ctx
from z3 import *
ctx.prec=148
a=A.pi()/4
def w(p):
 return (3*(a.cosh()+2)/(2+(a*p).cos())-2).acosh()/a
def light(p):
 return (9/(2+(a*p).cos())-2).acosh()/a
v=(2+(a*w(1)).cosh())*a.sin()/((2+a.cos())*(a*w(1)).sinh())
assert v>A('.71')
for L in (384,512,768):
 k=A(8)/L
 for n in ([1,2,4] if L==384 else [2]):
  c=4*(A(n)/16)*v*v/(2*(a*L)**3*light(k)**2)
  assert c>A('.000002')
  print(L,n,'quadratic cost per 1e12 units',int((c*10**12).floor().unique_fmpz()))
 for P in (0,2,4):
  # Relative momentum one. One lower radiative level on the same axis,
  # one unit of transverse momentum, and a nonzero transverse projection.
  p=P/2+1;r=P/2-1
  R=a*p;Rleft=-a*r
  X=(Rleft/2).cos();Y=(R/2).cos();U=(a*w(r)/2).cosh();V=(a*w(p)/2).cosh()
  N=(((2+Rleft.cos())*(2+R.cos())/9)*(a*w(r)).sinh()*(a*w(p)).sinh()).sqrt()
  J=((R+Rleft)/4).sin()*(X+Y+(X*U+Y*V)*(U+V))/(3*N*((R-Rleft)/4).cos())
  omega=(light(k)**2+(light(P)**2 if P else 0)).sqrt()
  assert J>0 and omega<[1,2.5,4][P//2] and omega<w(p)+w(r)
  z=(a*k/2).sin()**2
  bright=z/(z+(a*P/2).sin()**2)
  assert bright>0
  print(L,P,'odd channel nonzero below two-charge energy')
x,y,c,t,u,d,h,v,b,z=Reals('x y c t u d h v b z')
def no(label,*terms):
 s=SolverFor('QF_NRA');s.add(*terms);assert s.check()==unsat;print(label,'unsat')
no('zero axial charge, counterflow',x==y,x>0,v>0,Or(x-y!=0,v*x+v*y<=0))
no('negative quadratic gain',t>0,c>0,x>0,t*y==-c*x,t*(t*y*y+2*c*x*y)!=-c*c*x*x)
no('paired pencil',u==h*x+b*y,v==b*x+h*y,u==z*x,v==-z*y,
   Or((h+b)*(x+y)!=z*(x-y),(h-b)*(x-y)!=z*(x+y)))
no('one pole residual',x>=y,d>=0,t>=0,y+d>0,(x+d)>0,
   (x-y)+t/(y+d)-t/(x+d)<x-y)
no('positive polynomial remainder',x>=0,x<=Q(16,100),x**14>=Q(1,10**11))
no('negative Rayleigh',x>0,y>0,t<0,x+y+t<0,x+y>=-t)
no('collective edge',c>0,u>0,y>u,(y+2*c)/u<=y/u)
