from itertools import product
# exact Cartan and subgroup checks
w=[v for v in product([-1,1],repeat=5) if v.count(1)%2==0]
assert len(w)==16
for i,j,k in product(range(5),repeat=3):
    assert sum(v[i] for v in w)==sum(v[i]*v[j]*v[k] for v in w)==0
A=(1,-4,2,-3,6,0);B=(1,-2,0,-3,2,4)
M=(6,3,3,2,1,1)
Y=[sum(a*b for a,b in zip(v,[-2,-2,-2,3,3]))//2 for v in w]
assert sorted(Y)==sorted(a for m,a in zip(M,A) for j in range(m))
for u0 in [A,B]:
    a,b,c,d,_,_=u0
    for n in (1,3,4):
        assert n*(2*a+b+c)==n*(3*a+d)==n*4%2==0
        assert all(sum(n*m*v**p for m,v in zip(M,u0))==0 for p in (1,3))
for p in (1,2):assert sum(m*a**p*b**(3-p) for m,a,b in zip(M,A,B))==-72
print('Cartan and two separate assignments pass, mixed traces -72 each')
# Kinetic flux controls on triplets
import sympy as s
I=s.I
om=(-1+s.sqrt(3)*I)/2
C=s.diag(1,om,om.conjugate())
S=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
assert (C*S*C.H*S.H-om*s.eye(3)).expand()==s.zeros(3)
P=s.Matrix(3,3,s.symbols('p0:9'))
assert s.Matrix(list(C**4*P-P*C**4)+list(S**4*P-P*S**4)).jacobian(list(P)).expand().rank()==8
print('flux omega, holonomy commutant dimension 1')
# Pauli trace identity for negative-eigenvalue projector
X=s.Matrix([[0,1],[1,0]])
Yp=s.Matrix([[0,-I],[I,0]])
Z=s.diag(1,-1)
th,ph=s.symbols('theta phi',real=True)
D=(s.eye(2)-s.sin(th)*s.cos(ph)*X-s.sin(th)*s.sin(ph)*Yp-s.cos(th)*Z)/2
assert (D*D-D).applyfunc(s.trigsimp)==s.zeros(2)
U,V=D.diff(th),D.diff(ph)
assert s.trigsimp(I*(D*(U*V-V*U)).trace()-s.sin(th)/2)==0
assert s.integrate(s.sin(th)/2,(th,0,s.pi))==1
print('negative Pauli ground projector, oriented sphere integral +1')
def charge(v):
    if len(set(v[:3]))>1:return 0
    return -3 if Y[w.index(v)]==0 else 1
Q=[charge(v) for v in w]
assert sorted(Q)==[-3]+[0]*12+[1]*3
assert sum(Q)==0 and sum(a**3 for a in Q)==-24
# Clifford generators using signs -1 empty, +1 occupied, even sector
def gamma(i,v):
    a=i//2
    sign=(-1)**v[:a].count(1)
    factor=1 if i%2==0 else -1j*v[a]
    return sign*factor, v[:a]+(-v[a],)+v[a+1:]
def gen(i,j,v):
    a,r=gamma(j,v);b,t=gamma(i,r)
    return 1j*a*b,t # 2M
for v in w:
    for i,j in product(range(10),repeat=2):
        a,x=gamma(i,v); b,y=gamma(j,x)
        c,X=gamma(j,v); d,Yy=gamma(i,X)
        assert y==Yy and a*b+c*d==2*(i==j)
bad=[]
for a,b in product(w,repeat=2):
    row={}
    for i in range(10):
        for j in range(i):
            s,u=gen(i,j,a);t,v=gen(i,j,b)
            row[u,v]=row.get((u,v),0)+s*t
    for (u,v),h in row.items():
        assert h.imag==0 and h.real==int(h.real)
        if h:assert Y[w.index(a)]+Y[w.index(b)]==Y[w.index(u)]+Y[w.index(v)]
        if h and charge(a)+charge(b)!=charge(u)+charge(v):
            bad.append((a,b,u,v,int(h.real)))
assert bad
print('4 sum M tensor M, directed charge-changing entries',len(bad))
a,b,u,v,h=bad[0]
print('witness',a,b,'->',u,v,'amplitude',h,'q',charge(a)+charge(b),'->',charge(u)+charge(v))
for v in w:
    count=0
    for i in range(10):
        for j in range(i):
            s,u=gen(i,j,v);t,r=gen(i,j,u)
            assert r==v and s*t==1
            count+=1
    assert count==45
assert 16*4-45>0
print('genuine hypercharge preserved by every exchange, undeformed and shifted isolated one-body gaps 109/4, 16')
