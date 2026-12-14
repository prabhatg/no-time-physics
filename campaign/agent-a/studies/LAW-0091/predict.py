import numpy as np,scipy.linalg as la,math,json
import source,cases as c
g=.75; lam=.125
q=1/16
gap=math.log(15)
rates=[.125,1.5,18.]
def entropy(dist):return -sum(x*math.log(x) for x in np.ravel(dist) if x>0)
def thermal(p):
    # Independent binary symmetric channels on (b, b*fair).
    A=np.array([[1-q,q],[q,1-q]])
    P=A@np.array([[1-p,0],[p/2,p/2]])@A
    H=entropy(P)
    r,d=P.sum(axis=1)[1],P.sum(axis=0)[1]
    h=lambda a:entropy([a,1-a])
    return dict(FD=P.tolist(),Q=gap*(r+d-2*q),bathS=H-2*h(q),correlation=h(d)+h(r)-H,
                flagMI=h(r)-h(q),tagMI=h(d)-(h(q)+h(r))/2)
def isolated(u):
    return 4*g*g*u/((lam+u)*(4*g*g+lam*u))
def forecast(case,extra):
    u=lam/(1-extra)
    S,H=source.model(case)
    A=np.array(S)
    idx=np.where(A[:,:3].min(axis=1)>=2)[0]
    n=len(H)
    diag=H.diagonal()
    H=np.block([[H,g*np.eye(n)[:,idx]],[g*np.eye(n)[idx],np.diag(diag[idx])]])
    gamma=np.r_[np.full(n,lam),np.full(len(idx),u)]
    K=-1j*H-np.diag(gamma/2)
    rhs=np.zeros_like(K);rhs[0,0]=-1
    X=la.solve_continuous_lyapunov(K,rhs)
    assert np.max(abs(K@X+X@K.conj().T-rhs))<1e-8
    out=X.diagonal().real*gamma
    p=sum(out[n:])
    count=out[:n].copy();count[idx]+=out[n:]
    z=source.measures(case,S,count)
    obs={k:z[k] for k in ('impulse','kinetic','source','flight','store','reservoir','latch','detune','first','triple')}
    obs['order']=(out[n:]@(A[idx,3,None]==np.arange(3))).tolist()
    obs['bondwork']=-np.sum(((H-np.diag(H.diagonal()))@X).diagonal().real*gamma)
    angle=sum(c.setup(case)[3])
    obs.update(mark=p,escape=p*extra,phase=[p*math.cos(angle),p*math.sin(angle)],**thermal(p))
    return obs
if __name__=='__main__':
    print(json.dumps([[[isolated(u),1-lam/u] for u in rates],
        [[forecast(case,1-lam/u) for u in rates] for case in c.cases]],separators=(',',':')))
