"""Independent two-event energy and Bell tests. Unit oscillator inputs."""
from mpmath import mp
mp.dps = 55
r = mp.mpf
pi = mp.pi
c = r(8)/9
ss = [1, 2, 4, 8, 16]
def fmt(*args):
    print(*(mp.nstr(x, 15) if not isinstance(x, str) else x for x in args))
def circle(fn):
    return mp.quad(lambda t: fn(mp.cos(t), mp.sin(t)), [0, pi/2, pi, 3*pi/2, 2*pi])/(2*pi)
# Position overlap. Radial integration cancels the two powers of r in the Gaussian.
def mix(x,y):
    return 2/(x*x+y*y+x*x+(y-c*x)**2+1j*c*x*y)
a = circle(mix)
b = 1/mp.sqrt(1+5*c*c/16+1j*c*c/4)
assert abs(a-b)<r('1e-20')
fmt('one copy overlap, abs, phase', a, abs(a), mp.arg(a))
fmt('angular vs determinant gap < 1e-20')

def energy(d):
    # Relative to initial zero-point energy 1, via direct wavefunction derivatives
    def density(q,p,idx):
        x,y=q,p+d*q
        grad1 = -x+d*(y-d*x)+1j*(x-d*y/2)
        grad2 = -(y-d*x)+1j*(y-d*x/2)
        return ((x*x+abs(grad1)**2)/2,(y*y+abs(grad2)**2)/2)[idx]
    W = [circle(lambda q,p: density(q,p,i))-r(1)/2 for i in (0,1)]
    D=mp.matrix([[1,0],[-d,1]])
    G=D**-1
    J=(D+D.T)/2
    T=mp.matrix(4)
    T[:2,:2]=G
    T[2:,:2]=J*G
    T[2:,2:]=D.T
    I=mp.eye(2)
    O=mp.matrix(4)
    O[:2,2:]=I
    O[2:,:2]=-I
    assert mp.norm(T*O*T.T-O)<r('1e-35')
    V=T*T.T/2
    for i in range(2):
        assert abs((V[i,i]+V[i+2,i+2]-1)/2-W[i]) < r('1e-35')
    # Gaussian number variance from symmetric covariance for two modes
    var = sum(v*v for v in V)/2-r(1)/2
    assert abs(sum(W)-r(1)/2-3*d*d/8-d**4/16)<r('1e-35')
    fmt('c, Wpast, Wnew, Wtotal, energy variance',d,*W,sum(W),var)
    return sum(W),var
W0,V0=energy(r(0))
W1,V1=energy(c)

def bell(s,eta,leak):
    # P,Q are represented in their 2-state span, with overlap phase compensated.
    P=mp.matrix([1,0])
    Q=mp.matrix([s,mp.sqrt(1-s*s)])
    # X and Z under unread +1
    X=eta*mp.matrix([[0,1],[1,0]])+(1-eta)*mp.eye(2)
    Z=eta*mp.matrix([[1,0],[0,-1]])+(1-eta)*mp.eye(2)
    def corr(A,v):
        B=eta*(2*v*v.T-mp.eye(2))+(1-eta)*mp.eye(2)
        return sum(A[i,j]*((P,Q)[i].T*B*(P,Q)[j])[0]*
                   (leak if i!=j else 1)/2 for i in [0,1] for j in [0,1])
    ans=corr(X,P)+corr(X,Q)+corr(Z,P)-corr(Z,Q)
    direct=2*(1+eta*(leak*s+s*s-2)+2*eta**2*(1-s*s))
    assert abs(ans-direct)<r('1e-40')
    return ans

def budget(v):
    gap=(v-2)/8
    if gap<=0:return '-'
    A=mp.sqrt(mp.log(10**6));B=mp.sqrt(mp.log(20))
    return str(int(mp.ceil((A+B)**2/(2*gap*gap))))

eff=[r('.80'),r('.90'),r('.95'),r(1)]
fmt('S s compensating_phase dark etaCrit CHSH(.8 .9 .95 1) nominal_N(.8 .9 .95 1) leak0 leakHalf')
for S in ss:
    s=abs(a)**S
    vals=[bell(s,e,1) for e in eff]
    critical=(2+s)/(2*(1+s))
    assert abs(bell(s,critical,1)-2)<r('1e-40')
    assert abs(bell(s,1,s)-2)<r('1e-40')
    assert vals[-1]>2
    fmt(S,s,-S*mp.arg(a),(1-s)/2,critical,*vals,*[budget(v) for v in vals],
        bell(s,1,0),bell(s,1,r('.5')))
assert max(bell(abs(a)**S,1,1) for S in ss)>r('2.35')
fmt('S extraWorkQ minimumSumDriveSD at ideal efficiency  minimumInitialSDfromMarginals')
for S in ss:
    s=abs(a)**S
    fmt(S,S*(W1-W0),S*(W1-W0)*s/mp.sqrt(1-s*s),mp.sqrt(S*max(V1,V0)))
# Supplemental exact-state pump. Use a separate high precision interval implementation.
from flint import arb,arb_mat,ctx
ctx.prec=640
def occupations(d):
    T=arb_mat([[1,0,0,0],[d,1,0,0],[1-d*d/2,-d/2,1,-d],[d/2,1,0,1]])
    V=T*T.transpose()
    W=sum(V[i,i] for i in range(4))/4-1
    var=sum(v*v for v in V.entries())/8-arb(1)/2
    assert W==arb(1)/2 if d==0 else W>arb(1)/2
    delta=arb(0) if d==0 else (var-2*W-W*W).sqrt()
    return W,var,[(W+delta)/2,(W-delta)/2]

def counts(xs,S,K=128):
    v=[arb(1)]+[arb(0)]*K
    for x in xs:
        u=[1/(1+x).sqrt()**S]
        for m in range(1,K+1):
            u.append(u[-1]*x/(1+x)*(S+2*m-2)/(2*m))
        v=[sum(v[j]*u[k-j] for j in range(k+1)) for k in range(K+1)]
    return v

d=arb(8)/9
a0,v0,x0=occupations(arb(0))
a1,v1,x1=occupations(d)
print('S vacuumP vacuumQ pumpMean gammaLower gammaTailUpper CHSHLower CHSH@.95Lower')
for S in ss:
    p,q=counts(x0,S),counts(x1,S)
    gamma=sum((a*b).sqrt() for a,b in zip(p,q))
    tail=((1-sum(p))*(1-sum(q))).sqrt()
    s=1/(((1+5*d*d/16)**2+d**4/16).sqrt().sqrt()**S)
    assert gamma>s and gamma+tail<1
    assert ((a1-a0)*S*gamma)**2 < ((v0*S).sqrt()+(v1*S).sqrt())**2*(1-gamma**2)
    chsh=lambda e:2*(1+e*(gamma*s+s*s-2)+2*e**2*(1-s*s))
    assert chsh(arb(1))>2
    print(S,*(a.str(13) for a in [p[0],q[0],S*(a0+a1),gamma,tail,chsh(arb(1)),chsh(arb(19)/20)]))
