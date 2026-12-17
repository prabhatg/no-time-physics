"""Compute the drift normal to K=M†M and extract a mixed potential coefficient."""
from sympy import I,Matrix,symbols,diag,eye,expand,simplify,conjugate,trace
from flint import arb as A,ctx
from z3 import Reals,SolverFor,sat,unsat
ctx.prec=168

# General complex Yukawas. At H=(0,h), m and N real in a PQ frame.
m,N,v,h,C,a,b,c,d,g,Y=symbols('m N v h C a b c d g Y',real=True)
y=a+I*b
w=c+I*d
T=a*a+b*b+c*c+d*d
M=Matrix([[0,m*v,y*h],[m*v,0,w*h],[y*h,w*h,N*v]])
def full(A,mass):return diag(A,Matrix([[0,mass],[mass,0]]))
F=full(M,m*v)
K=(F.H*F).applyfunc(expand)
# In units 16π², the gauge-linear term is -3 per charged field
# in the quartic and per charged fermion in the Yukawa vertex.
def cas(i):return 0 if i==2 else C
dF=Matrix(5,5,lambda i,j:-3*(cas(i)+cas(j))*F[i,j])
# At fixed number of Higgs legs k subtract 3*k*C from scalar coefficient.
dS=Matrix(5,5,lambda i,j:sum(-3*(cas(i)+cas(j)+k*C)*K[i,j].coeff(h,k)*h**k for k in range(3)))
drift=dS-(dF.H*F+F.H*dF)
g3=3*(3*g*g-2*g*Y+Y*Y)/4
g4=3*g*Y
source=diag(g3+g4,g3+g4,0,g3,g3)*h**2
# Neutral and charged orientations may be interchanged within either doublet.
total=expand(trace(K*(drift+source)))
pure=total.coeff(v,4)
mixed=total.coeff(v,2).coeff(h,2)
assert simplify(pure-24*C*m**4)==0
assert simplify(mixed-6*C*T*(m*m-N*N)-3*m*m*(3*g*g+Y*Y))==0
assert simplify(total.subs({C:0,g:0,Y:0}))==0
print('Complex five-component trace identity and uncharged null passed')

# A single gauge-only matching condition does not imply protection.
r,q,u,j,p,z,k,t,L=Reals('r q u j p z k t L')
def test(name,conditions,expect=unsat):
    s=SolverFor('QF_NRA')
    s.add(*conditions)
    assert s.check()==expect
    print(name,expect)
test('gauge_normal_nonzero',[q>0,u>0,(-6*q)*u==(-12*q)*u])
test('mixed_at_zero_mixing',[r>0,q>0,p>=0,3*r*r*(3*q*q+p*p)<=0])
test('diagonal_spectator_tune',[q>0,u>0,(-6*q+j)*u==(-12*q)*u],sat)
test('pure_vs_mixed',[r>0,q>0,t>=0,24*q*r**4==0,6*q*t*(r*r-z*z)+3*r*r*(3*q*q+p*p)==0])
test('local_and_single_log_removed',[(r+q*(L-k)+u*(L-k)**2)-2*(r+q*L+u*L**2)+(r+q*(L+k)+u*(L+k)**2)!=2*u*k*k])
# Numerical inputs are physical scales in GeV.
B=16*A.pi()**2
m=A(1100);N=A('9059.320649');T=A('.02549897756')**2;h2=A(246)**2/2
g=4*A.pi()/A('29.57');Y=4*A.pi()*3/(5*A(59))
target=A('.0989117643118')
k=A(2).log()
gap=((N-m)**2+4*T*h2).sqrt()/2-(N-m)/2
def row(label,*args):print(label,*(x.str(11) for x in args))
def split(X):return gap*(X-m+gap)/h2
def show(g,Y):
    C=(3*g+Y)/4
    row('g2sq gYsq C fractional_drift_per_lnmu',g,Y,C,6*C/B)
    D0=6*C*m**4/B**2
    Dg=3*m*m*(3*g*g+Y*Y)/(4*B**2)
    def mix(X,S):return 6*C*S*(m*m-X*X)/(4*B**2)
    D=Dg+mix(N,T)
    row('D0 Dg Dy D 2Dln2sq ratio_to_ref',D0,Dg,mix(N,T),D,2*k*k*D,2*k*k*D/target)
    assert D>0
    def tune(X):return Dg+mix(X,split(X))
    lo=110100;hi=20000000
    while hi>lo+1:
        mid=(lo+hi)//2
        if tune(A(mid)/100)>0:lo=mid
        else:hi=mid
    l=A(lo)/100;h=A(hi)/100
    assert tune(l)>0 and tune(h)<0
    ylo=split(l).sqrt();yhi=split(h).sqrt()
    row('N_low N_high y_low y_high D_low D_high',l,h,ylo,yhi,tune(l),tune(h))
row('gap',gap)
for s in [A(1),A('.9'),A('1.1')]:
    show(s*g,s*Y)
