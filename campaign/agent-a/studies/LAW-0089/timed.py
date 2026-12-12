"""Independent time propagation. Density matrices include the unlaunched population.
Integrate detector histories at quadrature nodes with matrix exponential steps."""
import numpy as np, json
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
import cases as c

def grid(fine):
    x,w=leggauss(16 if fine else 10)
    for lo,hi,h in [(0,4,.25),(4,32,.5),(32,480 if fine else 384,1.)]:
        if fine:h/=2
        N=round((hi-lo)/h)
        yield N,h,h*(1+x)/2,np.tile(w*h/2,N)

def propagate(B,fine):
    base=np.zeros(18,complex)
    base[16]=1
    chunks=[]
    for N,h,nodes,_ in grid(fine):
        step=expm(h*B)
        starts=np.empty((N,18),complex)
        for i in range(N):
            starts[i]=base
            base=step@base
        obs=np.array([expm(t*B) for t in nodes])
        chunks.append((starts@obs.reshape(-1,18).T).reshape(-1,18))
    return np.vstack(chunks),base

def device(i,case,fine,gauge=False,straight=False,null=False):
    g,orient,beta,fast=case
    q=c.q[i]; M=c.mass[i]
    # S U D L
    mom=np.array([0,orient,1,-orient])*q
    recoil=mom**2/(2*M)+mom**2/(4*M)
    link=c.geometry[g]
    a,d,l,r=np.array(link[2:])*c.hopping[i]
    pump=fast*c.launch[i]
    pick=c.capture[i]
    eta=c.loss[i]
    weights=np.concatenate([e[3] for e in grid(fine)])
    phase=np.angle(np.exp(1j*np.array([.5,-.3,.27,.94]))) if gauge else np.zeros(4)
    Q=np.diag(np.exp(1j*phase))
    hit=np.zeros((len(weights),2),complex)
    acc=np.zeros_like(hit)
    integral=np.zeros(2,complex)
    loss=np.zeros(4);energy=np.zeros(5)
    residual=0
    for m in (-1,1):
        blocks=[]
        for arm in [0,1]:
            angle=beta*m+arm*q*orient*link[1]*(0 if null else c.angle)
            e=d*(np.cos(angle)+1j*np.sin(angle))
            L,R=(0.,0.) if straight else (l,r)
            A=np.array([[0,a,0,L],[a,.17+.41*g,e.conjugate(),0],[0,e,0,R],[L,0,R,-.31+.27*g]],complex)
            H=Q@(A+np.diag(recoil))@Q.conj().T
            K=-1j*H-.5*np.diag([eta,eta,eta+pick,eta])
            blocks.append((K,H))
        for u,v in [(0,0),(1,1),(1,0)]:
            ku,H=blocks[u];kv=blocks[v][0]
            B=np.zeros((18,18),complex)
            B[:16,:16]=np.kron(ku,np.eye(4))+np.kron(np.eye(4),kv.conj())
            B[16,16]=-pump;B[0,16]=pump
            B[17,10]=pick
            track,end=propagate(B,fine)
            rho=track[:,:16].reshape(-1,4,4)
            signed=u!=v
            k=int(signed)
            f=.5 if signed else .25
            hit[:,k]+=f*pick*track[:,10]
            acc[:,k]+=f*track[:,17]
            integral[k]+=f*end[17]
            if signed:continue
            residual+=f*(end[16]+np.trace(end[:16].reshape(4,4))).real
            # Time integral of diagonal population and symmetrized local energy flux
            R=(weights@track[:,:16]).reshape(4,4)
            loss+=f*eta*R.diagonal().real
            sym=((H@R+R@H)/2).diagonal().real
            energy[:4]+=f*eta*sym
            energy[4]+=f*pick*sym[2]
    h=integral[0].real
    F=integral[1]
    total=loss.copy();total[2]+=h
    assert abs(h+loss.sum()+residual-1)<1e-7 and abs(residual)<1e-7
    assert abs(energy.sum())<1e-7
    out=dict(hit=h,F=[F.real,F.imag],loss=loss.tolist(),impulse=total@mom,kinetic=total@recoil,
             store=4*q*h,heat=8*q-4*q*h-total@recoil,work_deficit=energy.tolist(),
             onsite=float(np.real(H.diagonal()@total)),ports=[(h+t)/2 for t in [F.real,-F.imag,-F.real,F.imag]])
    return out,hit,integral,residual,acc

def run(case,fine,gauge=False,straight=False,null=False,order=(0,1,2)):
    states={i:device(i,case,fine,gauge,straight,null) for i in order}
    w=np.concatenate([e[3] for e in grid(fine)])
    rows=[]
    for i in range(3):
        row,hit,integ,res,acc=states[i]
        j,k=[states[(i+off)%3] for off in [1,2]]
        first=w@(hit[:,0]*(1-j[4][:,0])*(1-k[4][:,0]))
        z=w@(hit[:,1]*(j[2][1]-j[4][:,1])*(k[2][1]-k[4][:,1]))
        row.update(first=first.real,ordered=[z.real,z.imag],residual=res)
        rows.append(row)
    assert abs(sum(r['first'] for r in rows)+np.prod([1-r['hit'] for r in rows])-1)<1e-7
    assert abs(sum(complex(*r['ordered']) for r in rows)-np.prod([complex(*r['F']) for r in rows]))<1e-7
    return rows
def error(x,y,keys=None):
    if keys is None:keys=[k for k in x[0] if k!='residual']
    return max(float(np.linalg.norm(np.subtract(r[k],s[k]))) for r,s in zip(x,y) for k in keys)
def tidy(x):
    if isinstance(x,dict):return {k:tidy(v) for k,v in x.items()}
    if isinstance(x,list):return list(map(tidy,x))
    return round(float(x),12) if isinstance(x,(float,np.floating)) else x
if __name__=='__main__':
    output=[]
    for case in c.fixtures:
        coarse=run(case,False)
        tight=run(case,True)
        output.append(dict(rows=tight,refinement=error(coarse,tight)))
    print(json.dumps(tidy(output),separators=(',',':')))
