"""Enumerate from the pump by legal directed moves. Propagate the two recoil sectors."""
from collections import deque
import numpy as np,scipy.linalg as la,scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from itertools import product
import cases as c
import json
def build(case):
    _,s,x,b,l=case
    # A node is (w,v,t,label), codes 0 stored, 1 ready, 2 guide, 3 through 6 detector.
    initial=(0,0,0,0)
    q=deque([initial])
    ix={None:0,initial:1}
    links=[(0,1,c.pump,0.)]
    def attach(a,to,h,phase=0):
        if to not in ix:
            ix[to]=len(ix)
            q.append(to)
        links.append((ix[a],ix[to],h,phase))
    while q:
        node=q.popleft()
        w,v,t,flag=node
        if not w:attach(node,(1,1,t,flag),c.stores[0])
        if not t:attach(node,(w,v,1,flag),c.stores[1])
        for i,pos in enumerate(node[:3]):
            if pos in (0,6):continue
            new=list(node)
            new[i]+=1
            amp=c.hop[i]
            phase=0.
            if pos<=2:
                amp*= (1+[.48,-.42,.17][i]*s*b)/np.sqrt(l)
            if pos==2:
                new[3]=flag or i+1
                phase=c.angles[i]*(x+s*b*[.6,-.5,.3][i])
            attach(node,tuple(new),amp,phase)
    H=np.zeros((len(ix),len(ix)),complex)
    for u,v,amp,theta in links:
        H[v,u]=amp*np.exp(1j*theta)
        H[u,v]=H[v,u].conjugate()
    op=[]
    for state in ix:
        w,v,t,f=state or initial
        a=[w,v,t]
        r=dict(first=[float(f==i) for i in (1,2,3)],marginal=[float(z>=3) for z in a],
               none=float(f==0),triple=float(min(a)>=3),impulse=0.,kinetic=0.,store=0.,
               reservoir=0.,latch=0.,source=0.,flight=0.,detune=0.)
        r['ordered']=[r['triple']*v for v in r['first']]
        r['pair']=[float(a[i]>=3 and a[j]>=3) for i,j in [(0,1),(1,2),(2,0)]]
        for i,z in enumerate(a):
            if z==0:r['source']+=8
            if z in (1,2):r['flight']+=8
            if z>=2:
                impulse=[1,-2,1][i]*(-1 if s<0 else 1)
                r['impulse']+=impulse
                r['kinetic']+=impulse**2/(2*c.mass[i]*l)+impulse**2/(4*c.mass[i]*l)
                r['detune']+=[-.11,0,.11][i] if z==2 else .031*(z-3)
            if z>=3:
                r['store']+=6
                r['latch' if z==3 else 'reservoir']+=2
        assert sum(r[k] for k in ('flight','source','store','latch','reservoir'))==24
        H[ix[state],ix[state]]=r['kinetic']+r['detune']
        op.append(r)
    return H,{k:np.array([r[k] for r in op]) for k in op[0]},list(ix)
def spectral(H):
    e,U=la.eigh(H,driver='evd')
    return e,U*U[0].conj()
def integrate(H,M,e,A,T=None):
    diff=e[:,None]-e[None,:]
    C=(np.abs(diff)<1.e-10).astype(float) if T is None else np.sinc(diff*T/(2*np.pi))*np.exp(-.5j*T*diff)
    rho=(A@C)@A.conj().T
    return read(rho,H,M)
def read(rho,H,M):
    p=rho.diagonal().real
    assert abs(p.sum()-1)<1e-9 and min(p)>-1e-10
    off=H.copy()
    np.fill_diagonal(off,0)
    vals={k:(p@v).tolist() for k,v in M.items()}
    vals['bond']=np.einsum('ij,ji->',rho,off).real
    assert abs(vals['bond']+vals['detune']+vals['kinetic'])<1e-9
    return vals
