"""Determinant density at two periodic fluxes and a transverse modulation."""
from links import np,g,evaluate,geom,phases
from itertools import product
I=np.eye(4)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
def grid(L,axes):
    k=np.pi*(np.arange(L//2)*2+1)/L
    pts=[k[:L//4] if a and L%4==0 else k for a in axes]
    return np.array(list(product(*pts)))
def hop(q):
    u=q[:,:,None,None]
    return I*np.cos(u)-1j*g*np.sin(u)
def density(B):
    U,s,W=np.linalg.svd(B)
    Q=U@W
    z=np.linalg.eigvalsh(Q+Q.conj().transpose(0,2,1))+2
    assert min(s.ravel())>1.e-9 and np.min(z)>0
    return np.array([2*np.mean(np.log(m*m+(1-m*m/4)*z)) for m in (0.,.1)]+[4*np.mean(np.log(s))])
def flux(L):
    q=grid(L,[1]*4)
    val=0
    for a in np.array_split(q,1+len(q)//500):
        h=hop(a)
        B=3*np.eye(16)-sum(np.kron(g[i],h[:,i]) for i in range(4))
        val+=len(a)*density(B)
    return val/len(q)
def flat(L):
    a=grid(L,[0]*4)
    x=3-np.cos(a).sum(axis=1)
    z=2+2*x/np.sqrt(x*x+(np.sin(a)**2).sum(axis=1))
    return np.array([2*np.mean(np.log(m*m+(1-m*m/4)*z)) for m in (0.,.1)]+[2*np.mean(np.log(x*x+(np.sin(a)**2).sum(axis=1)))])
def stripe(L,t):
    q=grid(L,[1,0,0,0])
    val=0.
    for a in np.array_split(q,1+len(q)//2000):
        h=hop(a)
        v=I*np.sin(a[:,1,None,None])+1j*g[1]*np.cos(a[:,1,None,None])
        B=np.kron(np.eye(2),3*I-h[:,1]*np.cos(t)-h[:,2]-h[:,3])-np.kron(X,h[:,0])+np.kron(Z,v)*np.sin(t)
        val+=len(a)*density(B)
    return val/len(q)
def printrow(*vals):
    print(*('%.11g'%a for a in vals),flush=True)
if __name__=='__main__':
    print('L flat_0 pi_0 excess_0 flat_01 pi_01 excess_01 flat_B pi_B excess_B')
    for L in (2,4,6,8,12,16,24,32,48):
        a=flat(L)
        b=flux(L)
        printrow(L,*np.array([a,b,b-a]).T.ravel())
        if L==32:prev=b-a
        if L==48:assert np.max(abs(prev-b+a))<.001
        if L in (2,4):
            for label,val in [('flat',a),('pi',b)]:
                raw=[r.split() for r in open('links.log') if r.startswith('%d %s '%(L,label))][0]
                assert np.max(abs(np.array(raw[-2:],float)/L**4-val[:2]))<1.e-7
    print('L transverse Pi(pi)/4 for m0 m01 B, then half-step m0 m01 B')
    for L in (4,6,8,12,16,24,32):
        a=flat(L)
        assert np.max(abs(stripe(L,0)-a))<1e-11
        printrow(L,*np.concatenate([(a-stripe(L,t))/(2*t*t) for t in (.02,.01)]))
    # Explicit dense even-torus verification of a transverse mode.
    L=4
    x,_=geom(L)
    U=phases(L)
    U[:,1]*=np.exp(.2j*(-1)**x[:,0])
    v=evaluate(U,L)
    assert np.max(abs(np.array(v[-2:])/L**4-stripe(L,.2)[:2]))<1e-10
    print('periodic cell checks passed')
