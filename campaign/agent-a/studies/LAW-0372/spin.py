"""Four-dimensional residues of one logarithmic pole. No symbolic or numerical packages."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod

I = [[int(i == j) for j in range(4)] for i in range(4)]
T = [[(1 if i < 2 else -1)*I[i][j] for j in range(4)] for i in range(4)]
X = [[0,0,0,1],[0,0,1,0],[0,-1,0,0],[-1,0,0,0]]
Z = [[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0]]

def mat(t,x,z,m):
    return [[t*T[i][j] - x*X[i][j] - z*Z[i][j] + m*I[i][j]
             for j in range(4)] for i in range(4)]

def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

for i,A in enumerate((T,X,Z)):
    assert mul(A,A)==mat(0,0,0,1 if i==0 else -1)
    for B in (T,X,Z)[:i]:
        assert mul(A,B)==[[-x for x in row] for row in mul(B,A)]

def fermion(e,m,p,t,z,x,full):
    # loop l=(t,x,0,z), k=P-l. Spin trace with twice the vertex.
    U=mat(e,0,p,m)
    V=mat(e-t,-x,p-z,m)
    W=mat(2*(2*e-t),0,0,-2*m)
    if full:
        W=mat(3*(2*e-t),-x,2*p-z,-4*m)
    trace=mul(mul(U,W),mul(V,W))
    return F(sum(trace[i][i] for i in range(4)),8)

def photon(e,m,p,t,z,x,pol):
    k=[-x,0,p-z]
    v=e*(e-t)+p*k[-1]
    J=[2*(v*(i==pol)-p*k[pol]*(i==2)) for i in range(3)]
    J0=-2*e*k[pol]
    assert J0*(e-t)+sum(j*q for j,q in zip(J,k))==0
    return sum(j*j for j in J)-J0**2

# Coefficients of the cubic Lagrange basis on {0,1,2,3}.
nodes=range(4)
def basis(i):
    a=[F(1)]
    for j in nodes:
        if i==j:
            continue
        b=[F(0)]*(len(a)+1)
        for k,x in enumerate(a):
            b[k]-=j*x/(i-j)
            b[k+1]+=x/(i-j)
        a=b
    return a
L=[basis(i) for i in nodes]

def avg(t,z,x):
    # x stands for transverse radius, not a single Cartesian component.
    if t%2 or z%2 or x%2:
        return F(0)
    return F((-1)**((z+x)//2)*prod(range(1,t,2))*prod(range(1,z,2))
             *prod(range(2,x+1,2)),prod(range(4,4+t+z+x,2)))

def ultraviolet(e,m,p,fun,which):
    assert e**2==p**2+m**2
    grid=list(product(nodes,repeat=3))
    y={i:fun(e,m,p,*i,which) for i in grid}
    total=0
    for a,b,c in grid:
        coeff=sum(L[t][a]*L[z][b]*L[x][c]*y[t,z,x] for t,z,x in grid)
        if not coeff:
            continue
        r=a+b+c
        assert r<=3 and c%2==0
        total+=coeff*sum(comb(r,h)*(2*e)**h*(-2*p)**(r-h)*avg(a+h,b+r-h,c)
                         for h in range(r+1))
    return total

print("E m P full reduced target")
for e,m,p in [(1,0,1),(1,1,0),(5,3,4),(5,4,3),(13,5,12),(4,0,4)]:
    a,b=[ultraviolet(e,m,p,fermion,s) for s in [True,False]]
    expected=F(17,3)*e**4-F(13,2)*e*e*m*m+F(31,12)*m**4
    print(e,m,p,a,b,expected)
    assert a==b==expected
print("E transverse_x transverse_y target")
for e in [1,2,7]:
    a,b=[ultraviolet(e,0,e,photon,s) for s in [0,1]]
    expected=F(16,3)*e**4
    print(e,a,b,expected)
    assert a==b==expected
print("unit-energy massless UV residue difference",F(17,3)-F(16,3))
