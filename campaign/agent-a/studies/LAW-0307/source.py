"""Route by actual integer edge updates. Qubits are local degenerate rail labels."""
from math import pi,sqrt
import numpy as np
from itertools import product
I=np.eye(2); X=I[::-1]; Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
paulis=[X,Y,Z]
def log(*xs):
    print(*(format(float(x) if abs(x)>1e-12 else 0.,'.10g') if isinstance(x,(float,np.floating)) else x for x in xs))
class Bus:
    def __init__(self,L,K):
        self.L=L;self.K=K;self.b=0;self.field=[-K]*L;self.steps=0;self.last=[]
    def lap(self,s):
        c,self.b=self.b,0
        j=0;L=self.L;E=self.field
        for _ in range(L):
            l=j if s==1 else (j-1)%L
            old=E[l]
            c-=2*s*old+1;E[l]+=s
            j=(j+s)%L
            assert c>=0 and self.b+c+sum(x*x for x in E)==L*self.K**2
            assert all(E[i]-E[i-1]==int(i==0)-int(i==j) for i in range(L))
            self.steps+=1
        self.b,c=c,self.b
        assert c==0 and len(set(E))==1
        self.last.append((E[0],self.b))
    def reset(self,r):
        for _ in range(r):self.lap(-1)
        assert self.field==[-self.K]*self.L and self.b==0
def route(word,x,L,t,rule='square',cycles=1):
    bus=Bus(L,1)
    for _ in range(cycles):
        seen=set()
        for i,j in enumerate(word):
            if bool(x[j])==(j not in seen):bus.lap(1)
            seen.add(j)
            if i==1:
                n=bus.field[0];b=bus.b
                assert n*n*L+b==L
                z={'square':n*n,'linear':n,'common':n*n+b/L,'edge':4*n*n/L}[rule]
        bus.reset(2)
    return n,np.exp(-1j*t*z*cycles),bus
def source(t,L=4,word=(0,1,0,1),rule='square',mark='none',mu=1.,cycles=1):
    V=[]
    for x in product(range(2),repeat=2):
        n,u,b=route(word,x,L,t,rule,cycles)
        tag={'none':[1],'parity':[1,0] if n==0 else [mu,np.sqrt(1-abs(mu)**2)],
             'full':np.eye(3)[1+n],'sign':np.eye(2)[int(n<0)]}[mark]
        V.append(u*np.asarray(tag)/2)
    V=np.array(V)
    return V@V.conj().T
def corr(R):
    return np.array([[np.trace(R@np.kron(a,b)).real for b in paulis] for a in paulis])
def stats(R):
    P=R.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    assert abs(np.trace(R)-1)<1.e-10 and np.linalg.eigvalsh(R).min()>-1.e-10
    m=np.linalg.det(P[np.ix_([0,1,3],[0,1,3])])
    assert abs(m+abs(R[0,1]-R[1,3])**2/4)<1.e-10
    s=np.linalg.svd(corr(R),compute_uv=False)
    return 2*np.linalg.norm(s[:2]),-np.minimum(0,np.linalg.eigvalsh(P)).sum(),m.real
if __name__=='__main__':
    # Orthogonal rails carry their labels throughout, even with identical bus outputs.
    for L in [3,4,7,8,16]:
        for x in product(range(2),repeat=2):
            n,u,b=route((0,1,0,1),x,L,pi/2)
            assert n==sum(x)-1 and b.steps==4*L
            log('trajectory',L,*x,n,*b.last)
        for rule in ['edge','common','linear','square']:
            R=source(pi/2,L,rule=rule)
            log('pulse',L,rule,*stats(R))
        for j in [1,2,4]:
            R=source(pi/2,L,cycles=j)
            assert abs(stats(R)[1]-(j%2)/2)<1e-10
            log('reuse',L,j,*stats(R))
    for f in [0,.125,.25,.5,1.,1.5,2.]:
        t=pi*f
        R=source(t)
        assert abs(stats(R)[0]-2*sqrt(1+np.sin(t)**2))<1.e-10
        assert abs(stats(R)[1]-abs(np.sin(t))/2)<1.e-10
        D=np.diag(np.exp(-1j*t*(1+np.diag(np.kron(Z,Z)))/2))
        assert np.allclose(D@np.full((4,4),.25)@D.conj().T,R,atol=1e-12,rtol=0)
        for tag in ['none','sign','full','parity']:
            log('mark',f,tag,*stats(source(t,mark=tag,mu=0)))
        assert stats(source(t,word=(0,0,1,1)))[1]<1e-10
        assert stats(source(t,rule='linear'))[1]<1.e-10
        for mu in [0,.25,.5,.75,1,.5j,1j]:
            U=source(t,mark='parity',mu=mu)
            C=abs((mu*np.exp(-1j*t)).imag)
            assert abs(stats(U)[1]-C/2)<1e-10 and abs(stats(U)[0]-2*sqrt(1+C*C))<1e-10
            log('partial',f,mu,*stats(U))
    # In an independent three-state model execute a controlled shift and parity commutator.
    for a,b in product(range(2),repeat=2):
        rotor=Bus(4,1);amp=1
        if a:rotor.lap(1)
        if b:amp*=(-1)**rotor.field[0]
        rotor.reset(a)
        if b:amp*=(-1)**rotor.field[0]
        assert amp==(-1)**(a*b)
        log('commutator',a,b,amp)
    # Random Gram environments include arbitrary phases, no real-overlap assumption.
    rng=np.random.default_rng(307103)
    for j in range(300):
        V=rng.normal(size=(3,4))+1j*rng.normal(size=(3,4))
        V=V[[0,1,1,2]]/np.linalg.norm(V,axis=1)[[0,1,1,2],None]/2
        assert stats(V@V.conj().T)[1]>1e-10
    log('random count tags',300)
    # Paired conditional label kicks. Use a rational exact charged crossing table.
    log('correlation',corr(source(pi/2)))
