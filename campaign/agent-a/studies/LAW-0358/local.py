"""Physical attack on subtraction-free transfer. Canonical scalar tree theory."""
import numpy as np
from math import sqrt,pi

m2=np.array([16.1,63.9,16.1,63.9])
V=np.array([[.15,.04,.006,.008],[.09,.013,.05,.007],
            [.04,.007,.01,.02],[.03,.01,-.005,.004]])
def out(tag,*numbers):
    print(tag,*("%.11g"%x for x in numbers))
def C(v,s):
    return v.T@((m2/(m2-s))[:,None]*v)
A=C(V,0)
B=C(V,-4)
assert np.linalg.matrix_rank(A)==4
bare=4+C(V,4)[0,0]
n=bare-A[0,0]
D=A[1:,1:]+np.outer(A[0,1:],A[0,1:])/n
stability=.75*np.linalg.eigvalsh(D)[-1]
out("bare_X_sq,static_X_sq,required_stabilizer",bare,n,stability)
assert n>0 and .1>stability

# Positive-exchange lower and upper matrix bounds via convexity
lo=.8
hi=16/17
def f(t): return t/(2*t-1)
L=.5*(A+A@np.linalg.solve(2*B-A,A))
U=(f(lo)*(hi*A-B)+f(hi)*(B-lo*A))/(hi-lo)
err=np.sqrt((U-L)[0,0]*np.diag(U-L)[1:3])
assert np.max(abs(L-C(V,4)))<1e-12
ml,mh=.06564139363,1.251142501
pl=sqrt(1-ml**2)
pm=sqrt((4-(ml+mh)**2)*(4-(ml-mh)**2))/4
def br(a,b):
    return 2*pm*b*b/(pl*a*a+2*pm*b*b)
a,b=L[0,1:3]
assert a>err[0] and b>err[1]
blo=br(a+err[0],b-err[1])
bhi=br(a-err[0],b+err[1])
out("pure_center_LL_LH_max_errors",a,b,*err)
out("conservative_BR_interval",blo,bhi)
h=np.sqrt(4/(m2[:2]+4))
u=h*V[:2,0]
O=2*np.outer(u,u)/(u@u)-np.eye(2)
for name,Q in [('identity',np.eye(2)),('reflected',O)]:
    W=V.copy()
    W[:2]=(Q@(h[:,None]*V[:2]))/h[:,None]
    assert np.max(abs(W[:,0]-V[:,0]))<1e-13
    contact=A-C(W,0)
    print(name)
    out("contact_Xrow",*contact[0])
    def T(s):return C(W,s)+contact
    def residual(s):return np.max(abs(T(s)-C(V,s)))
    out("raw_C0_error, matched_errors_at_0_m4_m2",np.max(abs(contact)),*(residual(s) for s in (0,-4,-2)))
    assert max(residual(0),residual(-4))<1e-12
    if name=='reflected':
        assert np.max(abs(contact))>1e-6 and residual(-2)>1e-8
    mass=np.diag(np.r_[bare-contact[0,0],m2])
    mass[0,1:]=mass[1:,0]=-np.sqrt(m2)*W[:,0]
    spectrum,e=np.linalg.eigh(mass)
    out("physical_masses",*np.sqrt(spectrum))
    assert abs(spectrum[0]-4)<1e-12 and min(spectrum[1:])>=16 and max(spectrum)<=64
    Z=1/(1+np.sum(m2*W[:,0]**2/(m2-4)**2))
    state=e[:,0]*np.sign(e[0,0])
    assert abs(state[0]**2-Z)<1e-12
    cubic=(state[1:]*np.sqrt(m2))@W[:,1:]+state[0]*contact[0,1:]
    assert np.max(abs(cubic-np.sqrt(Z)*T(4)[0,1:]))<1e-11
    bmix=br(*cubic[:2])
    width=(pl*cubic[0]**2+2*pm*cubic[1]**2)/(32*pi)
    out("Z,physical_cubics_LL_LH_HH,width,BR",Z,*cubic,width,bmix)
    if name=='identity':
        assert blo<=bmix<=bhi
    else:
        assert bmix<blo or bmix>bhi
    # Exploratory repair for arbitrary constant contacts using third calibration
    P=(T(0)-T(-2))/2
    R=(T(0)-T(-4))/4
    def ff(z):return z/(4*z-3)
    x,y=.9,33/34
    low=T(0)+P+3*P@np.linalg.solve(4*R-3*P,P)
    high=T(0)+4*(ff(x)*(y*P-R)+ff(y)*(R-x*P))/(y-x)
    assert np.max(abs(T(4)-low))<1e-12
    da,db=np.sqrt((high-low)[0,0]*np.diag(high-low)[1:3])
    aa,bb=low[0,1:3]
    q,r=br(aa+da,bb-db),br(aa-da,bb+db)
    assert aa>da and bb>db and q<=bmix<=r
    out("third_point_BR_interval",q,r)
    if name=='identity': first=q,r
    else: assert first[1]<q
