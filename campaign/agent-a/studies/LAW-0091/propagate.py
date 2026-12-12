"""Independent direct propagation of survival amplitudes with flux integration."""
import numpy as np, scipy.sparse as sp, json
from scipy.sparse.linalg import expm_multiply
from graph import build
import cases as c

def flux(H,n,u,order=18,width=2,end=208):
    N=H.shape[0]
    rates=np.r_[np.full(n,.125),np.full(N-n,u)]
    K=-1j*H-sp.diags(rates/2)
    off=H-sp.diags(H.diagonal())
    initial=np.zeros(N,complex);initial[0]=1
    seq=expm_multiply(K,initial,start=0,stop=end,num=end//width+1)
    z,w=np.polynomial.legendre.leggauss(order)
    mass=np.zeros(N)
    work=np.zeros(2)
    ret=0.
    for t,weight in zip(width*(1+z)/2,w*width/2):
        v=expm_multiply(t*K,seq[:-1].T,traceA=t*K.diagonal().sum())
        mass+=weight*np.sum(abs(v)**2,axis=1)*rates
        bond=(v.conj()*(off@v)).real.sum(axis=1)
        work-=weight*np.array([bond[:n]@rates[:n],bond[n:]@rates[n:]])
        current=2*(v[n:].conj()*(H[n:,:n]@v[:n])).imag.sum(axis=0)
        ret+=weight*np.maximum(-current,0).sum()
    tail=np.vdot(seq[-1],seq[-1]).real
    assert abs(sum(mass)+tail-1)<1e-7 and tail<1e-7
    return mass,work,ret,tail
def run(case,u,**kw):
    h,records,keys=build(case)
    # Graph carries the phase in one sector. The other sector is its local gauge transform.
    n=len(h)
    chosen=np.where(records['triple']==1)[0]
    V=sp.eye(n,format='csr')[:,chosen]*.75
    H=sp.bmat([[sp.csr_matrix(h),V],[V.T,sp.diags(h.diagonal()[chosen])]],format='csr')
    mass,work,ret,tail=flux(H,n,u,**kw)
    a=mass[:n].copy();a[chosen]+=mass[n:]
    rec={k:(a@records[k]).tolist() for k in ['first','triple','impulse','kinetic','flight','source','latch','store','reservoir','detune']}
    rec.update(order=(mass[n:]@records['first'][chosen]).tolist(),mark=sum(mass[n:]),
          escape=sum(mass[n:])*(u-.125)/u,bondwork=sum(work),work_bins=work.tolist(),backflow=ret,tail=tail)
    assert abs(rec['kinetic']+rec['detune']-rec['bondwork'])<1e-7
    assert abs(sum(rec[k] for k in ['source','flight','latch','store','reservoir'])-24)<1e-7
    # Extract phase from the three directed detector links rather than the input angle sum.
    link=[]
    for i in range(3):
        start=[1,1,1,0];start[i]=2
        finish=start.copy();finish[i]=3;finish[3]=i+1
        y=h[keys.index(tuple(finish)),keys.index(tuple(start))]
        link.append(y/abs(y))
    amp=rec['mark']*np.prod(link)
    rec['phase']=[amp.real,amp.imag]
    return rec
def tidy(x):
    if isinstance(x,list):return [tidy(v) for v in x]
    if isinstance(x,dict):return {k:tidy(v) for k,v in x.items()}
    return round(float(x),14) if isinstance(x,(np.floating,float)) else x
if __name__=='__main__':
    us=(.125,1.5,18.)
    cal=[]
    for u in us:
        one=flux(sp.csr_matrix([[0.,.75],[.75,0.]]),1,u)[0][1]
        blank=flux(sp.csr_matrix((2,2)),1,u)[0][1]
        cal.append([one,blank])
    rows=[[run(case,u) for u in us] for case in c.cases]
    test=[run(c.cases[1],u,order=20,width=1,end=224) for u in us]
    print(json.dumps(tidy([cal,rows,test]),separators=(',',':')))
