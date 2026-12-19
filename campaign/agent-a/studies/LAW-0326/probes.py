import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
I=np.eye(2);X=I[::-1];n=np.diag([0.,1.]);z=np.array([1.,0.])
J=.25;g=.04;T=4.
rng=np.random.default_rng(326)
def H(r,t):
    return I+J*X-g/2*(r@r+r@t+t@r)
def amp(M,time):
    return expm(-1j*time*M)@z
def read(r,t):
    M=H(r,t)
    for i,O in enumerate([-g*(r+t),-g*r]):
        def val(u):
            a=amp(M,u)
            return np.vdot(a,O@a).real
        pred=quad(val,0,T,epsabs=1e-13)[0]
        for h in [.1,.01,.001]:
            def branch(s):return amp(H(r+(1-i)*s*I,t+i*s*I),T)
            co=np.vdot(branch(h/2),branch(-h/2))
            meas=np.angle(co)/h
            if h==.001:assert abs(meas-pred)<1e-5
            print('phase',i,h,pred,meas,abs(co))
            if h==.1:
                raw=[]
                for q in [co.real,co.imag]:
                    N=rng.binomial(2**20,.5)
                    assert abs(q)<1+1e-12
                    k=rng.binomial(N,np.clip((1+q)/2,0.,1.))
                    raw.extend([N,k])
                    assert abs(2*k/N-1-q)<5*np.sqrt(max(0,1-q*q)/N)+1e-10
                print('X Y counts',*raw)
                print('phase alias',np.angle(np.exp(1j*(meas*h+2*np.pi)))/h)
        if i==0:clock=pred
    return clock,-pred
series=[]
for c in (0,.5):
    for w in (-1,-.5,0,.5,1):
        r=n+c*J*X;t=w*n;M=H(r,t)
        D=-g*(1+2*w)/2;A=J*(1-g*c*(1+w)/2)
        freq=np.hypot(D/2,A)
        assert np.linalg.norm(M-((1-g*(c*J)**2/2)*I+D*n+A*X))<1e-12
        assert np.allclose(M,H(-r,-t))
        # Basis is |source, flux 0> and |destination, flux 1>.
        flux=n.copy()
        for time in np.arange(161)*.05:
            a=amp(M,time);p=abs(a[1])**2
            assert abs(p-(A*np.sin(freq*time)/freq)**2)<1e-10
            assert abs(np.vdot(a,M@a)-M[0,0])<1e-10
            assert np.linalg.norm((flux-n)@a)<1e-10
            series.append([c,w,time,p,np.vdot(a,J*X@a).real,np.vdot(a,(M-I-J*X)@a).real])
        e,U=np.linalg.eigh(M);b=U[:,0]
        print('case c w p4 fixed energy mean x y',c,w,abs(amp(M,T)[1])**2,e[0],-g*b@(r+t)@b,g*b@r@b)
        x,y=read(r,t)
        print('integrated x y',c,w,x,y)
        if c==0 and w==0:assert x<0<y
        if c==0 and w==-1:assert x==0
series=np.array(series)
assert np.max(abs(series[:161,3]-series[322:483,3]))<1e-12
np.savetxt('exchange.dat',series,fmt='%.14g')
for name,r,t in [('colocated',0*n,0*n),('residual',0*n,n),('hidden',n,0*n)]:
    x,y=read(r,t)
    print(name,'x y visible',x,y,0 if name=='hidden' else abs(amp(H(r,t),T)[1])**2)
# Instantaneous cross term -g n_A n_B can signal to a superposed B.
for a in [0,1]:
    plus=np.ones(2)/np.sqrt(2)
    out=expm(1j*g*a*n)@plus
    print('prepared bit and remote Y',a,2*np.imag(out[0].conjugate()*out[1]))
