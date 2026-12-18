"""Exact pair algebra, complement, Sturm roots and conservative finite-g certificate."""
from quartet import Q, gamma, C, ix, J, inv, wedge, np, combinations
from fractions import Fraction as F
from math import comb,isqrt
from decimal import Decimal,getcontext
getcontext().prec=36
def dec(v):return Decimal(v.numerator)/Decimal(v.denominator)
pairs=[(1<<i)|(1<<j) for i,j in combinations(range(32),2)]
def pair(A):
    return np.array([A[i,j] for i,j in combinations(range(32),2)])
# Matrices with the phases i on odd generators stripped.
M=[np.kron((C@A)[ix],J) for A in gamma]
B=np.array([pair(m) for m in M])
assert np.array_equal(B@B.T,16*np.eye(10,dtype=int))
V=sum(((-1)**j)*np.outer(B[j],B[j]) for j in range(10))
for j in range(10):
    assert np.array_equal(M[j]@M[j].T,np.eye(32,dtype=int))
    for k in range(10):
        for l in range(10):
            # [[P_j,P_k^*],P_l^*] before normalization. Real stripped signs
            U=M[k]@M[j].T
            D=-U@M[l]-M[l]@U.T
            W=-2*(int(j==k)*M[l]+int(j==l)*M[k]-(-1)**(j+k)*int(k==l)*M[j])
            assert np.array_equal(D,W)
# Pair-density matrix of normalized q, numerator over 480.
R=np.array([[inv(a,b)*Q.get(a|b,0) for a in pairs] for b in pairs])
R=R.T@R
# Spin triplet projection = (I+flip spin)/2 in the antisymmetric pair basis.
T=np.eye(496,dtype=int)
for l,(i,j) in enumerate(combinations(range(32),2)):
    a=(i//2)*2+j%2
    b=(j//2)*2+i%2
    T[pairs.index((1<<a)|(1<<b)),l]+=1 if a<b else -1
assert np.array_equal(T@T,2*T) and T.trace()==720
assert not np.any(T@B.T)
assert np.array_equal(R,9*(B.T@B)+2*T)
assert np.max(np.sum(abs(R),axis=0))==144
print('1000 triple brackets; pair density eigenvalues and multiplicities: 0 (126), 1/120 (360), 3/10 (10)')
def c(k):return F(k*(13-k),4)
def ladder(k):return c(k)*(10*(1-F(k-1,4))+c(k-1))/30
def diag(r,R):return -760+64*r+F(r*r,4)-F(9*comb(r,2),2)-12*R
d=[];e=[]
for k in range(9):
    r=4*k
    D=diag(r,F(3,10)*c(k)+F(3*r*(r-2),8*120))
    d.append(D)
    e.append(144*ladder(k))
    print('k, diagonal, previous edge squared',k,D,e[-1])
assert d==d[::-1] and e[1:]==e[:0:-1] and all(b>0 for b in e[1:])
def bound(r):
    if r<0 or r>28:return F(0)
    return sum(1-F(j,8)+F(3*comb(j,2),10) for j in range(min(r,28-r),-1,-4))
def upper(x):
    return F(isqrt((10**12*x.numerator)//x.denominator)+1,10**6)
low=[]
for r in range(1,17):
    rbound=min(F(3*comb(r,2),10),F(3*r,2)+F(comb(r,2),120))
    val=diag(r,rbound)-12*(upper(bound(r))+upper(bound(r-4)))
    low.append(val)
    assert val>-708
print('block lower bounds r=1..16',*(float(x) for x in low))
def count(x,diagonal):
    a,b=F(0),F(1)
    n=0
    for j,D in enumerate(diagonal):
        a,b=b,(D-x)*b-e[j]*a
        assert b
        n+=a*b<0
    return n
def cut(j,diagonal):
    a,b=F(-1024),F(1024)
    for _ in range(150):
        mid=(a+b)/2
        # Avoid trailing zero minors of the rival.
        if mid==0:mid=F(1,3)
        if count(mid,diagonal)<=j:a=mid
        else:b=mid
    return a,b
for tag,z in [('full',d),('quartet_only',[F(0)]*9)]:
    a,b=cut(0,z);c0,d0=cut(1,z)
    print(tag,'ground, second, gap',dec(a),dec(c0),dec(c0-b))
    assert c0>b and max(b-a,d0-c0)<F(1,10**36)
    if tag=='full':
        assert d0< -760 and c0-b>F(1,10**8)
        # The charged minimum is between the complement bound and the r=1 trial.
        print('charged gap bounds',dec(min(low)-b),dec(diag(1,0)-a))
        # Cauchy bound from the graph Riccati expansion: Catalan overestimate.
        # radius 1/256, low graph H norm <=1/4 there.
        g=10**12
        error=F(256**6,4*g*g)/(1-F(256,g))
        assert 2*error<c0-b
        print('g/t, bound on error per scaled eigenvalue',g,dec(error))
