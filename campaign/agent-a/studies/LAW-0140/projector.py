"""Exact exterior algebra for one momentum block of on-shell N=2 superspace."""
from fractions import Fraction as Q
from itertools import product
# Entries are subsets of theta1, theta2, bar1, bar2 in that order.
class Form(dict):
    def __add__(x,y):
        z=Form(x)
        for k,v in y.items():
            z[k]=z.get(k,0)+v
            if not z[k]:del z[k]
        return z
    def __neg__(x):return Form({k:-v for k,v in x.items()})
    def __sub__(x,y):return x+(-y)
    def __rmul__(x,s):return Form({k:v*s for k,v in x.items() if v*s})
    def __mul__(x,y):
        z=Form()
        for i,a in x.items():
            for j,b in y.items():
                if i&j:continue
                inv=sum((j%bit).bit_count() for bit in (1,2,4,8) if bit&i)
                z=z+Form({i|j:a*b*(-1)**inv})
        return z
    def diff(x,i):
        k=1<<i
        return Form({j-k:(-1)**((j%k).bit_count())*v for j,v in x.items() if j&k})
    def top(x):return x.get(15,0)
one=Form({0:1})
th=[Form({1:1}),Form({2:1})]
bar=[Form({4:1}),Form({8:1})]
T=th[0]*bar[0]+th[1]*bar[1]
TT=T*T
eps=[[0,1],[-1,0]]
def wave(i,j,sgn):
    diag=int(i==j)
    return diag*(one-Q(1,2)*TT)+sgn*(2*th[j]*bar[i]-diag*T)
def D(i,x,sgn):return x.diff(i)-sgn*bar[i]*x
def Db(i,x,sgn):
    a=1-i
    return eps[i][a]*(-x.diff(a+2)+sgn*th[a]*x)
for s,i,j,k in product((1,-1),range(2),range(2),range(2)):
    for op in [D,Db]:
        assert not (op(i,wave(j,k,s),s)+op(j,wave(i,k,s),s))
print('32 symmetrized spinor constraints')
for i,j,k,l in product(range(2),repeat=4):
    val=(wave(i,j,1)*wave(k,l,-1)).top()
    assert val==-2*TT.top()*eps[i][k]*eps[j][l]
print('16 momentum-reversed hyper products')
def exp(s):return one+s*T+Q(1,2)*TT
val=sum((exp(s)*exp(s)).top() for s in (-1,1))
assert val==4*TT.top()
# det of [[q1+i q2,q3+i q4],[-q3+i q4,q1-i q2]] is q.q
import sympy as S
q=S.symbols('q1:5',real=True)
F=S.Matrix([[q[0]+S.I*q[1],q[2]+S.I*q[3]],[-q[2]+S.I*q[3],q[0]-S.I*q[1]]])
assert S.expand(F.det())==sum(y*y for y in q)
J=S.Matrix(list(F)).jacobian(q).inv()
E=S.kronecker_product(S.Matrix(eps),S.Matrix(eps))
assert S.simplify(J*E*J.T)==S.eye(4)/2
assert Q(-2*TT.top(),2*val)==-Q(1,4)
print('each unit hyper pair replaces dW dWbar by -Delta4/4')
