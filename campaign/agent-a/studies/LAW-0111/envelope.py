"""Smooth local pulse. Apply each frozen midpoint exactly in a real gauge."""
import pulse
from pulse import *
square=pulse.analyze
def shaped(site,setting,dt,bands,filtered=False):
    if not steps:return square(site,setting,dt,bands)
    X,H=orbital(site,bands)
    a=([pi/2,pi/2] if site==0 else np.arccos([1/sqrt(3),-1/sqrt(3)]))[setting]/2
    phi=-pi/2 if site==0 and setting==1 else 0.
    S=np.eye(9,k=-1)
    L=np.kron(X,S+S.T)
    ids=np.r_[0:9,9*bands:9*bands+9]
    sign=np.repeat([1.,-1.],9*bands)
    avg=np.zeros((3,18,18),complex)
    phase=(1j*np.exp(-1j*phi))**(ids%9)
    for rate,p in zip([.99,1.,1.01],[.25,.5,.25]):
        U=np.eye(len(H))[:,ids]*phase.conj()
        profile=2*np.sin(pi*(np.arange(steps)+.5)/steps)**2
        assert abs(profile.mean()-1)<1e-12
        for y in profile:
            E,V=eigh(np.diag(H*dt/h)+rate*a*y*L,driver='evd')
            U=V@(np.exp(-1j*E[:,None]/steps)*(V.T@U))
        avg[0]+=p*(U.conj().T*sign)@U
        avg[1]+=p*(np.eye(18)-U[ids].conj().T@U[ids])
        avg[2]+=p*((U.conj().T*H)@U-np.diag(H[ids]))
    return avg
def work(job):
    global steps
    steps,dt,bands=job
    pulse.analyze=shaped
    return [[steps,*row] for row in trial((bands,dt,False))]
if __name__=='__main__':
    pulse.states=input_state()
    jobs=[(0,5.2,8)]+[(n,t,m) for n in (64,128,256) for t in (4,5.2,8,16) for m in ([8,16] if t==5.2 else [8])]
    out,put=table('envelope','steps '+open('pulse.csv').readline().strip().replace(',',' '))
    with Pool(5) as pool:
        for rows in pool.imap(work,jobs):
            for row in rows:put(row)
            print(*rows[0][:3],rows[0][9],rows[1][9],'max leak',max(rows[0][10:14]),flush=True)
    out.close()
