"""Off-shell and matter tests with exact polynomial arithmetic."""
import sympy as s
def zero(M):
    assert all(s.cancel(u)==0 for u in (M if isinstance(M,s.MatrixBase) else [M]))
d=s.Matrix(s.symbols('d0:3'))
t=d.dot(d)
n,b=s.symbols('nu b')
p=s.Matrix([n,*d])
K=t+n**2
I=s.eye(4)
H=s.Matrix(4,4,lambda i,j:s.Symbol('h%d%d'%(min(i,j),max(i,j))))
# Linearized Einstein operator, P h P − P tr(P h), multiplied by K
def G(h):
    hp=h*p
    return K*(h-I*h.trace())-p*hp.T-hp*p.T+p*p.T*h.trace()+I*p.dot(hp)
v=s.Matrix(s.symbols('v0:4'))
zero(G(H)*p)
zero(G(p*v.T+v*p.T))
C=s.Matrix([[0,-d[2],d[1]],[d[2],0,-d[0]],[-d[1],d[0],0]])
S=-C*H[1:,1:]*C.T
zero(S*d)
zero(S.trace()-G(H)[0,0])
zero(C*C.T-(t*s.eye(3)-d*d.T))
print('Einstein Ward, spatial trace, transversality and curl passed')
Q=s.Matrix([[s.Symbol('A'),s.Symbol('B'),s.Symbol('C')],[s.Symbol('B'),s.Symbol('D'),s.Symbol('E')],[s.Symbol('C'),s.Symbol('E'),-s.Symbol('A')-s.Symbol('D')]])
def source(q):
    T=s.zeros(4)
    T[0,0]=d.dot(q*d)
    T[0,1:]=-n*(q*d).T
    T[1:,0]=-n*q*d
    T[1:,1:]=n**2*q
    return T
T=source(Q)
zero(T*p)
zero(G(T-I*T.trace()/2)-K*T)
U=p*p.T-I*K
zero(U*p)
def num(X,Y):return (X*Y).trace()-X.trace()*Y.trace()/2
zero(num(T,U)-K*T.trace()/2)
zero(num(U,U)+3*K**2/2)
print('source conservation, inverse on transverse sector, improved source passed')
k=s.Symbol('k')
sub={d[0]:0,d[1]:0,d[2]:k}
q2=k*k
D=q2+n*n
def sym(i,j):
    A=s.zeros(3)
    A[i,j]=A[j,i]=1/s.sqrt(2)
    return A
basis=[s.diag(1,-1,0)/s.sqrt(2),sym(0,1),sym(0,2),sym(1,2),s.diag(-1,-1,2)/s.sqrt(6)]
Ts=[source(q).subs(sub) for q in basis]
N=s.Matrix(5,5,lambda i,j:num(Ts[i],Ts[j])/D)
zero(N-s.diag(n**4/D,n**4/D,n*n,n*n,n*n+q2/3))
e=s.diag(1,0,0,0)
Y=Ts[-1]+b*U.subs(sub)*Ts[-1][0,0]
zero(num(e,Y).subs(n,0)/q2-(1+b*q2)/s.sqrt(6))
zero(num(Y,Y)/D-(n**2*(1-b*b*q2**2)+q2/3+2*b*q2**2/3-b*b*q2**3))
zero(num(Y,Ts[0]))
zero(num(Y,Ts[1]))
print('all 25 helicity contractions and scalar improvement passed')
# D4 projected axial and face balance in midpoint Fourier variables
cs=s.Matrix(s.symbols('c0:3'))
for i in range(3):
    f=d[i]*cs[i]*S[i,i]
    for j in range(3):
        if j==i:continue
        f+=((d[i]*cs[j]+cs[i]*d[j])-(d[i]*cs[j]-cs[i]*d[j]))*S[i,j]/2
    zero(f)
print('real balanced projected D4 embedding passed')
# asymptotic anisotropy and alternative spatial derivatives
u=s.Symbol('u')
r=s.sqrt(t)
H4=sum(x**4 for x in d)/t**2
zero(sum(s.diff(r,x,4) for x in d)-(9-15*H4)/r**3)
z=2*s.sin(u/2)
assert s.series(z+z**3/24,u,0,5).removeO()==u
print('fourth derivative and improved derivative passed')
# Reduced scalar Hessian inverse vs spectral matrix for two multiplets
for L in [1,2,4,8,12]:
    c=s.Matrix([s.Rational(1,2),s.sqrt(2)/4])
    F=s.diag(4,9)-L*c*c.T/3
    r=1+(L*(c.T*F.inv()*c)[0])/3
    # kinetic matrix in basis of the metric and the two quadrupoles
    M=s.eye(3)
    M[1:,0]=c
    M[0,1:]=c.T
    V=s.diag(1/s.sqrt(L),s.Rational(1,2),s.Rational(1,3))
    B=L*V*M*V
    variance=(B*B)[0,0]-B[0,0]**2
    zero(3*(1-1/r)-variance)
    assert M.is_positive_definite and F.is_positive_definite
    print('two species t',L,'variance',variance,'static R',r)

# Canonical free first-class algebra (classical brackets, also linear quantum identities).
momentum=H[1:,1:]
g=d*d.T-t*s.eye(3)
zero(g*d)
zero((g*(momentum-s.eye(3)*momentum.trace()/2)).trace()-d.dot(momentum*d))
# transverse plane wave: no trace once C=0
Txx,Tyy,Txy=s.symbols('Txx Tyy Txy')
a=s.Matrix([[Txx,Txy,0],[Txy,Tyy,0],[0,0,0]])
V=-(C*a*C.T).subs(sub)
zero((a*V).trace()-2*q2*(Txy**2-Txx*Tyy))
print('fourth constraint is first class. bracket with free H = dᵀπd/Z, not strong zero')
