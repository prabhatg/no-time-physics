"""Passive delayed impedance with explicit propagation and terminal field reconstruction."""
from source import *
from scipy.fft import rfft,irfft,next_fast_len
from scipy.signal import correlate
ext=np.longdouble
def coupling(name,q,chi,N,n):
    # Each sampled direction has two propagation directions. Half of the squared profile per copy.
    V=sky(n)
    e,w,d=arms(name);mu,pol=project(e,V)
    polar=sqrt(V[-1][:,None]*np.array([1-q,1-q,q])/2)
    K=rho*(chi/kap)**2
    b=np.zeros((len(mu),3,2*N+1))
    # Exact mass of the projection on each linear interpolation hat.
    for i,s in enumerate((mu.T)):
        extent=np.abs(s[:,None])
        nodes=np.arange(1,N+1)/N
        x=np.minimum(nodes/np.maximum(extent,1e-30),1)
        x=np.column_stack((np.zeros(len(mu)),x))
        mass=np.diff(sin(kap*x),axis=1)
        first=extent*np.diff(x*sin(kap*x)+cos(kap*x)/kap,axis=1)
        frac=N*first-np.arange(N)*mass
        z=np.zeros((len(mu),N+1))
        z[:,:-1]+=mass-frac;z[:,1:]+=frac
        assert abs(z.sum(1)-1).max()<1e-12
        both=np.column_stack((z[:,1:][:,::-1]/2,z[:,0],z[:,1:]/2))
        b+=(-2*K*d[i]*w[i])*(pol[:,:,i]*polar)[:,:,None]*both[:,None,:]
    return b.reshape(-1,2*N+1)
def experiment(name,q,N,n=8,chi=.4):
    e,w,d=arms(name)
    M=ext(rho*(w@d**2));K=M*ext(chi)**2
    dt=ext(1)/N;cut=2*N
    b=coupling(name,q,chi,N,n)
    gram=b.T@b
    # Incoming waves are past emissions from other ports on the same line.
    coeff=np.array([np.trace(gram,j) for j in range(cut+1)],dtype=ext)
    C=2*coeff[0];lag=4*coeff[1:]
    length=int(np.ceil(6*pi*N/chi))
    v=np.zeros(length+cut,dtype=ext)
    x=ext(A);speed=ext(0);initial=K*x*x/2
    work=ext(0);resid=ext(0);snap=[]
    for k in range(length):
        incoming=lag@v[k:k+cut][::-1]
        mid=(2*M*speed-dt*(K*x+incoming))/(2*M+dt*C+dt*dt*K/2)
        v[k+cut]=mid
        x+=dt*mid;speed=2*mid-speed
        work+=dt*mid*(incoming+C*mid)
        mech=(M*speed*speed+K*x*x)/2
        resid=max(resid,abs(mech-initial+work))
        if (k+1)%(N//2)==0 or k+1==length:
            snap.append((k+1,float(x),float(speed),float(mech-initial),float(work)))
    vel=np.array(v[cut:],float)
    # Both terminal transmissions as separate causal convolutions.
    def boundary(src):
        size=next_fast_len(length+cut)
        out=irfft(rfft(src,size)*rfft(vel,size)[None,:],size)[:,:length]
        return np.cumsum((out*out).sum(axis=0))/N
    left=boundary(b);right=boundary(b[:,::-1]);flux=left+right
    # Independent field reconstruction on every internal bond at each saved step.
    history=np.lib.stride_tricks.sliding_window_view(np.asarray(v,float),cut+1)
    ortho=np.linalg.qr(b,mode='r')
    ledger=[]
    for j,y,s,de,z in snap:
        u=history[j-1,::-1]
        back=u[np.maximum(0,np.arange(cut+1)[:,None]-np.arange(cut+1))]
        field=ortho@np.triu(back.T)
        stored=2*(field[:,:-1]**2).sum()/N
        ledger.append((j/N,y,s,de,z,flux[j-1],stored,z-flux[j-1]-stored))
    T,B,_=response(name,chi,64)
    exact=(2*rho*(chi/kap)**2*A)**2*chi**2/2*((1-q)*T+q*B)
    gain=b@exp(1j*chi*np.arange(-N,N+1)/N)
    steady=(A*chi)**2*np.vdot(gain,gain).real
    # Include the reactive, finite-flight energy before the cuts.
    waveerr=max(abs(z[-1]) for z in ledger)
    err=max(abs(z[3]+z[5]+z[6]) for z in ledger)
    assert max(resid,err)<min(1e-24,initial*1e-6)
    assert waveerr/max(float(work),1e-40)<1e-6
    # Independent impulse response at zero and nonzero offset.
    assert abs(left[-1]-right[-1])<1e-12*flux[-1]
    if name=='shear' and N==64:assert abs(steady/exact-1)<.01
    return [n,N,length,len(b),float(initial),float(work),flux[-1],ledger[-1][6],float(resid),waveerr,err,exact,steady,steady/exact-1,flux[-1]/(length/N*exact),float(work/initial)],ledger
def run():
    f,w=table('feedback','case q polar inverseStep updates lines initialWork fieldWork escaped inside mechResidual waveResidual totalResidual continuum steady relativeError transientRatio missingFraction')
    g,u=table('evolution','case q time Q speed mechanicalChange fieldWork escaped inside difference')
    for name in ['shear','three']:
        for q in (0.,1e-5):
            for N in (16,32,64):
                out,rows=experiment(name,q,N)
                w(name,q,*out)
                print(name,q,N,'power error, transient ratio',out[-3:-1],'balance',out[8:11])
                if N==64:
                    for row in rows:u(name,q,*row)
    f.close();g.close()
if __name__=='__main__':run()
