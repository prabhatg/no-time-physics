from analysis import *
from scipy.fft import ifft
import importlib.util
def loopfile():
    p=Path(__file__).resolve().parents[1]/'seed'/'loops.py'
    spec=importlib.util.spec_from_file_location('vertex',p)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod
m=9059.32;G=1555848.307
H=(m/G)**4/.5
L0=1100/m
pi=np.pi
def signals(y,L,dt):
    n=y.shape[-1]
    k=2*pi*np.fft.fftfreq(n,L/n)
    f,g,h=np.ix_(k,k,k)
    k2=f*f+g*g+h*h
    idx=k2<4**2
    out=np.empty((5,len(y)-1,idx.sum()),complex)
    check=[]
    for j,(x,b,p,q) in enumerate(y[:-1]):
        z=x+1j*b;r=abs(z);ang=np.angle(z)
        check.append([r.min(),abs(ang).max()])
        for a,x in enumerate([np.log(r),ang,x-1,b,r*r-1]):out[a,j]=fft(x)[idx]
    print('n dt rmin maxphase',n,dt,'%.7g'%min(i[0] for i in check),'%.7g'%max(i[1] for i in check))
    return out,k2[idx]
def score(out,k2,dt,edge,cut,thin=1):
    T=dt*out.shape[1];t=np.arange(out.shape[1])*dt
    w=np.sin(.5*pi*np.minimum(1,np.minimum(t,T-t)/edge))**2
    om=2*pi*np.fft.fftfreq(len(t[::thin]),dt*thin)
    mask=(om>0)&(om<cut)
    o=om[mask,None]
    S=o**2-k2
    timelike=S>0
    Q=S[timelike];E=np.broadcast_to(o,S.shape)[timelike]
    def project(i):
        spec=ifft(out[i,::thin]*w[::thin,None],axis=0)[mask]
        return spec[timelike]
    r,a=project(0),project(1)
    R,A=loopfile().coefficients(Q)
    W=H*T*E
    for cutoff in ([1.6,2.5,4.] if cut==4 else [cut]):
        msk=(E<cutoff)
        weight=W*msk*Q**2/(32*pi)
        print('window_dt_edge_cut',dt*thin,edge,cutoff)
        for i,(tag,d) in enumerate([('Y',1),('weak',3),('color',8)]):
            x=R[i]*r;b=A[i]*a
            total=d*weight*(abs(x)**2+abs(b)**2)
            circ=d*weight*2*(x*b.conj()).imag
            print(tag,*['%.8g'%v for v in [total.sum(),(d*weight*abs(x)**2).sum(),(d*weight*abs(b)**2).sum(),circ.sum()/total.sum(),(circ*2/E).sum()/total.sum(),(total*E).sum()/total.sum()]])
    v=np.sqrt(np.maximum(1-4*L0**2/Q,0))
    L=2*L0**2*np.sum(W*Q*v*(v*v*abs(project(2))**2+abs(project(3))**2))/(4*pi)
    B=4*L0**4*np.sum(W*v*abs(project(4))**2)/(8*pi)
    print('DiracL complexPartners','%.8g'%L,'%.8g'%B)
def analyze(y,L):
    out,k2=signals(y,L,.5)
    score(out,k2,.5,20,4)
    score(out,k2,.5,40,2.5)
    score(out,k2,.5,20,2.5,2)
if __name__=='__main__':
    tag=sys.argv[1];n,L,*_=cases[tag]
    src=Path(sys.argv[2]) if len(sys.argv)>2 else root
    analyze(np.memmap(src/tag,mode='r',dtype='float64').reshape(-1,4,n,n,n),L)
