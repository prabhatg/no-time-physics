import sympy as S
from sympy import Matrix, diag, eye, I
a,b,d,g,r,h,z,k,y = S.symbols('a b d g r h z k y')
def system(g,r,h,b):
    A=[]
    for j in (1,4,7):
        T=S.zeros(10)
        for i,l,c in [(0,j,g),(0,j+1,r),(j,j+2,h)]:
            T[i,l]=c
        A.append((T-T.T)/2)
    M=diag(4,*([6,4-b,7]*3))
    U=M-sum((T.T*T for T in A),S.zeros(10))
    return A,M,U
for case in ((1,1,1,2),(1,1/S.sqrt(2),1,1),(S.Rational(11,10),1,1,2)):
    A,M,U=system(*case)
    rows=[S.simplify(2*U[i,i]-sum(map(abs,U.row(i)))) for i in range(10)]
    assert min(rows)>0
    print('benchmark',case,'bare row bounds',rows[:4])
    print('slope',1+case[1]**2/S.Integer(case[3])-case[0]**2/S.Integer(2))
A,M,U=system(1,1,1,2)
assert A[0]*A[1]!=A[1]*A[0]
assert all((T.T*R+R.T*T)[i,0]==0 for T in A for R in A for i in [2,5,8])
for T in A:
    assert S.kronecker_product(eye(2),T)*S.kronecker_product(Matrix([[0,1],[-1,0]]),eye(10))==S.kronecker_product(Matrix([[0,1],[-1,0]]),T)
# Characteristic determinant and formal central root for arbitrary direction.
u,v,w=S.symbols('u v w')
s=u+v+w
p=u*u+v*v+w*w
q=u**3+v**3+w**3
c4=-p/12
c6=s*p/24-q/72
Y=z*z*c4+z**3*c6
res=Y
for t in [u,v,w]:
    # after exact cancellation the numerator already begins at z²
    N=z*t*(2*Y*(Y-3)-z*t)
    res-=N*(1+z*t/6)/12
assert all(S.expand(res).coeff(z,i)==0 for i in range(4))
for vec in ((1,0,0),(1,1,0),(1,1,1),(2,1,0),(1,2,3)):
    H=M-4*eye(10)-2*I*k*sum((x*T for x,T in zip(vec,A)),S.zeros(10))
    den=(y*eye(9)-H[1:,1:]).det(method='domain-ge')
    ts=[x*x*k*k for x in vec]
    fn=y-sum(t/(y+2)+t*(y-3)/((y-2)*(y-3)-t) for t in ts)
    assert S.cancel((y*eye(10)-H).det(method='domain-ge')-den*fn)==0
    sub=dict(zip([u,v,w],[x*x for x in vec]))
    print(vec,'fourth sixth lattice-sixth',*[e.subs(sub) for e in (c4,c6,q/360)])
_,_,U=system(g,g,1/g,2)
print('det 0D',S.factor(U.extract([0,3,6,9],[0,3,6,9]).det()))
print('det BC',S.factor(U.extract([1,2],[1,2]).det()))
# General elimination to t^2 on an axis with cancellation y=O(t^2)
R=z*r**2/(y+b)+z*g**2*(y-d)/((y-a)*(y-d)-z*h**2)
print('slope change',S.diff(R,z).subs({y:0,z:0}),'quartic at unit slope',S.simplify(S.diff(R,z,2).subs({y:0,z:0})/2))
# Stable continuum label minima
t=S.Symbol('t')
E=(k-t+S.sin(t))**2+(1-S.cos(t))**2
assert S.trigsimp(S.diff(E,t)-2*(1-S.cos(t))*(t-k))==0
print('rest label gap',S.series(E.subs(k,0),t,0,7))
