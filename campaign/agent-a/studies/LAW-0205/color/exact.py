"""Pure algebra for the commutator inversion, color, and the continuous branch formula."""
import sympy as s
from itertools import product
for sign in [-1,1]:
    # Empty, full, one, hole
    J=s.Matrix([[1,-1,0,0],[-1,1,0,0],[0,0,1,0],[0,0,0,1]])
    c=s.zeros(4)
    c[0,2]=1;c[3,1]=sign
    A=J*c-c*J
    assert J*A-A*J==c and A.H*A*A.H*A==A.H*A
    assert c*c.H+c.H*c==s.eye(4)
for n in range(2,32):
    assert abs((2-n%2)-(2-(n-1)%2))==1
star={u for u in product(range(-1,2),repeat=3) if sum(map(abs,u))<=1}
diff={tuple(a-b for a,b in zip(x,y)) for x,y in product(star,repeat=2)}
assert len(diff)==25
# Spin(10) alternatives
weights=[w for w in product([1,-1],repeat=5) if w.count(1)%2==0]
assert len(weights)==16 and all(tuple(-a for a in w) not in weights for w in weights)
for i,j,k in product(range(5),repeat=3):
    assert sum(w[i] for w in weights)==sum(w[i]*w[j]*w[k] for w in weights)==0
M=[6,3,3,2,1,1]
U=[1,-4,2,-3,6,0]
V=[1,-2,0,-3,2,4]
assert sorted(sum(a*b for a,b in zip(w,[-2,-2,-2,3,3])) for w in weights)==sorted(2*q for q,n in zip(U,M) for _ in range(n))
for u in [U,V]:
    q,a,b,j,_,_=u
    for copies in (1,3,4):
        assert copies*(3*q+j)==copies*(2*q+a+b)==copies*(2-1-1)==copies*4%2==0
        for p in (1,3):
            assert sum(copies*n*y**p for n,y in zip(M,u))==0
for p in (1,2):
    assert sum(n*y**p*z**(3-p) for n,y,z in zip(M,U,V))==-72
print('singlet commutator, 25 translates, both charge tests and mixed obstruction verified')
I=s.I
om=(-1+s.sqrt(3)*I)/2
C=s.diag(1,om,om.conjugate())
S=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
assert C.det().expand()==S.det()==1
assert (C*S*C.H*S.H-om*s.eye(3)).expand()==s.zeros(3)
# Centralizer of the two holonomies at L=4
b=s.symbols("b0:9")
B=s.Matrix(3,3,b)
E=s.Matrix(list(C**4*B-B*C**4)+list(S**4*B-B*S**4))
assert E.jacobian(b).expand().nullspace()==[s.Matrix(s.eye(3).reshape(9,1))]
# Independent Fourier amplitude for a momentum-changing vacuum-to-full vertex
V=4**3
assert sum(I**(1*j+3*j) for j in range(4))*16==V
assert sum(I**(1*j+2*j) for j in range(4))*16==0
print('clock-shift plaquette omega I, holonomy commutant scalar, 32-mode scattering checked')
# Formal e^(ipx), e^(ipy) and their algebraic inverses.
u,v,t=s.symbols('u v t',nonzero=True)
for color in (C,C.conjugate()):
    A=(u*color-color.H/u)/(2*I)
    B=(v*S-S.H/v)/(2*I)
    D=A+I*B
    assert (D.det()+(u**3-u**-3)/(8*I)-(v**3-v**-3)/8).expand()==0
    H=((A-I*B)*D).expand()
    assert H.trace().expand()==3 and (H*H).trace().expand()==6
    rhs=t**3-3*t*t+3*t/2+((u**3-u**-3)**2+(v**3-v**-3)**2)/64
    assert ((t*s.eye(3)-H).det()-rhs).expand()==0
print('Laurent identities for T and T-adjoint times T, both color orientations verified')
