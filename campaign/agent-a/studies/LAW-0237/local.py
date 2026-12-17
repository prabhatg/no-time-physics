"""Symbolic tests of the stress in a local Fermi expansion plus exact domain attacks."""
import sympy as s
import z3 as z
A,B,a,b,j,U,V,w,x=s.symbols('A B a b j U V w x')
t,d=a-1,b-1
J=1+2*A*d+B*d*d
X=A+B*d
W=J+(a-b)*X
# radial Cartesian axis; mixed entries specified through first order
H=s.Matrix([[t+U*x*x,j*x,0,0],[-j*x,d+(w+V)*x*x,0,0],[0,0,d+V*x*x,0],[0,0,0,d+V*x*x]])
# reduce matrix polynomial to order two
def trunc(M):
    return M.applyfunc(lambda y:s.expand(y).coeff(x,0)+x*s.expand(y).coeff(x,1)+x*x*s.expand(y).coeff(x,2))
P=[s.eye(4)]
for i in range(3):
    prod=trunc(H*P[-1])
    P.append(s.eye(4)*s.trace(prod)/(i+1)-prod)
L=P[1]+A*P[2]+B*P[3]
assert s.expand(L[0,1]).coeff(x,1).expand()==s.expand(-J*j)
rr=s.expand(L[1,1]).coeff(x,2)
tt=s.expand(L[2,2]).coeff(x,2)
assert s.expand(rr-J*U-2*W*V)==0 and s.expand(tt-rr-W*w-X*j*j)==0
print('radial, transverse and mixed stress terms exact')
db,dj,da,dd,alpha=s.symbols('db dj da dd alpha')
shift=-(a+b)*j/b**2
H=(db/b-shift)/a
dh=sum(s.diff(H,i)*v for i,v in [(b,db),(a,da),(j,dj),(db,dd)])
Q=alpha+2*U/a+((a+b)**2/b**2-1)*j**2/a**2
D=-3*(dh/a+H**2-Q/b**2)
sub={db:-j,dj:-dd}
assert s.cancel((a*b*D-3*alpha).subs(sub)-3*(dd+2*U+alpha*(a-b))/b)==0
assert s.cancel((3*(2*b*w-j*j-4*b*V)/b**2+3*b*b*H**2).subs(sub)-6*(w-2*V)/b)==0
print('Fermi velocity and acceleration cancel after temporal conservation')
# variation of direct scalar Hessian in leaf rest frame
theta=s.Symbol('theta')
h=[theta,-1,-1,-1]; l=[t,d,d,d]
def Dcoef(k):
    return s.expand(sum(h[i]*(A+B*l[6-i-r-k]) for i in range(4) for r in range(1,4) if len({i,r,k})==3))
assert s.expand(-Dcoef(0)-6*X)==0
assert s.expand(-Dcoef(1)-2*(A+B*t-theta*X))==0
print('independent leading matter curvature coefficients verified')
def test(name,*e,expect=z.unsat):
    sol=z.SolverFor('QF_NRA')
    sol.add(*e)
    out=sol.check()
    print(name,out)
    assert out==expect
J,W,h,X,th,B,t,d,A,m,r,g,tau,x,y,s0=z.Reals('J W h X th B t d A m r g tau x y s')
base=[J>0, W==J+h*X,2*W==th*J,X>0,th>=1,th<2]
test('lapse ordering',*base,h>=0)
test('strict gradient requires negative B',*base,(1-th)*X+B*h>0,B>=0)
test('cold degenerate direction',*base,B==0,th==1,(1-th)*X+B*h==0,expect=z.sat)
test('healthy cold example',*base,A==1,B==-1,t==-.5,d==0,h==t-d,J==1+2*A*d+B*d*d,X==A+B*d,th==1,(1-th)*X+B*h>0,expect=z.sat)
test('pressure counterexample to no drift for B positive',J==1,W==1.5,h==.5,X==1,B==6,W==J+h*X,th==3,2*W==th*J,(1-th)*X+B*h>0,expect=z.sat)
test('cold temporal polynomial',*base,B<0,th==1,h==t-d,J==1+2*A*d+B*d*d,X==A+B*d,1+2*A*t+B*t*t>=0)
test('exact center identity before dividing',r>0,r*x==6*m,r*y==3*g,J*g==2*W*m,J*y!=W*x)
test('vector zero cannot be inverted',J==0,J*x==1)
test('persistence',g>=.4,r>0,tau>0,x>=-r*s0,y<=r*s0,y-x>=tau*g,s0<=1,tau>5*r)
test('rapid transition possible',r==1,s0==1,g==.4,tau==1,x>=-r*s0,y<=r*s0,y-x==tau*g,expect=z.sat)
test('uncalibrated clocks hide gap',t==.5,d==1,t*x==d*y,y==1,expect=z.sat)
