from z3 import *
from sympy import Matrix,eye,symbols,expand
a,b,c,d,x,y,r,m,n,u,v=Reals('a b c d x y r m n u v')
def no(tag,*cs):
    t=SolverFor('QF_NRA');t.add(*cs)
    assert t.check()==unsat
    print(tag,'unsat')
no('Ricci gradient',a==0,x*a!=0)
no('one improvement',b>0,a+x*b==0,a+y*b==0,x!=y)
no('relative sign',a<0,b>0,a+x*b==0,x<=0)
no('two transfers',a+b*x==0,c+d*x==0,a*d!=b*c)
no('linear extension',b!=0,d!=0,r!=0,a+b*x==0,c+d*(x+r*y)==0,
   a+b*u==0,c+d*(u+r*v)==0,Or(x!=u,y!=v))
no('Ti Pt envelope',x>=.00185,x<=.00195,y>=.00375,y<=.00385,
    m*(2+a*(x+y))==2*a*(x-y),-10**13*m<=1,10**13*m<=1,Or(a*10**15>55556,a*10**15< -55556))
no('mixed force',19*a+33*b==0,(19*a+826*b)!=(38*a+859*b))
q=Matrix(symbols('q0:3'))
W=eye(3)*q.dot(q)-q*q.T
assert (q.T*W).applyfunc(expand)==Matrix([[0,0,0]])
print('transverse polynomial identity')
no('Newton conflict at qR 8',a==.25,a<=.245971)
no('fixed Ricci value',x==.25,y==x+a*b,b==0,y!=x)
