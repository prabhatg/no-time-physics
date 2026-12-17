import sympy as sp
from z3 import SolverFor,Reals,Or,unsat
u,y,Q,t,b,W=sp.symbols("u y Q t b W")
A=lambda z: 12/((z+1)*(z+4))
B=lambda z: 192/((z+4)*(z+16))
L=32*(y+1)**2*(y+10); M=(y+16)**2*(2*y+5)
assert sp.cancel(L*A(u)+2880-M*B(u)-
    2880*(u-y)**2*(u+2*y+21)/((u+1)*(u+4)*(u+16)))==0
assert sp.cancel(B(y).diff(y)/A(y).diff(y)-L/M)==0
X=lambda z:u/(u+z)
assert sp.cancel(X(4)-4*X(1)+3-A(u))==sp.cancel(X(16)-4*X(4)+3-B(u))==0
D=1/Q+(1-b)/b/(Q+t/b)
assert sp.cancel(1/(Q*D)-(t+b*Q)/(t+Q))==0
assert sp.expand((W+Q*y)**2/Q-W**2/Q-2*W*y-Q*y**2)==0
print('exact tangent, paired waves, two poles, local readout')
def prove(tag,*args):
    s=SolverFor('QF_NRA');s.add(*args)
    z=s.check();print(tag,z);assert z==unsat
a,b,c,d,e,l,m,g=Reals("a b c d e l m g")
prove('remainder',a>0,b>0,(a-b)**2*(a+2*b+21)<0)
prove('threshold t>=2',a>=32,192*9>(a+4)*(a+16))
prove('alternate',a==-e,b-4*a==5*e,c-4*b==-5*e,Or(b!=e,c!=-e))
prove('lower bound',l>=0,m>=0,a>=-e,b<=e,c>=-e,
      g+m*(c-4*b)<=l*(b-4*a),g>5*(l*e+m*e))
prove('positive Euclidean readout',a>0,b*b+a/4<=0)
