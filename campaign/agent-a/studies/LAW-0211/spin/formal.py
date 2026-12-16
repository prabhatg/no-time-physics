from z3 import *
import sympy as S
x,y,s,t,u,v,h,d,z,c,a,b,p,q=Reals("x y s t u v h d z c a b p q")
def prove(n,*args):
    f=SolverFor('QF_NRA');f.add(*args)
    assert f.check()==unsat,n
    print(n,'unsat')
unit=[x>=0,x<=1,y>=0,y<=1,u>=0,v>=0,u<=1,v<=1]
prove('speed budget', x*x+u*u==1,x>=0,u>=0,1-u>x)
prove('density between 0 and 1', *unit,x*x+u*u==1,y*y+v*v==1,c>=-1,c<=1,
        Or(1+x*y+u*v*c<0,1+x*y+u*v*c>2))
prove('density mass error', *unit,u>=1-x,v>=1-y,c>=-1,c<=1,
      Or(x*y+(u*v-1)*c>2*(x+y), x*y+(u*v-1)*c< -2*(x+y)))
prove('recoil mass error',p>0,q>0, p+q<=s,s<=p+q+2, a*s==p+q,
        0<=a,a<=1,(1-a*a)*p*q>p+q)
prove('angle transfer',p>=0,q>=0,c<=1,(p-q)**2>p*p+q*q-2*p*q*c)
prove('near-critical failure',x>=0,1000000*x>999900,3*x<=2)
prove('damped mass error',a>=0,b>=0,a<=1,b<=1,h>=0,z>=0,
       a>=b,a-b<=h,1+z*a-(1+z*b)>z*h*(1+z*b)*(1+z*a))
prove('boost Ward',s*s==1+t*t,s*s*x*x-t*t*x*x!=x*x)
prove('off-shell invisibility',z>=0,p>0,x==0,p+z*x*x!=p)
# Independent full spinor check. Velocities in the lower Dirac component
# are (0,0,a) and (b,0,d), with upper-component norms factored out.
I=S.I
eye=S.eye(2)
pauli=[S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-I],[I,0]]),S.diag(1,-1)]
a,b,d=S.symbols('a b d', real=True)
X=a*pauli[2];Y=b*pauli[0]+d*pauli[2]
n=S.Matrix([0,1,-1,0])
def check(x):
    assert all(S.cancel(q)==0 for q in x)
den=(1+a*a)*(1+b*b+d*d)
r=eye+X*Y
J=[w*Y+X*w for w in pauli]
for M in [r]+J:
    check(S.kronecker_product(M,M)*n-M.det()*n)
    check(M.H*M-M.det()*eye)
D=1+2*a*d+a*a*(b*b+d*d)
assert S.expand(r.det()-D)==0
assert S.expand(D+sum(j.det() for j in J)-2*den+(1-a*a)*(1-b*b-d*d))==0
# p = 2a/(1-a²) in units m=1.
Q=1-b*b-d*d;P=1-a*a
k=S.Matrix([-2*b*P,0,2*a*Q-2*d*P])
delta=(1+a*a)*Q-(1+b*b+d*d)*P
check(k[0]*J[0]+k[2]*J[2]-delta*r)
print('exact Pauli spinor products, norms, singlet and Ward identities')
# Finite log window is nonnegative and equals the relative overlap of shells.
x,c,z=S.symbols('x c z', positive=True)
D=1+x*x-2*x*c
d=(1-x)**2
A=(1+c)/2
assert S.cancel((2-A*d/D)/(D+z*d)-(2/(D+z*d)-A/z*(1/D-1/(D+z*d))))==0
assert S.cancel((A*d/D-(1-A))/D-S.diff((c*c-1)/(2*D),c))==0
print('exact angular and taper identities')
r,s=S.symbols("r s", positive=True)
# Coulomb trial integrals after scaling p/κ. ∫ sin^(2a) cos^(2b) over (0,π/2).
def moment(j):
    return S.gamma(S.Rational(3,2)+j)*S.gamma(S.Rational(5,2)-j)/12
assert S.simplify(moment(1)/moment(0))==1 and S.simplify(moment(2)/moment(0))==5
print("Coulomb moments exact")
a,b,c,d,e,f,g=Reals("a b c d e f g")
prove('pair spin deficit',a>=1,b>=1,c>=0,d>=0,c*c==a*a-1,d*d==b*b-1,
      (c+d)**2*2>(c*c+d*d)*(a+b)**2)
prove('low spin bound',a>=1,b>=1,2*(a*b-1)>(a*a-1)*a*b+2*a*(b*b-1)/b)
prove('rest kinetic polynomial',a>=1,c==a*a-1,2*(a-1)<c-c*c/4)
prove('rest kinetic rational',a>=1,c>=0,c*c==a*a-1,2*(a-1)*(2+c)<2*c*c)
