"""Fixed-word singlet analyzer with independently propagated probe and explicit loss."""
import numpy as np
from scipy.linalg import block_diag
from scipy.stats import poisson
rng=np.random.default_rng(36173)
mu=64
q=np.exp(1j*np.arcsin(3/mu))
weights=np.array([1,-9,16,-8])/np.sqrt(402)
n=np.arange(201)
p=poisson.pmf(n,mu)
assert poisson.sf(200,mu)<1e-35
ez=np.exp(mu*(q-1))
assert abs((p@(q**n))-ez)<1.e-11

def random_frames(d,m):
    q,r=np.linalg.qr(rng.normal(size=(m,d,d))+1j*rng.normal(size=(m,d,d)))
    z=r.diagonal(axis1=-2,axis2=-1)
    q*=z[:,None,:]/abs(z)[:,None,:]
    q[:,:,0]/=np.linalg.det(q)[:,None]
    return q
def dagger(u):
    return u.conj().swapaxes(-1,-2)
def root(h):
    a,u=np.linalg.eigh(h)
    assert min(a)>0
    return (u*np.sqrt(a))@dagger(u)
def test(name,A,B,reverse=False):
    d=len(A)
    I=np.eye(d,dtype=complex)
    W=A@B@dagger(A)@dagger(B)
    if reverse: W=dagger(W)
    loops=[I,A,B,W]
    coeff=np.array([np.trace(v)/d for v in loops])*weights
    # local gauge changes transform source and both ends of each path
    U=random_frames(d,4)
    links=[U[j+1]@dagger(U[j]) for j in range(3)]
    returns=[U[0]@loops[j]@dagger(U[j]) for j in range(4)]
    read=np.hstack([c*r for c,r in zip(weights,returns)])
    assert np.linalg.norm(read@dagger(read)-I)<1.e-11
    S=np.kron(np.diag(np.ones(3),-1),I)
    G=block_diag(*U)
    R=G@S@dagger(G)
    for j in range(3):
        assert np.linalg.norm(R[(j+1)*d:(j+2)*d,j*d:(j+1)*d]-links[j])<1.e-11
    def F(t):
        return np.exp(-t)*(coeff@np.array([1,t,t*t/2,t**3/6]))
    print(name,'trace commutator',fmt(np.trace(W)/d))
    for xi in [.25,1.]:
        e=xi/mu
        J=np.eye(4*d)
        T=(1-e)*J+e*R
        D=np.block([[T,root(J-T@dagger(T))],[root(J-dagger(T)@T),-dagger(T)]])
        assert np.linalg.norm(dagger(D)@D-np.eye(8*d))<1e-10
        state=J[:,:d].copy()
        nums=[]
        loss=[]
        power=0.
        for k in n:
            assert abs(power+np.linalg.norm(state)**2/d-1)<1.e-10
            nums.append(np.trace(read@state)/d)
            loss.append(power)
            step=D[:,:4*d]@state
            state=step[:4*d]
            power+=np.linalg.norm(step[4*d:])**2/d
        avg=p@nums
        joint=(p*q**n)@nums
        assert abs(F(xi)-avg)<1.e-10 and abs(ez*F(xi*q)-joint)<1.e-10
        assert abs(avg)>1.e-5
        print(xi,'mean',fmt(avg),'joint',fmt(joint),'ratio-1',fmt(joint/(ez*avg)-1),'lost probe',round(float(p@loss),8))
    return F(1.)
def fmt(z):
    return ' '.join('%.9f'%(0 if abs(x)<1.e-12 else x) for x in [z.real,z.imag])
A=1j*np.array([[0,1],[1,0]])
B=1j*np.diag([1,-1])
w=np.exp(2j*np.pi/3)
C=np.diag([1,w,w*w])
D=np.roll(np.eye(3),1,axis=0)
test('scalar',np.eye(1),np.eye(1))
test('SU2',A,B)
test('SU2 commuting',A,A)
m=test('SU3',C,D)
r=test('SU3 reversed',C,D,True)
alt=test('SU3 conjugated',C.conj(),D)
test('SU3 commuting',C,C)
assert abs(r-alt)<1.e-10
delta=np.imag(m-r)
margin=2*(np.sqrt(2*np.log(80)/200000)+.0025)
print('oriented difference, simultaneous margin',round(float(delta),8),round(float(margin),8))
assert delta<-.03 and -delta>2*margin
for d in (2,3):
    a,b,c,f=[random_frames(d,40000) for _ in range(4)]
    def tr(x):
        return np.mean(np.trace(x,axis1=-2,axis2=-1))/d
    frozen=tr(a@b@dagger(a)@dagger(b))
    fresh=tr(a@b@dagger(c)@dagger(f))
    assert abs(frozen-1/d**2)<.018 and abs(fresh)<.018
    print(d,'Haar frozen vs fresh',fmt(frozen),fmt(fresh))
u,v=np.array([[np.exp(.74j)]]),np.array([[np.exp(-1.5j)]])
assert abs(test('U1',u,v)-test('U1 reversed word',u,v,True))<1.e-11
assert abs(test('SU2 reversed word',A,B,True)-np.exp(-1)*(1+8/6)/np.sqrt(402))<1.e-11
