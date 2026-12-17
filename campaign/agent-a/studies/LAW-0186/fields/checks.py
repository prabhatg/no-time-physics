import z3 as z
def theorem(name,goal,*assumptions):
    s=z.SolverFor('QF_NRA')
    s.add(*assumptions,z.Not(goal))
    status=s.check()
    print(name,status)
    assert status==z.unsat
x,y,a,b,d,h=z.Reals('x y a b d h')
theorem('site-square',d*(d*(x*x+y*y)-2*h*(x*a+y*b))==(d*x-h*a)**2+(d*y-h*b)**2-h*h*(a*a+b*b))
u=(a*a-b*b)*x+2*a*b*y
v=2*a*b*x-(a*a-b*b)*y
r=a*a+b*b
theorem('link-length',u*u+v*v==r*r*(x*x+y*y))
theorem('link-energy',a*u+b*v==r*(a*x+b*y))
theorem('link-involution',z.And((a*a-b*b)*u+2*a*b*v==r*r*x,2*a*b*u-(a*a-b*b)*v==r*r*y))
theorem('strict-static-shift',(x+a)**2-(y+a)**2>x*x-y*y,x>y,a>0)
theorem('insufficient-precision',z.Not(z.And(x-2*b>=z.RealVal('.99'),x+2*b<=z.RealVal('1.01'))),b>z.RealVal('.005'))
p,q,v=z.Reals('p q v')
theorem('offset-free-elimination',v*(x*q-y*p)==x*y*(y-x),v*p==x*(x+2*a),v*q==y*(y+2*a))
theorem('offset-free-identifiable',v==h,(x*q-y*p)!=0,v*(x*q-y*p)==x*y*(y-x),h*(x*q-y*p)==x*y*(y-x))
