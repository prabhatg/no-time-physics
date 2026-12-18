from source import *
rng=np.random.default_rng(307001)
A=[X,Z];B=[(X+Y)/sqrt(2),(X-Y)/sqrt(2)]
def setting(O,s):
    return (I+s*O)/2
def povm(op,e):
    return [e*setting(op,s) for s in [1,-1]]+[(1-e)*I]
def distribution(R,a,b,e):
    return np.array([[np.trace(R@np.kron(p,q)).real for q in povm(b,e)] for p in povm(a,e)])
def margins(R):return np.trace(R.reshape(2,2,2,2),axis1=1,axis2=3)
def raw(name,R,e):
    E=M=V=0;N=100000
    for i,j in product(range(2),repeat=2):
        a,b=A[i],B[j];P=distribution(R,a,b,e)
        assert abs(P.sum()-1)<1e-12 and P.min()>-1e-12
        assert np.allclose(P.sum(1),distribution(R,a,B[1-j],e).sum(1))
        assert np.allclose(P.sum(0),distribution(R,A[1-i],b,e).sum(0))
        samples=rng.multinomial(N,P.ravel().clip(min=0))
        scores=np.outer([1,-1,1],[1,-1,1])*(-1)**(i*j)
        v=(P*scores).sum(); E+=v;M+=samples@scores.ravel()/N;V+=(1-v*v)/N
        log('counts',name,e,i,j,*samples)
    Ef=sum((-1)**(i*j)*np.trace(R@np.kron(e*a+(1-e)*I,e*b+(1-e)*I)).real
           for i,a in enumerate(A) for j,b in enumerate(B))
    assert abs(Ef-E)<1.e-10 and abs(M-E)<5*sqrt(V)
    log('score',name,e,E,M,sqrt(V),(M-E)/sqrt(V))
    if E>2:log('fiveSE',name,e,int(np.ceil(N*25*V/(E-2)**2)))
    return E
for e in [1.,.9,.85,.8]:
    for label,R in [('clean',source(pi/2)),('linear',source(pi/2,rule='linear')),
                    ('flux',source(pi/2,mark='full')),('energy',source(pi/2,mark='parity',mu=0))]:
        s=raw(label,R,e)
        if label=='clean':assert abs(s-2*sqrt(2)*e*e-2*(1-e)**2)<1e-10
# Honest delayed setting choices and trace-preserving future extensions.
R=source(pi/2)
for b in B:
    late=sum(np.kron(I,p)@R@np.kron(I,p) for p in [setting(b,z) for z in [-1,1]])
    assert np.max(abs(margins(late)-margins(R)))<1.e-12
for j in range(100):
    U=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    V=np.kron(I,U)
    assert np.max(abs(margins(V@R@V.conj().T)-margins(R)))<1.e-12
# Swap n=0 with +1, phase, and undo using a closed conditional shuttle.
for L in [3,4,7,8,16]:
    v=[]
    for x in product(range(2),repeat=2):
        b=Bus(L,1)
        for _ in range(sum(x)):b.lap(1)
        r=b.field[0]
        move={-1:0,0:1,1:-1}[r]
        if move:b.lap(move)
        v.append((-1j)**(b.field[0]**2)/2)
        if move:b.lap(-move)
        for _ in range(2-sum(x)):b.lap(1)
        b.reset(2)
    R=np.outer(v,np.conj(v))
    assert abs(stats(R)[0]-sqrt(6))<1.e-10
    log('intervention L S N minor',L,*stats(R))
# Measure full energy on a separate branch. Diagonal probabilities do not depend on the kick.
for p in [(1,2),(100,101),(1,1)]:
    log('potential at radii',*p,.5*(1/p[0]-1/p[1]))