def measure(signal,visibility,setting,order):
    # Unnormalized complete four-qubit block, including coherence after tracing the marker.
    rho=np.zeros((16,16),complex)
    rho[0,0],rho[-1,-1],rho[-1,0]=signal[0],signal[1],visibility*signal[2]
    rho[0,-1]=rho[-1,0].conjugate()
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]])
    ops=[]
    for i,j in enumerate(setting):
        op=np.kron(np.kron(np.eye(2**i),X if j=='X' else Y),np.eye(2**(3-i)))
        ops.append([(np.eye(16)+sgn*op)/2 for sgn in [1,-1]])
    accum=[]
    for outcomes in product(range(2),repeat=4):
        R=rho
        for i in order:
            P=ops[i][outcomes[i]]
            R=P@R@P
        accum.append(np.trace(R).real)
    return np.array(accum)
def evaluate(case,rng):
    H,M,S=build(case)
    H=sp.csr_matrix(H).toarray()
    plus=abs(H-np.diag(H.diagonal()))+np.diag(H.diagonal().real)
    e,A=spectral(H)
    h,B=spectral(plus)
    assert max(abs(e-h))<1e-9
    mean=integrate(H,M,e,A)
    times=(2,8,32,128)
    samples={}
    for T in times:
        psi=expm_multiply(-1j*T*sp.csr_matrix(H),np.eye(1,len(S))[0])
        assert max(abs(psi-A@np.exp(-1j*T*e)))<1e-9
        samples[T]=read(np.outer(psi,psi.conj()),H,M)
    avg={T:integrate(H,M,e,A,T) for T in times[1:]}
    ok=M['triple'].astype(bool)
    mask=abs(e[:,None]-h[None,:])<1e-10
    common=np.sum((A[ok]@mask)*B[ok].conj())/2
    p0=integrate(plus,M,h,B)['triple']/2
    p1=mean['triple']/2
    assert abs(p0-p1)<1e-10
    # A conditional third-crossing minus multiplies each fully captured configuration by -1.
    sign=1-2*M['triple']
    rival=sign[:,None]*H*sign[None,:]
    assert np.max(abs(rival@(sign[:,None]*A)-(sign[:,None]*A)*e))<1e-9
    product_sign=np.array([(-1)**i.bit_count() for i in range(16)])
    obs=[]
    for v in (1,.45,0,-1):
        q=[]
        for setting in ('XXXX','XXYY','XYXY','XYYX','YXXX'):
            j=measure((p0,p1,common),v,setting,range(4))
            k=measure((p0,p1,common),v,setting,[2,3,0,1])
            assert max(abs(j-k))<1e-10 and min(j)>-1e-10
            assert abs(j[:8]@product_sign[:8]+j[8:]@product_sign[:8])<1e-10
            q.append(j)
        obs.append(q)
    means=[];counts=[]
    for eta in (1,.85):
        for row in obs:
            means.append([(q@product_sign)*eta**3 for q in row])
            counts.append([])
            for q in row:
                p=q*eta**3
                counts[-1].append(rng.multinomial(c.N,np.r_[np.maximum(p,0),1-p.sum()]).tolist())
    mean['phase']=means
    # Independent permutation, diagonal rephasing and energy-unit change.
    perm=np.r_[0,np.arange(len(S)-1,0,-1)]
    phases=np.exp(.37j*np.arange(len(S)))
    R=H[np.ix_(perm,perm)]*phases[:,None]*phases.conj()[None,:]*2.3
    em,U=spectral(R)
    res=integrate(R,{k:v[perm]*(2.3 if k in ['kinetic','detune'] else 1) for k,v in M.items()},em,U)
    assert abs(res['triple']-mean['triple'])<1e-9
    return dict(states=len(S),edges=int((np.count_nonzero(H)-np.count_nonzero(H.diagonal()))//2),
        gap=min(np.diff(e)),pump=float(sum(abs(A[0])**2)),mean=mean,windows=avg,snapshot=samples,counts=counts)
def neat(x):
    if isinstance(x,dict):return {k:neat(v) for k,v in x.items()}
    if isinstance(x,list):return list(map(neat,x))
    return round(float(x),12) if isinstance(x,(np.floating,float)) else x
if __name__=='__main__':
    rng=np.random.default_rng(9001)
    print(json.dumps(neat([evaluate(case,rng) for case in c.cases]),separators=(',',':')))
