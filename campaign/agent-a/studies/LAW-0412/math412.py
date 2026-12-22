"""Independent enclosure of flow bounds. No study modules or fitted points."""
from fractions import Fraction as F
from math import factorial
from sympy import Matrix, eye, diag, symbols, zeros, expand

def atan_poly(q,n):
    return sum((-1)**k*F(1,(2*k+1)*q**(2*k+1)) for k in range(n))
# Machin and alternating remainders. Bound pi and the log length by rationals.
lo=16*atan_poly(5,12)-4*atan_poly(239,11)
hi=16*atan_poly(5,11)-4*atan_poly(239,12)
assert lo>F('3.14159') and hi<F('3.14160')
pi=F('3.14159')
def finite(x,k):
    return sum(x**j/factorial(j) for j in range(k+1))
L=F('22.372')
assert finite(L,100)>5200000000
def up(x):
    assert 0<=x<F('.01')
    return finite(x,4)+x**5/F(120)/(1-x/6)

def fmt(x):return f"{float(x):.9g}"
r=F('2.6e9')
g=F('3.545')
assert g*g>4*hi
prod=(96*F('.229')*F('34.82e-6'))**2
s=4*(L+2)/(16*pi*pi)**2
for coupling,extra,lb in [(1,0,'.497'),(1,2,'.470'),(g,0,'.140'),(g,2,'.1325')]:
    M=r*coupling
    x=4*(L+extra)/(16*pi*pi)**2
    rho=3*(up(2*x)-1)/4
    den=(M+117)*(M*rho/2+117)**2
    assert (F(lb)/3/10**9)**3*den<prod
    print('rotating: coupling, extra, s cap, ratio cap, sum floor eV',
          fmt(coupling),extra,fmt(x),fmt(rho),lb)

# The charged table gives bounds for both fixed tensors.
A=F('.671'); B=F('.0153'); X=F('.022')
K=(F('.010334')+F('.01001'))/4
assert (1+X**2)*(F('.6697')+X*K)**2<A**2
assert (1+X**2)*(3*K)**2<B**2
a,b=A*A,B*B
z=s*(a+b)**2
rho=(up(2*z)-1)/4
eta=up(z)*(s*(2*a*b+b*b)+up(z)-1-z)
M=r*g
den=(M+117)*(M*rho+117)*(M*eta+117)
assert (F('1.178')/10**9)**3*den<prod
print('fixed: z cap, ratios, r2 r3 ceilings GeV, largest light floor eV',
      *map(fmt,[z,rho,eta,M*rho,M*eta]),'1.178')

# Verify the real positive control and rotating-rank witness exactly.
C=Matrix([[0,0,1],[1,0,0],[0,1,0]])
E=diag(1,0,0)
B0=Matrix([[0,0,0],[0,0,1],[0,1,0]])
def crossed(R):return (2*R+C*R*C+C.T*R*C.T)/4
q= symbols('q',real=True) # exp(-s/4)
R=((q**4+2*q)*E+(q**4-q)*B0)/3
assert (crossed(R)-q*R.diff(q)/4).applyfunc(expand)==zeros(3)
assert R.subs(q,1)==E
assert expand(R.det()+(q**4+2*q)*(q**4-q)**2/27)==0
h=symbols('h',real=True)
W=E
for j in (1,2):
    e=eye(3)[:,0]+eye(3)[:,j]
    P=e*e.T/2
    W=W-h*P.T*W*P
assert expand(W.det()-h**2*(1-h/4)/16)==0
print('cyclic positive control and two rotating slabs verified')
# The unprojected finite linear control, also covering the projected one.
rho_lin=z/(1-z)
eta_lin=s*(2*a*b+b*b)/(1-z)
den_lin=(M+117)*(M*rho_lin+117)*(M*eta_lin+117)
assert (F('1.040')/10**9)**3*den_lin<prod
print('linear: ratios, largest light floor eV',fmt(rho_lin),fmt(eta_lin),'1.040')
