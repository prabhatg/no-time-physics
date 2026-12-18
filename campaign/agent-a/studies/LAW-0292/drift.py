"""Arb enclosures in the leading weak-binding Hamiltonian, fixed speed.
All energies reported as coefficients of alpha_em^2 unless specified."""
from flint import arb as A,ctx
ctx.prec=204
G=A(4)/27
h=G.sqrt()
mu=A(20)/33
def output(*xs):
    print(*(x.str(13) if isinstance(x,A) else x for x in xs))
def parts(p,e,q):
    a=e-A(q)/3
    l=e-A(q)/9
    x=1+p*p-a*a
    b=A(169)/81+p*p-l*l
    return a,l,x,b,x+1
def detjet(p,e,q,n,v):
    # axial/face/body active determinant; second element fixed-p frequency
    # derivative, last two total derivatives along (dp,de)=(1,v).
    a,l,x,b,z=parts(p,e,q)
    X=2*(p-a*v); B=2*(p-l*v)
    U=2*(1-v*v)
    c=G*p*p
    F=x*b*z-c*(z+x/n)
    Fe=-2*a*(b*(x+z)-c*(1+A(1)/n))-2*l*x*z
    L=X*b*(x+z)+x*B*z-2*G*p*(z+x/n)-c*X*(1+A(1)/n)
    L2=U*(b*(x+z)+x*z)+2*X*X*b+2*X*B*(x+z)
    L2-=2*G*(z+x/n)+4*G*p*X*(1+A(1)/n)+c*U*(1+A(1)/n)
    return F,Fe,L,L2

def root(p,q,n):
    # D at rest positive and its central entry vanishes at the upper endpoint.
    lo=1+A(q)/3
    hi=lo+2*p*p/3
    for _ in range(122):
        m=(lo+hi)/2
        f=detjet(p,m,q,n,A(0))[0]
        if f>0:lo=m
        else:
            assert f<0,(p,q,n,lo,hi,f)
            hi=m
    return lo.union(hi)
def band(n,q,v):
    lo=A(0);hi=A('0.1')
    def sign(p):
        e=root(p,q,n)
        return detjet(p,e,q,n,v)[2]
    assert sign(hi)>0
    for _ in range(70):
        m=(lo+hi)/2
        l=sign(m)
        if l>0:hi=m
        else:
            assert l<0
            lo=m
    p=lo.union(hi)
    # 1-Lipschitz motion of the first root
    e=root((lo+hi)/2,q,n)+A(0,hi-lo)
    a,l,x,b,z=parts(p,e,q)
    t=p*p/n; D=b*z-G*t
    # Global moving minimum, via spectral gap and rank-one projector distance.
    gap=min(b,z)-h*p
    norm=(2*G).sqrt()+2*abs(p-v*a)+4*v/9
    assert norm**2<gap*(1-v*v)
    F,Fe,L,L2=detjet(p,e,q,n,v)
    assert F.contains(0) and L.contains(0) and Fe<0
    longitudinal=-L2/Fe
    # Schur derivative at fixed E in a direction orthogonal to the drift.
    fx=1+G**2*n*t*t/D**2
    fb=G*n*t*z*z/D**2
    fs=fx+fb
    fe=-2*(a*fx+l*fb)
    outside=-2*(fs-G/b)/fe
    inside=-(2*(fs-G*b*z*z/D**2)-8*G**2*b*z*z*t/D**3)/fe
    if n==2:assert inside<outside
    if n==1:return [longitudinal,outside,outside]
    if n==2:return [longitudinal,inside,outside]
    return [longitudinal,inside,inside]
def bound(d,j):
    # even ground j=0 or first odd in transverse direction j=1,2.
    # Q_i are angular means, R_il angular fourth moments.
    w=[1,1,1]
    if j:w[j]=3
    S=sum(w)
    avg=sum(x*a for x,a in zip(d,w))/S
    # Exact variance of the diagonal anisotropy under spherical measure.
    var=2*sum(wi*(di-avg)**2 for wi,di in zip(w,d))/(S*(S+2))
    n=1 if j==0 else 2
    energy=-1/(2*n*n*avg)
    residual=var*(4*n/(A(n)-A('0.5'))-3)/(4*avg**4*n**4)
    second=-1/(2*(n+1)**2*min(d))
    assert second>energy and residual>=0
    return energy.union(energy-residual/(second-energy))
gap=3*mu/8
for v in map(A,('0.01','0.03','0.05')):
    for n in (1,2,3):
        d=[x+y for x,y in zip(band(n,1,v),band(n,-1,v))]
        d[0]/=1-v*v
        u,x,y=[bound(d,j)*(1-v*v) for j in range(3)]
        output('v axis-count',v,n,'Hessian',*d)
        output('  gap_1 gap_2 D1 D2',(x-u),(y-u),(1-(x-u)/gap)/(v*v),(1-(y-u)/gap)/(v*v))
        if n==2:
            assert y>x
            output('  signed P out minus in',y-x,'fraction divided by v²',(y-x)/(gap*v*v))
        else:assert (x-y).contains(0)
