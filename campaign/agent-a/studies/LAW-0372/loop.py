"""UV residues by two reductions. Formal variables, no fitted inputs."""
import sympy as s
from functools import lru_cache

E, M, U, V, X, Y, z, t, L, P, xi = s.symbols("E M U V X Y z t L P xi")
# M = m^2. Formal external shell p^2=M. X=u.q, Y=p.q, z=q^2.
A = 2*E*(E-X)-M+U*X**2+V*z

@lru_cache(None)
def moment(i,j):
    # Pair one u with any remaining u or p. Then pair p's.
    if (i+j)%2: return s.S.Zero
    if i+j == 0: return s.S.One
    if i == 0: return (j-1)*M*moment(0,j-2)/(j+2)
    w = (i-1)*moment(i-2,j) if i>=2 else s.S.Zero
    if j: w += j*E*moment(i-1,j-1)
    return w/(i+j+2)

def shell():
    result = 0
    for (i,j),c in s.Poly(A**2,X,z).terms():
        n=i+2*j
        result+=c*2**n*moment(i,n)
    return s.expand(result)

def shifted():
    # q=tp+ell, ell^2=L. X and Y are ell^0 and ell^3 only in this block.
    a=A.subs({X:t*E+X, z:t**2*M+2*t*(E*X-P*Y)+L},simultaneous=True)
    out=0
    for (i,j,h),c in s.Poly(a**2,X,Y,L).terms():
        if i%2 or j%2: continue
        n=(i+j)//2
        ang=(-1)**(j//2)*s.factorial2(i-1)*s.factorial2(j-1)/(2**n*s.factorial(n+1))
        r=n+h
        out+=c*ang*(r+1)*(t**2*M)**r
    out=s.integrate(s.expand(out),(t,0,1))
    return s.expand(out.subs(P**2,E**2-M))

def check_ward():
    p=s.Matrix(s.symbols('p0:4'))
    k=s.Matrix(s.symbols('k0:4'))
    q=p-k
    eta=s.diag(1,-1,-1,-1)
    dot=lambda x,y: (x.T*eta*y)[0]
    T=p*k.T+k*p.T-eta*(dot(p,k)-M)
    W=T*eta*q-(dot(p,p)-M)*k+(dot(k,k)-M)*p
    assert s.expand(W)==s.zeros(4,1)
    I=2*xi*(q*q.T-eta*dot(q,q))
    assert s.expand(I*eta*q)==s.zeros(4,1)
    # Project with diag(1,1,1,1)=2u*u-eta.
    assert s.expand(s.trace(T+I)/2 - 2*p[0]*k[0]+M -xi*(2*q[0]**2+dot(q,q)))==0

check_ward()
print("SymPy",s.__version__, "Ward, improvement, preferred projection exact")
a,b=shell(),shifted()
assert s.expand(a-b)==0
print("shell and shifted polynomial equal")
a=s.expand(a.subs(E**2,M+P**2))
m0,m2,p4=[s.expand(a).coeff(P,i).coeff(M,2-i//2) for i in (0,2,4)]
assert s.expand(a-m0*M**2-m2*M*P**2-p4*P**4)==0
assert s.expand(a.subs({U:0,V:0})-M**2-4*(M*P**2+P**4)/3)==0
for lab,val in zip(('m4','m2P2','P4'),(m0,m2,p4)):
    print(lab,val)
    print("ordinary",lab,s.expand(val.subs({U:2*xi,V:xi})))
assert s.expand(p4-(U+s.Rational(5,6))**2/5-s.Rational(43,36))==0
assert s.expand(m2.subs({U:2*xi,V:xi})-8*(xi-s.Rational(5,48))**2-s.Rational(359,288))==0
assert m2.subs({U:1,V:-1})<0
print("P4 min 43/36, ordinary m2P2 min 359/288")
print("projected scalar vertex U=1,V=-1 m2P2",m2.subs({U:1,V:-1}))

def full(A,Mval=M):
    # A is a numerator including both vertices, divided by g^2.
    A=A.subs(M,Mval)
    result = 0
    for (i,j,h),c in s.Poly(A,X,Y,z).terms():
        n=i+j+2*h
        result+=c*2**n*moment(i,j+n)
    a=A.subs({X:t*E+X,Y:t*Mval+E*X-P*Y,z:t**2*Mval+2*t*(E*X-P*Y)+L},simultaneous=True)
    out=0
    for (i,j,h),c in s.Poly(a,X,Y,L).terms():
        if i%2 or j%2: continue
        n=(i+j)//2
        ang=(-1)**(j//2)*s.factorial2(i-1)*s.factorial2(j-1)/(2**n*s.factorial(n+1))
        r=n+h
        out+=c*ang*(r+1)*(t**2*Mval)**r
    out=s.integrate(s.expand(out),(t,0,1))
    out=s.expand(out.subs(P**2,E**2-Mval))
    assert s.expand(out-result.subs(M,Mval))==0
    return s.expand(out.subs(E**2,Mval+P**2))

B=2*E-X
pk=M-Y
K=M-2*Y+z
for h in (s.Rational(-1,2),s.S.Zero,s.Rational(1,2)):
    # V = B slash(u) - m + h[slash(p)+slash(k)-2m].
    # Unpolarized coefficient Tr[(slash(p)+m) V (slash(k)+m) V]/2.
    pW=B*E+h*(M+pk)
    kW=B*(E-X)+h*(pk+K)
    W2=B**2+2*h*B**2+h**2*(M+2*pk+K)
    dirac=2*(2*pW*kW+(M-pk)*W2)-4*M*(1+2*h)*(pW+kW)+2*M*(1+2*h)**2*(pk+M)
    D=full(dirac)
    print("Dirac h",h,D)
    assert s.expand(12*D-21*M**2-58*M*P**2-68*P**4)==0
photon=4*(pk-2*E*(E-X))**2
G=full(photon,0)
print("Maxwell",G)
assert s.expand(3*G-16*P**4)==0
# Explicit null kinematic projection of the Maxwell current with one physical polarization.
p=s.Matrix([E,0,0,E]);e=s.Matrix([0,1,0,0])
k=s.Matrix(s.symbols('k0:4'));u=s.Matrix([1,0,0,0])
eta=s.diag(1,-1,-1,-1)
d=lambda p,q:(p.T*eta*q)[0]
B=2*u*u.T-eta
Fp=p*e.T-e*p.T
def twoform(p,e): return p*e.T-e*p.T
def maxwell_current(b):
    Fk=twoform(k,b)
    T=-Fp*eta*Fk.T-Fk*eta*Fp.T+eta*s.trace(Fp.T*eta*Fk*eta)/2
    return s.trace(T*B)
J=s.Matrix([maxwell_current(s.eye(4)[:,i]) for i in range(4)])
assert s.expand((J.T*k)[0])==0
assert s.expand(-d(J,J)-4*(d(p,k)-2*E*k[0])**2)==0
print("Maxwell Ward and transverse current exact")
