"""Interval determinants from exact rational minimal polynomials. No numerical eigensolver."""
from flint import acb,acb_mat,arb,arb_mat,ctx,fmpq_mat,fmpq as Q
from itertools import product
ctx.prec=320
pairs=[('025413','134052'),('410352','315024'),('50476213','46072513'),('56104732','52607413')]
def rank_kernel(p,mu):
    n=len(p)
    D=fmpq_mat(n,n)
    for i in range(n):
        D[i,i]=1
        for j in range(i):
            if p[j]<p[i]:
                k=sum(p[j]<p[h]<p[i] for h in range(j+1,i))
                D[i,j]=-Q(1-2*k+k*(k-1)//2,2**(1+k))/(Q(1,2)+mu)
    G=D.inv()
    assert G.det()==1
    return G

def modulus(K):
    A=-K*K
    n=A.nrows()
    m=A.minpoly()
    assert m.gcd(m.derivative()).degree()==0
    roots=[]
    for z,v in m.complex_roots():
        assert v==1 and z.imag.contains(0)
        if z.real.contains(0):
            assert m[0]==0
            roots.append(arb(0))
        else:
            assert z.real>0
            roots.append(z.real)
    assert len(roots)==m.degree()
    assert all(not x.overlaps(y) for j,x in enumerate(roots) for y in roots[:j])
    I=arb_mat(n,n)
    for i in range(n):I[i,i]=1
    B=arb_mat(n,n)
    P=arb_mat(n,n)
    support=arb_mat(n,n)
    sqrtB=arb_mat(n,n)
    pinv=arb_mat(n,n)
    A0=arb_mat(A)
    for i,x in enumerate(roots):
        E=I
        for j,y in enumerate(roots):
            if i!=j:
                E=E*(A0-I*y)/(x-y)
        P=P+E
        if x>0:
            B=B+E*x.sqrt()
            support=support+E
            sqrtB=sqrtB+E*(x.sqrt()/2).sqrt()
            pinv=pinv+E/x.sqrt()
    assert (P-I).contains(arb_mat(n,n))
    assert (B*B-A0).contains(arb_mat(n,n))
    assert (B-B.transpose()).contains(arb_mat(n,n))
    # Exploratory check of the compression identity, after matched scores.
    J=acb(0,1)
    L=(acb_mat(support)+acb_mat(arb_mat(K)*pinv)*J)/2
    return B,len(roots),L,acb_mat(sqrtB)

def tight(x):
    assert x.is_finite() and x.rad()<arb('1e-15')
    return x.str(20)
def score(name,z):
    assert abs(z)>0
    print(name,'real',tight(z.real),'imag',tight(z.imag),'abs',tight(abs(z)),'arg',tight(z.arg()))
def det(p,mu,label):
    G=rank_kernel(p,mu);K=G-G.transpose()
    B,r,P,H0=modulus(K)
    H=arb_mat(G+G.transpose())
    n=len(p)
    F=acb_mat(n,n,[acb(H[i,j],B[i,j])/2 for i in range(n) for j in range(n)])
    z=F.det()
    # Dilation identities. Use exact spectral support, avoiding inverse at zero.
    I=acb_mat(n,n)
    for j in range(n):I[j,j]=1
    Z=acb_mat(n,n)
    J=acb(0,1)
    U=I-(H0*F.inv()*H0)*(2*J)
    assert (P*P-P).contains(Z)
    assert (P-P.conjugate().transpose()).contains(Z)
    assert (F-H0*H0*P*(2*J)-acb_mat(G)).contains(Z)
    assert (U.conjugate().transpose()*U-I).contains(Z)
    c=(I+(U-I)*P).det()
    leak=(I-P)*U*P
    prob=(I-leak.conjugate().transpose()*leak).det()
    assert (c*z).contains(1) and c.rad()<arb('1e-15')
    assert (prob*abs(z)**2).contains(1) and prob.rad()<arb('1e-15')
    print('compression probability',tight(prob.real))
    print('kernel',n-K.rank(),'distinct roots',r,end=' ')
    score(label,z)
    return z
def junction(bits):
    arms=[[1+2*i,2+2*i] for i in range(3)]
    ranks=[0]
    for arm,b in reversed(list(zip(arms,bits))):
        ranks.extend(arm[::-1] if b else arm)
    ranks+=[7]
    return [ranks.index(i) for i in range(8)]
def layers(sizes):
    p=[]
    for k in sizes:
        n=len(p)
        p+=list(reversed(range(n,n+k)))
    return p
for mu in (Q(1,16),Q(0),Q(1,4),Q(1,15)):
    print('mu',mu)
    for x,y in pairs:
        a=det(list(map(int,x)),mu,x)
        b=det(list(map(int,y)),mu,y)
        score('pair '+x+'/'+y,a/b)
    if mu==Q(1,16):
        assert abs(a/b)>1 and abs(a/b)>arb('0.925775')
        assert abs((a/b).arg())<arb.pi()-arb('1e-6')
    R=acb(1)
    for bits in product((0,1),repeat=3):
        z=det(junction(bits),mu,'junction '+''.join(map(str,bits)))
        R=R*z if sum(bits)%2 else R/z
    score('junction ratio',R)
    det(layers((9,3,9)),mu,'layers939')
