"""Independent exact projected two-loop Yukawa check. Artificial algebra inputs only."""
from sympy import Matrix as M, I, zeros as zero, diag, eye, sqrt, simplify
from itertools import product

def check(Y1,Y2):
    # Basis L^0, L^-, N^c, E^c. Bidoublet columns rewritten as two
    # Y=+1/2 doublets. N^c couples to h1,h2. E^c to h1*,h2*, reversed.
    # Align the triplet flavor matrix with axis 3.
    f=diag(0,0,1)
    a=zero(12)
    a[6:9,6:9]=f   # real neutral external Yukawa times sqrt(2)
    k=eye(12)[:,6:8]
    mats=[]
    for Y,Z in ((Y1,Y2),(Y2,Y1)):
        for i in (0,1):
            for p in (1,I):
                u=zero(12)
                u[3*i:3*i+3,6:9]=(-1)**i*p*Y
                u[3*(1-i):3*(1-i)+3,9:12]=p.conjugate()*Z
                mats.append((u+u.T)/sqrt(2))
    for w in (M([[1,0],[0,0]]),M([[0,1],[1,0]])/sqrt(2),M([[0,0],[0,1]])):
        for p in (1,I):
            u=zero(12)
            for i,j in product(range(2),repeat=2):
                u[6+3*i:9+3*i,6+3*j:9+3*j]=w[i,j]*f
            mats.append(p*u/sqrt(2))

    def proj(y):
        return k.T*y*k
    Z=zero(2)
    Z12=zero(12)
    yy=sum((b.H*b for b in mats),Z12)
    assert proj(yy.T*a+a*yy)==Z
    assert all(proj(b*a.H*b)==Z for b in mats)
    # No possible external quartic lambda_abcd creates an extra rank here.
    assert all(k.T*b*c.H*d*k==Z for b,c,d in product(mats,repeat=3))
    assert all(proj(b*(yy*a.H+a.H*yy.T)*b)==Z for b in mats)
    crossed=zero(2)
    reverse=zero(2)
    for b,c in product(mats,repeat=2):
        W=2*k.T*c*b.H*a
        crossed+=W*c.H*b*k
        reverse+=W*b.H*c*k
    expected=sum((4*(b.H*c).T*f*(c.H*b) for b,c in product([Y1,Y2],repeat=2)),zero(3))[:2,:2]
    assert simplify(crossed-expected)==Z and simplify(reverse)==Z
    assert simplify(crossed-crossed.T)==Z
    print('projected beta * (16 pi^2)^2',simplify(crossed),'rank',crossed.rank())
    return crossed.rank()

A=M([[1,I,0],[1,2,1],[I,3,2]])
B=M([[0,I,2],[I,1,I],[2,3,1]])
assert check(diag(1,2,3),zero(3))==0
assert check(A,zero(3))==1
assert check(A,B)==2
print('all artificial witnesses agree')
