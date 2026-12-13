"""Influence phase, on-shell noise and independent compact-delay validation."""
from kernel import *
from scipy.special import spherical_jn
from scipy.stats import irwinhall
from scipy.linalg import eigvalsh
D=4.
signs=np.array([[-1,-1],[-1,1],[1,-1],[1,1]])
def pulse(y,order=0):
    return sum(c*(2*pi*j)**order*cos(2*pi*j*y+order*pi/2) for j,c in enumerate([3,-4,1]))/8
def shape(x):
    # Fourier integral for a unit duration sin^4 envelope, with the midpoint phase removed
    u=x/(2*pi)
    return (3*sinc(x/2)+2*(sinc(pi*(u-1))+sinc(pi*(u+1)))+.5*(sinc(pi*(u-2))+sinc(pi*(u+2))))/8
def direct(T,n=32,dist=D):
    # Exact polynomial convolution weights from 12 bounded longitudinal smearings.
    x,w=rule(n);r=dist+np.r_[x-1,x+1];weight=np.r_[w*(1+x),w*(1-x)]
    y,b=rule(8)
    z=np.hstack([(y+1)/2+i for i in range(12)])
    wt=np.tile(b/2,12)*irwinhall(12).pdf(z)
    assert abs(wt.sum()-1)<1e-12
    u=(r[:,None]+.12*(z-6))/T
    if u.min()>=1:return 0.
    # C(delay) = integral f(t)f(t-delay) dt. The spatial phase derivative terms give
    # 24 C/r^5 - 24 C'/r^4 + 8 C''/r^3. Shift the integration variable to start at 0.
    L=np.maximum(0.,1-u)
    J=np.zeros_like(u)
    for p0,b0 in zip(*rule(24)):
        t=(p0+1)/2*L
        J+=b0/2*L*pulse(t)*(24*T*pulse(u+t)/r[:,None]**5-24*pulse(u+t,1)/r[:,None]**4+8*pulse(u+t,2)/T/r[:,None]**3)
    return m*m*A*A/h*(weight@J@wt)
def spec(w,dist=D):
    # self integral over axial separation with kernel 8*j2(x)/x², use exact zero limit.
    x,b=rule(80)
    y=w[:,None]*(x+1)
    selfC=smear(w)**2*((8*spherical_jn(2,y)/y**2)@(2*b*(1-x)))
    R=dist+np.r_[x-1,x+1];W=np.r_[b*(1+x),b*(1-x)]
    s=w[:,None]*R
    cross=((24-24j*s-8*s*s)*exp(1j*s)/R**5)@W*smear(w)**2
    return w**5*selfC,cross
def thermal(w,temp):
    return 1 if not temp else 1/np.tanh(w/(2*temp))
def integrals(T,ref=1,dist=D):
    cutoff=min(192.,1200/T)*(1 if ref<=2 else 1.5)
    step=min(.12,2*pi/(T*24))/ref
    w,d=grid(cutoff,step)
    weight=d*(m*A*T*shape(T*w))**2/pi
    a,c=spec(w,dist)
    assert np.min(a-abs(c.imag))>-1e-9
    theta=weight@c.real/h
    noise=np.array([[(weight*thermal(w,t))@v/h for v in (a,c.imag)] for t in (0.,.1)])
    emitted=weight@(w*a);mutual=weight@(w*c.imag)
    return theta,noise,emitted,mutual,len(w)
def state(d,c,theta,tag=1.):
    s=signs
    f=(s[:,0]*s[:,1])
    z=s[:,None,:]-s[None,:,:]
    norm=np.einsum('ijk,kl,ijl->ij',z,np.array([[d,c],[c,d]]),z)
    rho=.25*exp(-.5*norm+1j*theta*(f[:,None]-f[None,:]))*tag**(abs(z).sum(2)/2)
    assert abs(np.trace(rho)-1)<1e-12 and min(eigvalsh(rho))>-1e-9
    pt=np.linalg.eigvalsh(rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))
    # determinant test of the odd Bell block. Positive means entangled.
    aa,bb=tag**2*exp(-4*np.maximum([d+c,d-c],0))
    t=tag*exp(-2*d)
    witness=4*t*t*sin(2*theta)**2-(1-aa)*(1-bb)
    if abs(witness)>1e-9:assert (witness>0)==(pt[0]<0)
    return pt[0],witness,2*abs(rho[0,2]+rho[1,3])
def work(T):
    u=np.linspace(0,1,32769)
    ME=2*m
    f=A*pulse(u);v=A*pulse(u,1)/T
    force=ME*(A*pulse(u,2)/T**2+om**2*f)
    motion=.5*ME*(om**2*f*f+v*v)
    freqs=np.array([.4,.6,2.])
    # Leakage oscillator forced by -sqrt(M_E)*.001 times coordinate acceleration.
    g=.001*sqrt(ME)
    ph=shape(freqs*T)
    stored=.5*(g*freqs**2*T*A*ph)**2
    from scipy.integrate import cumulative_trapezoid
    amp=cumulative_trapezoid((-g*A/T*pulse(u,2))[:,None]*exp(1j*T*u[:,None]*freqs),u,axis=0,initial=0.)
    peak=np.max(.5*(abs(amp)**2).sum(axis=1))
    return max(motion),max(abs(force)),stored,peak
def run():
    f,w=table('phase','D T ref samples theta timePhase static noise crossNoise radiation mutual maxMotion maxForce leakPeak actuator reaction trigger')
    g,v=table('records','D T ref model thermal theta diag cross minPT witness visibility')
    for dist in [4.,5.]:
        for T in [1.,4.,16.,64.,256.]:
            direct0=direct(T,64,dist)
            E0,F,stored,peak=work(T)
            instant=static(dist)[0]*T*35/128*(A*m)**2/h
            for ref in [1,2,3]:
                theta,noise,E,C,N=integrals(T,ref,dist)
                w(dist,T,ref,N,theta,direct0,instant,*noise[0],E,C,E0,F,peak,*stored)
                for temp,(d,c) in zip([0.,.1],noise):
                    freq=np.array([.4,.6,2.])
                    extra=(stored*thermal(freq,temp)/freq).sum()/h
                    for name,th,leak,tag in [('vacuumPorts',theta,0.,1.),('workStores',theta,extra,1.),('faintTag',theta,0.,.99),('exactTag',theta,0.,0.),('reversed',-theta,0.,1.),('noiseOnly',0.,0.,1.),('instant',instant,0.,1.),('originalUnits',theta,0.,1.),('off',0.,0.,1.)]:
                        fac=h/.0001 if name=='originalUnits' else 0. if name=='off' else 1.
                        res=state((d+leak)*fac,(-c if name=='reversed' else c)*fac,th*fac,tag)
                        v(dist,T,ref,name,temp,th*fac,(d+leak)*fac,(-c if name=='reversed' else c)*fac,*res)
                        if ref==3 and dist==4 and name=='vacuumPorts' and temp==0:print(T,theta,direct0,theta-direct0,instant,d,c,res[0],state(d+extra,c,theta)[0],E0)
    f.close();g.close()
if __name__=='__main__':run()
