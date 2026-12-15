from z3 import *
def check(title,bad):
    s=SolverFor('QF_NRA');s.add(bad)
    r=s.check();print(title,r);assert r==unsat
x,y,z,a,b,c,d,e=Reals('x y z a b c d e')
check('Ward', (y-x)+(z-y)-(a-x)-(z-a)!=0)
check('diamond',(a+b-c-d)**2>4*(a*a+b*b+c*c+d*d))
check('Cayley',And(x*x>=y*y,(x-y)*(x+y)<0))
check('ledger',(x*x-y*y)+(y*y-z*z)+(z*z-a*a)!=x*x-a*a)
check('fan in',(x+y+z)**2>3*(x*x+y*y+z*z))
check('screen pole',And(x*y-z*z!=0,(x*y-z*z)*(e-(a*(y*c-z*d)+b*(x*d-z*c))/(x*y-z*z))
                   !=(x*y-z*z)*e-a*(y*c-z*d)-b*(x*d-z*c)))
check('chronology',And(x<=y,y<z,z<=a,a<=x))
check('no-contact PSD minor',And(x!=0,4*a*b-x*x>=0,a==0,b==0))
check('unit reciprocal contact',And(x>=-1,x<=1,a*a+b*b+x*a*b<0))
check('transverse',And(a*a+b*b+c*c==1,a*(x-a*d)+b*(y-b*d)+c*(z-c*d)!=0,d==a*x+b*y+c*z))
# Exact two-dimensional vanishing by symbolic expansion independent of the coordinates.
import sympy as sp
U,V,A,B=[sp.Matrix(sp.symbols(t+'0 '+t+'1')) for t in 'uvab']
G=sp.Matrix.hstack(U,V,A).T*sp.diag(1,-1)*sp.Matrix.hstack(U,V,B)
assert sp.expand(G.det())==0
print('two-dimensional mixed determinant vanishes')
check('strict screen bound',And(a>=0,b>=0,c>=a+b,4*a*b>c*c))
check('uniform resolvent gap',And(x>=0,y>=0,64*y<=x,x<=1+y,63*y>1))
