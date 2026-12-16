from z3 import Reals, SolverFor,unsat
from fractions import Fraction as F
def reject(label,*args):
    s=SolverFor('QF_NRA');s.add(*args);assert s.check()==unsat
    print(label,'unsat')
a,b,c,d,e,f,x,y,u,v=Reals('a b c d e f x y u v')
reject('common line cancels',u>0,v>0,b>0,(a*v-u*b)>0,(a+u*x)*v<=(b+v*x)*u)
reject('two rival terms',x>0,y>=0,a*v<u*b,c*v<u*d,
        (a*x+c*y)*v>=(b*x+d*y)*u)
reject('complement random routing',a+b+c==1,
        a*(d+e+f)+b*(d+e+f)+c*(d+e+f)!=d+e+f)
reject('face symmetry',x==y,y==u,x+y+u==2,x*(x-1)==0)
def K(s,t):return F(1024,1024+10000*(s-t)**2)
def sorter(s):
    p=K(s,32)
    q=(1-p)*(1-(1-K(s,25))*(1-K(s,39)))
    assert 0<p<=1 and 0<=q<=1-p
    return p,q
u,v=sorter(8)
for s in (8,32,25,39):
    a,b=sorter(s)
    if s==32:assert a*v>b*u
    if s in (25,39):assert a*v<b*u
    print('32t',s,'A B',a,b)
print('common threshold',u/(u+v))
