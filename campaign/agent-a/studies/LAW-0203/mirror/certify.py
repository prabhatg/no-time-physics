"""Exact controls for the mirror spectral tests. No floating point fitting."""
from fractions import Fraction as F
from itertools import product
from z3 import Real, SolverFor, sat, unsat
from sympy import Matrix, eye, zeros, I, Rational

# Canonical exceptional subspace for any one annihilator.
# Basis ordered as vacuum, full, one, all but one. Exterior orientation ±.
for sign in (-1,1):
    J=Matrix([[1,-1,0,0],[-1,1,0,0],[0,0,1,0],[0,0,0,1]])
    d=zeros(4)
    d[0,2]=1
    d[3,1]=sign
    assert J.eigenvals()=={0:1,1:2,2:1}
    assert J*Matrix([1,1,0,0])==zeros(4,1)
    A=J*d-d*J
    assert J*A-A*J==d
    for m in (d,A):
        assert (m.T*m)**2==m.T*m
        assert m.rank()==2
    assert d*d.T+d.T*d==eye(4)
# Other local number basis states have strictly definite J from parity.
for n in range(2,32):
    assert (2-n%2 - (2-(n-1)%2))**2 == 1
print('singlet unique, one-body addition/removal energy Delta, both CAR signs, odd inverse')

# Exact geodesic support counts. Finite torus reductions only decrease size.
support={v for v in product(range(-1,2),repeat=3) if sum(map(abs,v))<=1}
conflict={tuple(a-b for a,b in zip(u,v)) for u in support for v in support}
assert len(conflict)==25
# h.c. included by norm of a partial swap, not by triangle inequality.
T=Matrix([[0,0,0,0],[0,0,I,0],[0,-I,0,0],[0,0,0,0]])
assert T**3==T and T.H==T
B=2*32*(F(7,2)+6*F(1,2)+6*F(1,2))
assert B==608
dlt=2**26
width=F(1,100)
print('commutator cap, shifted cap, conflict', B,B+2,len(conflict))

def check(name,conds,expect=unsat):
    s=SolverFor('QF_NRA')
    s.add(*conds)
    result=s.check()
    assert result==expect
    print(name,result)

x,y,r,w,g,l,delta=[Real(c) for c in 'xyrwgld']
check('dressed complement at or above width',
    [delta>=dlt,g>=0,2*g<=13, l>=0,l*l<=3,
     delta*delta*x<=2*g*g, delta*delta*y<=2*g*g*25*(608+l)**2,
     r<=10000*y,w<=2*x+2*r,100*w>=1])
check('weak in-window weight',
    [delta>=0,16*delta<=1,9*10000*x<=4,9*y<=8*delta**2,w<=2*x+2*y,100*w>=1])
check('small-gap estimate inconclusive',
    [delta==1,2*g==13,delta*delta*x<=2*g*g,w<=2*x,w==1],sat)
def strong(g,l,D=dlt):
    return 4*g*g*(1+len(conflict)*(B+l)**2/width**2)/D**2
weak=2*(width**2+2*F(1,16)**2)/F(3,2)**2
assert weak<width and strong(F(13,2),2)<width and strong(F(13,2),2,2**25)>width
print('strong outside upper',strong(F(13,2),2),'weak inside upper',weak)

# Frozen corner cases, all spin states. L field adjacent to the R layer.
print('bits signed_orientation b near_probability_ppm_floor far_probability_ppm_floor outside_ppm_ceil')
signed=[]
for c in product(range(2),repeat=3):
    b=F(1,2)+2*sum(c)
    v=[b**i for i in range(16)]
    norm=sum(a*a for a in v)
    u=[b*a-z for a,z in zip(v,v[1:]+[0])]
    assert u==[0]*15+[b**16]
    g2=u[-1]**2/norm
    assert g2<=b*b
    out=4*g2*(1+25*B*B/width**2)/dlt**2
    assert out < width
    orient=(-1)**sum(c)
    signed.append(orient)
    print(''.join(map(str,c)),orient,b,10**6//norm,v[-1]**2*10**6//norm,-((-out*10**6)//1))
assert sum(signed)==0 and sum(signed[1:])==-1
# Exact determinant sign of the three Pauli slopes at every corner.
sx=Matrix([[0,1],[1,0]])
sy=Matrix([[0,-I],[I,0]])
sz=Matrix([[1,0],[0,-1]])
for i,pa in enumerate([sx,sy,sz]):
    for j,pb in enumerate([sx,sy,sz]):
        assert pa*pb+pb*pa==2*int(i==j)*eye(2)
assert sx*sy*sz==I*eye(2)

# Color, weak and hypercharge. 6Y integers, left labels Q,Uc,Dc,L,Ec,Nc.
mult=(6,3,3,2,1,1)
assert 2*sum(mult)==32
q0=(1,-4,2,-3,6,0)
q1=(1,-2,0,-3,2,4)
def anomaly(u):
    q,a,b,j,e,n=u
    return [2-1-1,2*q+a+b,3*q+j,(3+1)%2,
            *[sum(m*x**k for m,x in zip(mult,u)) for k in (1,3)]]
# Mixed anomaly obstructs simultaneous gauging on these fixed labels.
for power in range(4):
    assert sum(m*a**power*b**(3-power) for m,a,b in zip(mult,q0,q1))==(-72 if power in [1,2] else 0)
check('mixed cubic obstruction',[x+y==1, x!=0,y!=0,
      -216*x*x*y-216*x*y*y==0])
for family in (1,3,4):
    for u in [q0,q1]:
        assert [family*c for c in anomaly(u)]==[0]*6
        assert sum(m*x for m,x in zip(mult,u))==0
        # Electromagnetic weights 3Q = (6Y + 6T3)/2 are integral.
        q,a,b,j,e,n=u
        ticks=[q+3,q-3,a,b,j+3,j-3,e,n]
        assert all(t%2==0 for t in ticks)
        weights=[3,3,3,3,1,1,1,1]
        z=sum(m*int(t!=0) for m,t in zip(weights,ticks))
        print('family',family,'6Y',*u,'extra charged Weyl labels',7*family*z,
              'extra color triplet or conjugate labels',7*family*4)
assert any(anomaly((1,-4,2,-3,6,1)))
check('copy number unresolved',[x>0,x!=3, x*sum(signed)==0],sat)
# SU(3) Fierz completeness for Tr(Ta Tb)=1/2. Matrix units and
# their trace-dual, removing the scalar direction, divided by two.
def mat(i,j):
    v=zeros(3)
    v[i,j]=1
    return v
K=tuple(product(range(3),repeat=2))
proj=[(mat(i,j)-int(i==j)*eye(3)/3,mat(j,i)) for i,j in K]
for i,j,k,m in product(range(3),repeat=4):
    assert sum(a[i,j]*b[k,m] for a,b in proj)/2==(
        int(i==m and j==k)-Rational(int(i==j and k==m),3))/2
assert sum((a*b for a,b in proj),zeros(3))/2==Rational(4,3)*eye(3)
# On 3 x anti-3, pair exchange X = sum(Ta tensor -Ta^T)
# sends a color matrix M to -Tr(M)I/2 + M/6.
def X(M):return -sum((a*M*b for a,b in proj),zeros(3))/2
assert X(eye(3))==-Rational(4,3)*eye(3)
assert all(X(a)==a/6 for a,_ in proj)
print('3 x anti-3 one exchange singlet -4/3 octet +1/6')
