"""Ward identity vs transverse fields, singular slice and analytic controls."""
import z3 as z
import sympy as s
def test(tag,expect,*args):
 V=z.Solver();V.add(*args);ans=V.check()
 assert ans==expect
 print(tag,ans)
no,yes=z.unsat,z.sat
u,v,a,b,c,d,e,x,y,g,h,k,t,q=z.Reals('u v a b c d e x y g h k t q')
n,j,r,l=z.Ints('n j r l')
test('top rank loss',no,n>=0,12-7-n<2,n<=3)
test('second transverse mode',no,n==12-7-3,r>=0,r<=4-3,n+r>=4)
test('two fields isolate',no,x==0,y==0,g==0,h==0,z.Or(g!=0,h!=0))
test('one field order-one kernel',yes,x==0,g==0,h!=0)
test('singular one-field complex rival',yes,g*g-h*h==0,g!=0,h!=0)
test('simple jump differential',no,a!=0,b!=0,c!=0,u!=0,v!=0,a+b*u*u+c*v*v==0,2*b*u==0)
test('simple jump obstruction',no,g!=0,g*x*x==0,x!=0)
test('mixed quadratic directions cannot hide',no,g!=0,h!=0,u!=0,g*u*h==0)
test('generic extra force gives pole',no,u==0,2*u*a==b*b,b!=0)
test('singular branch escape',yes,u==0,b!=0,b+q==0)
test('inductive lowest weight',no,n>=1,j>=3,l>=n,j*l<=2*n)
test('mixed higher term',no,n>=1,j>=1,2*n+j<=2*n)
test('correction cancels source',no,b==u*c,x==-c,b+u*x!=0)
test('nonzero pivot implies unique critical sheet',no,g!=0,(x-y)*(x-y)*g==0,x!=y)
test('restricted null allows shifted stationarity',yes,g!=0,x==0,x*g==0,g+x*u!=0)
test('two readings remaining nuisance pivot',no,12*x+12*y==0,6*x==0,z.Or(x!=0,y!=0))
test('axis geometric barrier',no,n>=1,j>=1,2*j<=n,n+j<=2)
test('pairing without mixing fails',no,k!=0,x!=0,k*x==0)
test('hidden metric cancellation',yes,g!=0,h==0,a==g,(g-a)**2+h*h==0)
test('real singular two-field surrogate',no,g*g+h*h==0,z.Or(g!=0,h!=0))
test('complex square ambiguity',yes,g*g-h*h==0,g==1,h!=0)
# Concrete series controls using symbolic exact arithmetic.
X,Q,R,U,T,C=s.symbols('X Q R U T C')
Y=X-Q*C-R*T-Q*R
W=Y**2*(U+Y+C*Q)/2
print('analytic transported branch',Y)
for f in [W]+[W.diff(k) for k in [X,Q,R,T,C,U]]:assert s.expand(f.subs(X,X-Y))==0
assert s.expand(W.diff(U)-Y**2/2)==0
F=X*Q*C+U*X**2/2
pole=s.factor(F.subs(X,-Q*C/U))
assert pole==-C**2*Q**2/(2*U)
print('null on X=0 only',pole)
# non-simple transverse mass counterexample with holomorphic effective null on the punctured base.
W2=(U*X-Q)**2/2
assert W2.subs(X,Q/U)==W2.diff(X).subs(X,Q/U)==0
assert W2.subs(U,0)==Q**2/2
print('double mass zero',W2,'branch',Q/U)
