"""First-order physical tensor norm. All six flavors included."""
from geometry import *
def gram(X):
    N=volume(X); K=matrix(X); P=K*X/2
    return P*P.T/N**2-K/N
def derivative(X,v):
    N=volume(X); K=matrix(X); P=K*X/2; n=P.dot(v); d=K*v
    return (d*P.T+P*d.T)/N**2-2*n*P*P.T/N**3-matrix(v)/N+K*n/N**2
def norm(U,V,W):
    return sum(U[i,j]*s.trace(mats[i]*V*mats[j]*W) for i in range(6) for j in range(6))
def ample(X):
    for j in [0,3]:
        t,e,f=X[j:j+3,0]
        m=[-e]*3+[-f]*3
        assert min(m)>0 and min(t-i-k for i,k in it.combinations(m,2))>0
        assert min(2*t-sum(m)+i for i in m)>0
def check(X):
    ample(X)
    G=gram(X);U=G.inv();N=volume(X)
    assert G.is_positive_definite and X.dot(G*X)==3
    u=c/c.dot(X);v=U*u
    assert (G*X).dot(v)==1
    # Direct published connection contraction, hatted Z omits common N^(1/3)
    gradients=[derivative(X,I[:,i]) for i in range(6)]
    Z1=s.Matrix(6,6,lambda i,j: -sum(v[k]*gradients[i][j,k] for k in range(6))-G[i,j]/3)
    assert Z1==Z1.T and Z1==-derivative(X,v)-G/3
    W=-U*Z1*U
    Y0=norm(U,U,U)/N**2
    slope=Y0+3*norm(W,U,U)/N**2
    # Independent dual-number substitution into tree metric using its rational expression.
    eps=s.Symbol('eps')
    Xd=X-eps*v
    Gd=gram(Xd)
    dG=Gd.diff(eps).subs(eps,0)
    direct=3*norm(-U*dG*U,U,U)/N**2-2*Y0*volume(Xd).diff(eps).subs(eps,0)/N
    assert direct==slope
    R=B.dot(G*B)/A.dot(G*A)
    frac=B.dot(Z1*B)/B.dot(G*B)-A.dot(Z1*A)/A.dot(G*A)
    print('X',list(X),'norm',Y0,'slope',slope,'ratio',R,'fractional slope',frac)
    return Y0,slope,R,frac
r=s.Symbol('r',positive=True)
X=r*A+B
# closed 6-flavor norm with 3 inverse contractions on every ordered index
U=gram(X).applyfunc(s.factor).inv().applyfunc(s.factor)
N=volume(X)
Y=s.factor(norm(U,U,U)/N**2)
v=(U*c/c.dot(X)).applyfunc(s.factor)
dr=s.factor((-v[0]+r*v[3])/3)
assert (v-v[0]*A/3-v[3]*B/3).applyfunc(s.cancel)==s.zeros(6,1)
assert s.cancel(dr+r*(r**2-1)/(2*(r*r+r+1)))==0
slope=s.factor(dr*Y.diff(r))
R=s.factor(B.dot(gram(X)*B)/A.dot(gram(X)*A))
frac=s.factor(dr*R.diff(r)/R)
print('r,1 norm',Y,'slope',slope,'ratio',R,'fractional slope',frac)
for val in [1,2,s.Rational(1,2),3]:
    observed=check(val*A+B)
    assert all(s.cancel(f.subs(r,val)-g)==0 for f,g in zip([Y,slope,R,frac],observed))
    if val==1:assert observed[1]==observed[3]==0
    if val==2:assert observed[2:]==(s.Rational(40,13),-s.Rational(162,455))
check(2*A+B+s.Matrix([-2,2,0,0,0,0])/20)
