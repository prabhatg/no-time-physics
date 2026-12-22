"""Post-score sensitivity. Leading-log iteration of the specified one-loop field only."""
from mpmath import mp as m
m.dps=75
w=(m.log10(m.mpf('513974356.2636227'))-7)/2
a,b=[list(map(m.mpf,line.split())) for line in [
    '4.39 .97 1.93 2.22 .961 .6462 .22706 4.486 3.96 1.139',
    '3.90 .87 1.72 1.98 .844 .5838 .22706 4.560 4.03 1.139']]
u,d,s,c,b,t,r12,r23,r13,delta=[(x+w*(y-x))*m.mpf(10)**k for x,y,k in zip(a,b,[-6,-5,-4,-3,-2,0,0,-2,-3,0])]
def rot(i,j,h,phase=0):
    M=m.eye(3)
    M[i,i]=M[j,j]=m.cos(h)
    M[i,j]=m.sin(h)*m.exp(-1j*phase)
    M[j,i]=-M[i,j].conjugate()
    return M
V=rot(1,2,r23)*rot(0,2,r13,delta)*rot(0,1,r12)
A=m.diag([u,c,t])
D=m.diag([d,s,b])
P=A*A
def tr(Z):return sum(Z[j,j] for j in range(3))
v1,v2,v3=[abs(V[j,j]) for j in range(3)]
p=u*(t*t-c*c)/(c*(t*t-u*u))
q=t*(c*c-u*u)/(c*(t*t-u*u))
beta=m.arg(V[1,1])
z=m.findroot(lambda z:z-v2*m.sin(beta+m.asin(p*z/v1)+m.asin(q*z/v3)),0)
V=V*m.diag([m.exp(1j*(m.asin(j/r)-m.arg(V[i,i]))) for i,(j,r) in enumerate(zip([-p*z,z,-q*z],[v1,v2,v3]))])
L,Z=m.eighe(A**-1*V*(D*D)*V.H*A**-1)
polar=A*Z*m.diag([m.sqrt(y) for y in L])*Z.H
def rec(h,k):
    return V*D*m.diag([m.exp(1j*w) for w in (h,k,-h-k)])*V
def residual(h,k):
    T=A**-1*rec(h,k)
    return m.im(tr(T)),m.im(tr(T**-1))
tstep=-1/(16*m.pi**2)
def run(B0,nmax=14):
    a,b,j,g,f,c,d=[A],[B0],[],[],[],[],[]
    v=[m.eye(2)]
    def op(X,Y):return sum((X[i]*Y[n-i] for i in range(n+1)),0*(X[0]*Y[0]))
    for n in range(nmax):
        ah,bh=[t.H for t in a],[t.H for t in b]
        P,Q=op(a,ah),op(b,bh)
        j.append(P-Q);g.append(op(ah,a)-op(bh,b))
        f.append(3*tr(P+Q));c.append(6*tr(op(a,bh)));d.append(m.conj(c[-1]))
        da=op(j,a)+op(a,g)+op(f,a)+op(c,b)
        db=-op(j,b)-op(b,g)+op(f,b)+op(d,a)
        # rows of v are co-running up-type coefficient vectors
        dv=-op(v,[m.matrix([[h,k],[l,h]]) for h,k,l in zip(f,c,d)])
        a.append(da/(n+1));b.append(db/(n+1));v.append(dv/(n+1))
    def phase(x,N):
        def ev(y):return sum((y[n]*tstep**n for n in range(N+1)),0*y[0])
        y,z=m.matrix([[1,x]])*ev(v)
        aa,bb=ev(a),ev(b)
        return m.arg(m.det(y*aa+z*bb)*m.det(m.conj(y)*bb+m.conj(z)*aa))
    X=A**-1*B0;K=B0.H*B0-A.H*A
    quad=-2*m.im(c[0]*tr(X*K)-m.conj(c[0])*tr(X**-1*K))
    print(m.nstr(quad*tstep**2,9) if abs(quad)>1e-55 else 'zero',end=' ')
    def log2(H,L,bar):
        def comp(i):
            return sum((bar(v[k][0,0])*H[i-k]+bar(v[k][0,1])*L[i-k] for k in range(i+1)),m.zeros(3))
        return tr(H[0]**-1*comp(2)-(H[0]**-1*comp(1))**2/2)
    assert abs(m.im(log2(a,b,lambda w:w)+log2(b,a,m.conj))-quad)<m.mpf('1e-55')
    res=[]
    for x in (0,m.mpf('.000001')):
        ans=[phase(x,n) for n in (10,nmax)]
        assert abs(ans[1]-ans[0])<m.mpf('1e-18')
        res.append(ans[1])
    print(*[m.nstr(t,10) if abs(t)>1e-55 else 'zero' for t in res])
print('quadratic term at zero, then iterated co-running phases at one downward log, x=0 and 1e-6')
for seed in ((-.001,-.039),(1.87,1.35),(2.465,.712),(3.141,-3.105)):
    run(rec(*m.findroot(residual,seed)))
run(polar)
run(V*D*V.H)
