"""Direct homogeneous and tangent evolution from the spinodal. Radiation, a_s=1."""
from history import *
def run(H,M,rtol):
    k=np.linspace(.08,.98,M)
    f=sqrt(xs)
    u=-H/f
    w=sqrt(5/6)
    slow=k*k/np.sqrt(k*k+2*w*w+np.sqrt(4*w**4+4*w*w*k*k))
    T=1j*f*w*slow/k**2
    R=(f+1j*slow*T/w)/2
    z=np.r_[f,u,R,T,(u/f-1j*slow)*R,(u/f-1j*slow)*T]
    def back(t,y):
        a=sqrt(1+2*H*t)
        f=y[0].real
        return a,f,y[1].real,ns/(a**3*f*f)
    def delta(t,y):
        a,f,u,w=back(t,y)
        r,b,v,d=y[2:].reshape(4,-1)
        return abs(2*r/f+(d-u*b/f)/(w*f))
    small=abs(delta(0,z)-1)
    assert small.max()<1e-12
    def fun(t,y):
        a,f,u,w=back(t,y)
        friction=3*H/a**2
        W,B,*_=state(f*f)
        M=W-w*w
        K=(k/a)**2+M
        r,b,v,d=y[2:].reshape(4,-1)
        s=-2*w*u/f
        return np.concatenate(([u,-friction*u-M*f],v,d,
            -friction*v+2*w*d+s*b-(K-B)*r,
            -friction*d-2*w*v-s*r-K*b))
    def event(t,y):return delta(t,y).max()-1.e5
    event.terminal=True
    sol=solve_ivp(fun,(0,.5/H),z,events=event,method='DOP853',rtol=rtol,atol=rtol/10)
    assert sol.success and sol.t_events[0].size==1
    t=sol.t[-1]
    a,f,u,w=back(t,sol.y[:,-1])
    y=delta(t,sol.y[:,-1])
    j=y.argmax()
    assert 0<j<M-1
    L,C,R=np.log(y[j-1:j+2])
    kp=k[j]+(k[1]-k[0])*.5*(R-L)/(2*C-R-L)
    r=kp/(a*band(f*f)[0])
    Q=ns*(2*pi/kp)**3
    return np.array([H,t,f*f,kp,r,Q])
if __name__=='__main__':
    out('H_s/mu, mu t, x, k_com, physical k/k_inst, charge proxy')
    for h in [.003,.001,.00025]:
        a=run(h,151,1e-8)
        b=run(h,301,1e-10)
        out(*a)
        out(*b)
        assert np.allclose(a,b,rtol=.004)
