"""Linear field checks and conditional forecasts. Natural units per cell and tick."""
import numpy as np
from scipy.special import ndtr
from math import sqrt, pi, sin, asin, cos, log
alpha=1-1/sqrt(2)
def trajectory(K):
    h=np.zeros(66)
    E=[]
    w=0.
    for n in range(1,65):
        F=[1,0,-1,0][n%4]
        h[n+1]=(2-K)*h[n]-h[n-1]+F
        w+=F*(h[n+1]-h[n-1])/2
        E.append(((h[n+1]-h[n])**2+K*h[n+1]*h[n])/2)
        assert abs(E[-1]-w)<1e-9
    return h,np.array(E)
def mode(X,a=alpha,b=0):
    return 4*X*(1-a*X+b*X*(X-1))**2
def run():
    rng=np.random.default_rng(448)
    err=0
    g=np.diag([-1.,1,1,1])
    for _ in range(256):
        k=rng.uniform(-pi,pi,3)
        q=2*np.sin(k/2)
        f=1-alpha*(q@q)/4
        Q=q*f
        w=np.linalg.norm(Q)
        N=Q/w
        P=np.eye(3)-np.outer(N,N)
        def source():
            S=rng.normal(size=(3,3))
            S=S+S.T
            J=S@q/w
            T=np.zeros((4,4))
            T[1:,1:]=S
            T[0,1:]=T[1:,0]=J*f
            T[0,0]=q@J*f*f/w
            assert np.max(abs(np.r_[-w,Q]@T))<1e-10
            return T,P@S@P-P*np.trace(P@S)/2
        A,B=source()
        C,D=source()
        val=2*np.trace(g@A@g@C)-np.trace(g@A)*np.trace(g@C)
        err=max(err,abs(val-2*np.trace(B@D)))
        L=np.outer(np.r_[1,N],np.r_[1,N])
        assert abs(np.trace(g@L@g@A))<1e-10
    assert err<1e-9
    print('256 null pairs including longitudinal controls pass 1e-9')
    for name,a,b in [('primary',alpha,0),('detuned',1/6,0),('matched',alpha,.02)]:
        K=mode(1,a,b)
        h,E=trajectory(K)
        if name=='primary':
            assert abs(h[65]-32)<1e-10 and abs(E[-1]-512)<1e-9
        if name=='detuned':
            assert abs(h[65]/32)<.125
        print(name,'K %.8f score %.8f work %.7f second_omega %.8f'%(
            K,h[65]/32,E[-1],2*asin(sqrt(mode(2,a,b))/2)))
    print('CFL peak %.8f'%(4/(27*alpha)))
    for k in [.1,.01,.001]:
        r=sin(k/2)**2
        # independently bracket oblique resonance in transverse r_y
        lo,hi=0.,r
        for _ in range(60):
            y=(lo+hi)/2
            if mode(r+y)>4*r: hi=y
            else: lo=y
        angle2=y/(r+y)
        assert abs(2*asin(sqrt(y))/k**2-sqrt(alpha/2))<.002
        print('kx %.3g ky/kx² %.8f TT_residue %.6e'%(k,2*asin(sqrt(y))/k**2,angle2**2))
    # Staggered half step, aliases in one source decomposition
    for k in [.2,pi/2,pi]:
        for l in [0,1]:
            w=4*sin((k+2*pi*l)/4)
            J=(-1)**l*cos((k+2*pi*l)/4)
            q=2*sin(k/2)
            assert abs(w*J-q)<1e-12
            assert abs(w*J**2-q*J)<1e-12
    print('half-step 6 branch identities OK')
    for s in [0,1e-5,.5]:
        z=(-s-2.1e-5)/2.3e-5
        print('Cassini s %.7g z %.6f logL/L0 %.7g'%(s,z,((2.1e-5/2.3e-5)**2-z*z)/2))
    print('binary GR reference z %.5f'%((1-.999963)/.000063))
    for n4 in [1,1/3]:
        C=alpha/4+(n4-1)/24
        print('n4 %.6f phase_coeff %.8f speed_defect %.6g'%(
            n4,C,3*C*(2*pi*100*sqrt(4*pi)*1.616255e-35/299792458)**2))
    sd=.25/sqrt(16)
    print('size upper %.6g power lower %.8f Fisher %.0f worst logLR at primary mean %.3f'%(
        ndtr(-(.5-.05-.125)/sd),ndtr((1-.05-.5)/sd)-.002,1/sd**2,(1-.05-.125-.05)**2/(2*sd**2)))
if __name__=='__main__':
    run()
