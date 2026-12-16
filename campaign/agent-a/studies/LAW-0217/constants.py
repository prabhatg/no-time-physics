from rows import rows, A, B, P, rho, pr
from flint import acb as C,ctx
from math import comb
import z3 as z
d=P/3;e=P/4
for a,U,y,H,j,h in rows:
    assert h==0
    J0=U*y+a*H
    J1=U**2*y/2-a*J0/4
    # Jk=integral of t^k beta dt; integral t/beta = J1 + a*J0
    J2=U**3*y/3-a*(J1+a*J0)/6
    d+=j*(U**3*y**3/3-a*J1/2)
    e+=j*(U**4*y**3/4-3*a*J2/8)
M1=rho/B;M2=d/B;M3=e/B
pr('91-group M1 M2 M3, lower M2^2/M1',M1,M2,M3,M2*M2/M1)
assert M2>A('.0650465589') and M2<A('.0650465591') and M3>M2*M2/M1
assert M3>1/(12*B)
ctx.prec=170
# Chamber volume. Two analytic subintervals. Return indeterminate balls
# when a complex quadrature box cannot prove analyticity of either log.
def volume(t):
 def one(u,analytic):
    s=1+2*u-u*u
    if not s.real>0:return C('nan')
    v=u if t==0 else 1-u
    r=s.sqrt()
    z=v/r
    if not (1-z).real>0 or not (1+z).real>0:return C('nan')
    return ((1+z).log()-(1-z).log())/(4*r)
 return C.integral(one,A(t)/2,A(t+1)/2)
V=(volume(0)+volume(1)).real
assert V.rad()<A('1e-25')
C0=1/(8*A.pi()*V)
hard=C0*196/135
near=C0*A('1.494128538495','4e-13')
openC=C0*76/45
raw=hard*A(2).zeta()/A(3).zeta()
pr('V C0 hard-tag hard-nearest open-nearest raw-hard',V,C0,hard,near,openC,raw)
for c in [hard,near,openC]:
    pr('one-hop massless w, gravity J weight',1/(2*A.pi()*c),M2/(2*A.pi()*c))
# integral of b^2*(x+y*b)^3
def I(x,y,l,h):
    return sum(comb(3,j)*x**(3-j)*y**j*(h**(j+3)-l**(j+3))/(j+3) for j in range(4))
# For hard tag one admissible second step on this ray iff 1<=k*a-b<=2.
# k=2: (1+b)/2 .. (2+b)/2. k=3: 1 .. (2+b)/3.
H2=A(0)
for k0 in [2,3]:
 k=A(k0)
 upper=I(2/k,A(0),A(1),A(2))
 lower=I(1/k,A(0),A(1),A(2)) if k0==2 else I(A(1),-1/k,A(1),A(2))
 H2+=(upper-lower)*4/45
def second(N):
    S=A(0)
    for i in range(1,N+1):
        k=A(i)
        l=2-4/(k+1)
        m=2-4/(k+2)
        u=I(A(2),-1/k,l,A(2)) if i==1 else I(2/k,A(0),l,A(2))
        part=u-I(A(2),-1-1/k,l,m)-I(2/(k+1),1/(k+1)-1/k,m,A(2))
        assert part>0
        S+=part
    return S/12+A(0,A(64)/(N+1)**4)
Hopen=second(4096)
assert second(128).overlaps(Hopen)
for c,h in [(hard,H2),(openC,Hopen)]:
 w=1/(2*A.pi()*c)
 pr('bare repeat / C0, calibrated repeat coefficient',h,w**2*C0*h)
 assert h>0 and h*C0<c
# 3 repeated collinear steps with k=l=2 on a positive patch
a,b=z.Reals('a b')
c=2*a-b;d=2*c-a
S=z.Solver()
S.add(2*a>=3,5*a<=8,2*b>=3,5*b<=8,z.Or(c<=1,c>=2,d<=1,d>=2,a+c<=2,c+d<=2,d/3<z.Q(2,5)))
assert S.check()==z.unsat
print('triple-repeat patch obstruction',S.check())
# Uniform upper bound for E[N_s], depth [1,2] in chart units
for p in (5,6):
    r=p-4
    Z=A(1)/4+1/A(r)
    E=(A(1)/2+1/A(p-2))/Z
    D=48*A.pi()*C0*A(2).zeta()**2*E
    pr('p, Z, E b^-2, prefactor',A(p),Z,E,D)
    for j in [1,3,6,9]:
        s=A(10)**(-j);L=2/s
        tail=L**(-r)*(L.log()/r+1/A(r)**2+2/A(r*(r+4)))
        pr('s, tail, occupancy cap, E abs^2 floor, massless normalized',
          s,tail,D*s*s*tail,1/(4**2*D*tail))
