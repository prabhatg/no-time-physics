import sympy as S
import z3 as z
x,y,X,Y,u,q,t=S.symbols('x y X Y u q t',positive=True)
g=(t+q*u**2)/(1-u**2)
assert S.factor((g-t)**3*S.diff(g,u)**2/(g+q)**7-4*u**8/(t+q)**2)==0
F=lambda a:a**3+a+1/(1+a)
assert S.factor((1-x**2)*F(x)-(1-x**5))==0
f=x**2+x*y+y**2+1-1/((1+x)*(1+y))
assert S.factor(F(x)-F(y)-(x-y)*f)==0
assert S.factor((Y*F(x)-X*F(y))*(x+y)-(Y-X)*(F(x)*(x+y)+y*y*f)-f*(X*x*x-Y*y*y))==0
print('exact substitution and divided differences')
x,y,c,d,q,r=z.Reals('x y c d q r')
def no(label,*args):
 s=z.SolverFor('QF_NRA')
 s.add(*args)
 print(label,s.check())
 assert s.check()==z.unsat
no('slope-positive',x>=0,y>=0,(x*x+x*y+y*y+1)*(1+x)*(1+y)<1)
no('single lambda',q>0,x>0,c*q*q*x==d*q*q*x,c!=d)
no('two-wave test',q>0,r>q,c+d*q==x,c+d*r==x,d!=0)
no('diagonal bound',x>=0,x<1,8*(2-7*x**5+5*x**7)>35*2*(1-x*x)**2)
