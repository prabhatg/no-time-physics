"""State-vector network for the public finite actuator. Order C,S,bath,T."""
import numpy as np
def turn(angle,phase=0):
    z=np.exp(1j*phase)*np.sin(angle)
    return np.array([[np.cos(angle),-z.conjugate()],[z,np.cos(angle)]])
def site(v,axis,M):
    return np.moveaxis(np.tensordot(M.astype(v.dtype),v,axes=(1,axis)),0,axis)
def module(cfg,dtype=np.complex128,phase=0):
    mode,o,alpha,chi,p,phi,theta,lam=cfg
    start=np.zeros((2,2,2,2),dtype)
    start[1,0,0,0]=np.exp(1j*phase)
    residual=0.
    def check(v):
        nonlocal residual
        residual=max(residual,abs(float(np.vdot(v,v).real)-1),
                     float(np.max(abs(v[0,0]))),float(np.max(abs(v[1,1]))))
    def swap(v,angle,tag):
        w=v.copy()
        R=turn(angle,tag).astype(dtype)
        w[0,1],w[1,0]=np.einsum('ij,jkl->ikl',R,np.stack([v[0,1],v[1,0]]))
        check(w)
        return w
    def actuator(v,program,carry):
        w=v.copy()
        w[1]=site(w[1],-1,turn(program))
        if carry:w[1]=site(w[1],-1,turn(theta))
        check(w)
        return w.ravel()
    def reuse(opposite=False):
        if mode=='fresh':return start.copy()
        # Full loan to store followed by controlled bath imprint and partial repayment.
        w=swap(start,-np.pi/2,0)
        w[0,1]=site(w[0,1],0,turn((-1 if opposite else 1)*np.arccos(lam)))
        check(w)
        return swap(w,np.arcsin(np.sqrt(p)),phi)
    returned=reuse()
    w=actuator(start,alpha,False)
    r=[actuator(start,j*np.pi/2,False) for j in range(4)]
    s=[actuator(returned,j*np.pi/2,True) for j in range(4)]
    d=actuator(reuse(mode=='outside'),chi,True)
    fidelity=abs(np.vdot(start,returned))**2
    return w,r,s,d,float(np.sum(abs(returned[1])**2)),float(fidelity),residual
def ports(left,right):
    # Two coherent success amplitudes and a separate failed sector.
    result=[]
    for tag in (1,-1j):
        result.append([float(np.linalg.norm((left+u*tag*right)/np.sqrt(2))**2) for u in (1,-1)])
    return np.array(result)
def caliber(cfg,dtype=np.complex128,phase=0):
    w,r,s,d,p,fid,res=module(cfg,dtype,phase)
    # Opposite writer probability 1/4. Common loss: two successive transfer
    # amplitudes 1/4 each. Fold sign-product outputs into + and - bins.
    a=[]
    for v in r:
        z=np.zeros((2,2))
        for t in (-1,1):
            for u in (-1,1):
                for j,tag in enumerate((1,-1j)):
                    amp=(w-t*u*tag*v)/(4*np.sqrt(2))
                    z[j,int(t*u==1)]+=np.linalg.norm(amp)**2/4
        a.append(z)
    b=[ports(v/(4*np.sqrt(2)),l/(4*np.sqrt(2))) for v in r[:2] for l in s[:2]]
    c=[ports(2*v/(4*np.sqrt(5)),d/(2*np.sqrt(5))) for v in s]
    data=np.array(a+b+c)
    expected=np.array([1/16]*8+[1/10]*4)
    res=max(res,float(np.max(abs(data.sum(-1)-expected[:,None]))))
    return data,p,fid,res
def target(cfg,k,l,dtype=np.complex128,phase=0):
    # Build both writer records by summing histories ending at a common loss.
    w,r,s,d,p,fid,res=module(cfg,dtype,phase)
    hist={0:1.}
    for bit in (k,l):
        nxt={}
        for loss,a in hist.items():
            nxt[loss]=nxt.get(loss,0)+a/2
            nxt[loss+1]=nxt.get(loss+1,0)+(-1 if bit==0 else 1)*a/2
        hist=nxt
    wt=sum(a*a for a in hist.values())
    rows=[]
    for tag in (1,1j,-1,-1j):
        out=[]
        for bit in (0,1):
            paths={}
            for loss,v in hist.items():
                for launch in (0,1):
                    # For the interfering pair only source loss zero launches.
                    # Spectator charged alternatives are acted on by the same
                    # unitary extension and enter only by their norm.
                    state=(w if loss==2 else r[0]) if not launch else d
                    if launch and loss==2:state=site(d.reshape(2,2,2,2),-1,turn(cfg[2])).ravel()
                    amp=v*(1 if not launch else (2*bit-1)*tag)/(2*np.sqrt(wt))
                    key=(loss+2*launch,loss%2)
                    paths[key]=paths.get(key,0)+amp*state
            out.append(sum(float(np.vdot(v,v).real) for v in paths.values()))
        rows.append(out)
    return wt,np.array(rows)
