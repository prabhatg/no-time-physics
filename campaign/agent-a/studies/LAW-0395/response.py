"""Schmidt, spectral and local readings, without assigning area dynamics."""
from itertools import product
from math import log,pi,sqrt
import numpy as np
from flint import arb as A,ctx
import z3 as z
p=np.array([3.,2.,1.])/6
flat=np.ones(3)/3
def V(s,r):return r,(r+s)%3,(r-s)%3
def state(p):
    psi=np.zeros((3,)*6)
    for s,r,u in product(range(3),repeat=3):
        psi[V(s,r)+V(s,u)]=np.sqrt(p[s])/3
    return psi
def filterpair(psi,p,v,t):
    r,s=np.indices((3,3))
    f=np.sqrt(.9*(1+t*v/p))
    assert max(f)<=1
    out=psi*f[(s-r)%3][:,:,None,None,None,None]
    assert abs(np.linalg.norm(out)**2-.9)<1e-14
    return out/sqrt(.9)
def split(psi,bits):
    m=sum(bits)
    return psi.transpose(sorted(range(6),key=lambda k:-bits[k])).reshape(3**m,-1)
def S(M):
    w=np.linalg.svd(M,compute_uv=False)**2
    w=w[w>1.e-13]
    return -w@np.log(w)
def spectral(psi,M,dx):
    ref=split(psi,M)
    U,d,_=np.linalg.svd(ref,full_matrices=False)
    U=U[:,d>1e-10];K=-2*np.log(d[d>1.e-10])
    def summary(t):
        F=split(dx(t),M)
        proj=U.T@F
        return np.array([S(F),K@np.sum(proj**2,axis=1),np.linalg.norm(F-U@proj)**2])
    return summary
for name,q in [('tilt',p),('flat',flat)]:
    psi=state(q)
    for j in [1,2]:
        v=np.eye(3)[j]-np.eye(3)[0];slope=log(q[0]/q[j])
        dx=lambda t:filterpair(psi,q,v,t)
        assert np.linalg.norm(dx(.01)-state(q+.01*v))<1e-14
        counts=[0]*3
        for bits in product(range(2),repeat=6):
            i,k=sum(bits[:3]),sum(bits[3:])
            category=(i>=2)+(k>=2)
            counts[category]+=1
            read=spectral(psi,bits,dx)
            h=1e-5
            deriv=(read(h)-read(-h))/(2*h)
            if category==2:
                assert read(.01)[2]>1e-6
                assert abs(deriv[0])<1e-8
            else:
                assert read(.01)[2]<1e-22
                assert np.max(np.abs(deriv[:2]-category*slope))<1e-8
        a=spectral(psi,(1,1,0,0,0,0),dx)
        b=spectral(psi,(1,0,1,0,0,0),dx)
        # Infer the parameter from the 12 marginal alone.
        m=split(dx(.01),(1,1,0,0,0,0))
        n=np.sum(m*m,axis=1).reshape(3,3)
        u=sum(n[r,(r+j)%3] for r in range(3))-q[j]
        prediction=-(q+u*v)@np.log(q+u*v)+q@np.log(q)
        assert abs(prediction-(b(.01)-b(0))[0])<1e-12
        dS,dK,_=a(.01)-a(0)
        print(name,j,'inactive active rotating',*counts,'slope %.8f t .01 dS dK gap %.9f %.9f %.9f'%(slope,dS,dK,dK-dS))
        assert dK-dS>0
ctx.prec=110
e=(A(3)/2).log();g=A(3).log()
out=lambda *xs:print(*(x.str(11,radius=False) for x in xs))
print('K01 K02 ratio equal-energy excess clock periods')
out(e,g,g/e,g-2*e,2*A.pi()/e,2*A.pi()/g)
print('H capacity fraction inverse calibrations per e-unit at gaps 1,2')
H=A(2).log()+(2*e+g)/6
out(H,H/g,e,g/2)
print('hidden route common derivative and 13 rival')
out((e+g)/6,(2*g-e)/6)
# Non-flat family search on normalized integer populations. Equal energy
# tangent x=(1,-2,1) gives log(p1^2/(p0 p2)) and zero mean linear gap.
a,b,c=z.Ints('a b c')
def test(name,answer,*rules):
    sl=z.Solver();sl.add(*rules)
    assert sl.check()==answer
    print(name,answer)
    if answer==z.sat:assert all(z.is_true(sl.model().eval(r)) for r in rules)
base=[a>b,b>c,c>0]
test('equal-spacing Gibbs total six',z.unsat,*base,a+b+c==6,b*b==a*c)
test('equal-spacing Gibbs below seven',z.unsat,*base,a+b+c<7,b*b==a*c)
test('equal-spacing Gibbs witness',z.sat,*base,a+b+c==7,b*b==a*c,a==4,b==2,c==1)
test('flux leakage',z.unsat,(a-c)%3==0,(b+c)%3==0,(a+b)%3!=0)
test('transfer with unchanged flux',z.unsat,(a-c)%3==0,(a+1-c)%3==0)
# The CMI ruler on the same branch at the calibrated tilts.
def distance(q):
    psi=state(q)
    def H(ids):return S(split(psi,[int(i in ids) for i in range(6)]))
    def d(a,b):
        return 3-max(H([a,c])+H([b,c])-H([c])-H([a,b,c])
                     for c in set(range(6))-{a,b})/(2*log(3))
    return np.array([d(0,1),d(0,3)])
for j in [1,2]:
    v=np.eye(3)[j]-np.eye(3)[0]
    dp=(distance(p+1e-5*v)-distance(p-1e-5*v))/2e-5
    assert abs(dp[1])<1e-8 and abs(dp[0]+log(p[0]/p[j])/(2*log(3)))<1e-8
    print('CMI derivative %.8f cross zero'%dp[0])
# Two hidden single-port noise channels, observed on the full two-port marginal.
def marginal(r,t,ports):
    psi=state(p)
    bits=tuple(int(i in ports) for i in range(6))
    M=split(psi,bits)
    Y=split(np.roll(psi,1 if r==1 else -1,axis=r),bits)
    return (1-t)*M@M.T+t*Y@Y.T
for ports in [(0,1),(0,2)]:
    vals=[marginal(i,.01,ports) for i in [1,0]]
    ref=marginal(0,0,ports)
    assert np.allclose(*vals)==(ports==(0,1))
    rates=[np.sum((ref-u).diagonal()*np.log(ref.diagonal()))/.01 for u in vals]
    print('routing',ports,'%.9f %.9f'%tuple(rates))
