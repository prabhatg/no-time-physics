from sympy import symbols,Rational as R,cancel
import z3 as z

a,b,c,t=symbols('a b c t')
f=lambda x:x/(t+x)
assert cancel((c-a)*f(b)-(c-b)*f(a)-(b-a)*f(c)-t*(b-a)*(c-b)*(c-a)/((a+t)*(b+t)*(c+t)))==0
Q=symbols('Q')
old=1/(Q+R(1,4))+1/(16*(1+Q))
r=R(65,68)
L=R(16,17)
constant=R(16,65)
curvature=L*(R(5,4)-r)-constant
assert curvature>0
assert cancel(1/old-constant-L*Q-curvature*Q/(Q+r))==0
assert cancel(c*t*(a-b)**2+c*Q*b*b-c*(t+Q)*(b-t*a/(t+Q))**2-c*Q*t*a*a/(t+Q))==0
print('exact concavity, inverse pole and mixing checks, C/Z0',curvature)
def no(name,*args):
    sl=z.SolverFor('QF_NRA')
    sl.add(*args)
    assert sl.check()==z.unsat,name
    print(name,'unsat')
x,y,u,v,m,p,q,r,d,e=z.Reals('x y u v m p q r d e')
no('minimization loses concavity',x>=0,y>=0,m>=x*u+y*v,u>=p,v>=q,m<x*p+y*q)
no('passive cut changes sign',x>0,y>x,u>y,v>0,v*(y-x)*(u-y)*(u-x)<=0)
no('error bound lost',d>=0,d<1,m*(1-d)<=x,p*(1+d)>=y,m-p>=q,
   x-y-q+(x+y)*d+q*d*d<0)
no('old static with old mass floor at new charge',x>5*y,y>0,r>=0,4*r<=z.Q(17,4),
   4*r*y*100>=99*z.Q(65,16)*x)
# Single mass moment, (mu² = y) cutoff h>0
no('heat loss',x>0,y>x,m>=0,m*x>m*y)
