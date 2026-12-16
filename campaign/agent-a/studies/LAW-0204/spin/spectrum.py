"""Corner spectrum of a full mirror momentum cell. Integer certificates."""
from math import isqrt
from math import comb

def radial(n,d,k): # k=n central, otherwise 1..n-1
    def chain(u,b):
        return ([d*(2-(j+b)%2) for j in range(u,-1,-1)],
                [4*(u-j+1)*j for j in range(u,0,-1)])
    if k==n:
        a,b=chain(n,0);a[0]=a[-1]=d
        return [d]+a+[d],[d*d]+b+[d*d]
    a,b=chain(k,0)
    c,e=chain(n-k,k);a[-1]=c[0]=d
    return a+c,b+[d*d]+e
def sturm(pair,q,L):
    # sign changes in leading minors of L*H-q
    a,b=pair
    assert len(a)==len(b)+1
    if 0 in b:
        j=b.index(0)
        return sturm((a[:j+1],b[:j]),q,L)+sturm((a[j+1:],b[j+1:]),q,L)
    t=1
    v=L*a[0]-q
    s=1
    c=0
    for j in range(len(a)):
        if v!=0:
            if v*s<0: c+=1
            s=1 if v>0 else -1
        if j<len(b):
            t,v=v,(L*a[j+1]-q)*v-L*L*b[j]*t
    return c
def isolate(pair,d,n,L,j=0):
    lo,hi=-(2*n+1)*L,(2*n+2*d+1)*L
    while lo+1<hi:
        x=(lo+hi)//2
        if sturm(pair,x,L)>j: hi=x
        else: lo=x
    assert sturm(pair,lo,L)<=j<sturm(pair,hi,L)
    return lo
def dim(n):
    by_link=2**n+2+sum(comb(n,k)*(2**k+2**(n-k)) for k in range(1,n))
    other=sum(comb(n,k)*2**k*(2**(n-k)-2) for k in range(n))
    assert by_link+other==4**n
    return by_link,other
def independent(n,d):
    # Jordan-Wigner signs of all modes c0..cn-1,d0..dn-1
    from sympy import zeros
    H=zeros(4**n)
    for i in range(4**n):
        w=i>>n
        H[i,i]=d*(2-w.bit_count()%2)
        if w in [0,2**n-1]:
            H[i,i]=d
            H[i,i^((2**n-1)<<n)]=-d
        for j in range(n):
            if (i>>j ^ i>>(n+j))&1:
                z=(i>>(j+1))&((1<<(n-1))-1)
                H[i,i^(1<<j)^(1<<(n+j))]=2*(-1)**z.bit_count()
    assert H.H==H
    # Check radial ground plus gap counts by exact inertia of full H
    from sympy import Rational
    C=H.charpoly().as_poly().to_field()
    for q in [-9,-7,-5,-3,-1,1,3,5,7,9]:
        # n=2 has no nonradial sector except the central singlet,
        # and two inert n_i=(2,0),(0,2) states.
        count=sum(comb(n,k)*sturm(radial(n,d,k),q,2) for k in range(1,n+1))
        count+=3*int(2*d<q)
        assert C.eval(Rational(q,2))!=0
        # Descending coefficients of p(x0-x). Real-rooted, so Descartes exact.
        coeff=C.shift(Rational(q,2)).all_coeffs()
        signs=[1 if z*(-1)**i>0 else -1 for i,z in enumerate(coeff) if z]
        assert sum(a!=b for a,b in zip(signs,signs[1:]))==count
for d in [0,1,4,16]: independent(2,d)
n=32
print('linked and unlinked dimensions',*dim(n))
L=10**30
print('d E0_floor gap_lower gap_upper branch k=1_gap_lower nonradial_lower_relative denominator',L)
for d in [0,1,4,16,64,256,1024,4096,2**26]:
    rows=[isolate(radial(n,d,k),d,n,L) for k in range(1,n+1)]
    a=rows[-1]
    b=isolate(radial(n,d,n),d,n,L,j=1)
    assert rows[:-1]==rows[-2::-1]
    non=(3*d*L-isqrt((d*d+16*(n-2)**2)*L*L)-1)//2
    y=min(rows[:-1]+[b])
    assert y+1<non
    assert min(rows[:-1])>a+1 and y>=a
    print(d,a,max(0,y-a-1),y-a+1,1+(rows[:-1]+[b]).index(y),rows[0]-a-1,non-a-1)
