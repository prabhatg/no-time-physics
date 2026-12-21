"""Linear spin-two deformation. Leading logarithmic QED+QCD synthetic test."""
from math import log, exp, pi
import numpy as np
from scipy.integrate import solve_ivp, quad

charges = np.array([0,0,-1,-1,-1,2/3,-1/3,-1/3,2/3,-1/3])
weight = np.array([2,16,1,1,1,3,3,3,3,3])
z80 = np.array([128.,1/.12]) # inverse couplings
def evol(M,lo,hi):
    s=solve_ivp(lambda t,y:(M(t)@y.reshape(M(lo).shape)).ravel(),
                (lo,hi),np.eye(len(M(lo))).ravel(),method='DOP853',
                rtol=2e-13,atol=2e-15)
    assert s.success
    return s.y[:,-1].reshape(M(lo).shape)

def interval(uv,ir,size,z):
    # Build speed generator from one-loop beta functions per downward log scale.
    L=log(uv/ir)
    q=charges[:size]
    w=weight[:size]
    b=np.array([2*(w@q**2)/3, -(11-2*(size-5)/3)/2])/pi
    def coeff(t):
        return 1/(pi*(z+b*t))
    def speed(t):
        a,h=coeff(t)
        P=np.zeros((size,size))
        P[2:,0]=a*4*q[2:]**2/3
        P[0,2:]=a*2*q[2:]**2*w[2:]/3
        P[5:,1]=16*h/9
        P[1,5:]=h/3
        return P-np.diag(P.sum(axis=1))
    # Independent upward generator from splitting kernels, in ln mu.
    f=quad(lambda x:1+(1-x)**2,0,1)[0]
    pair=quad(lambda x:2*x*(x*x+(1-x)**2),0,1)[0]
    assert abs(f-4/3)<1e-13 and abs(pair-2/3)<1e-13
    assert abs(4*f/3-16/9)<1e-13 and abs(pair/2-1/3)<1e-13
    def moments(t):
        a,h=coeff(L-t)
        P=np.zeros((size,size))
        for i in range(2,size):
            P[0,i]=a*q[i]**2*f
            P[i,0]=a*q[i]**2*w[i]*pair
            if i>=5:
                P[1,i]=h*4*f/3
                P[i,1]=h*pair/2
        return P-np.diag(P.sum(axis=0))
    U=evol(speed,0,L)
    V=evol(moments,0,L)
    assert U.min()>=-1e-13 and np.max(abs(U.sum(axis=1)-1))<1e-11
    assert np.max(abs(w@U-w))<1e-11
    assert np.max(abs(U-V.T))<1e-10
    # Fixed RK4 flow without adaptive quadrature.
    def integrate(N):
        H=L/N
        Y=np.eye(size)
        for i in range(N):
            t=i*H
            k1=H*speed(t)@Y
            M=H*speed(t+H/2)
            k2=M@(Y+k1/2)
            k3=M@(Y+k2/2)
            k4=H*speed(t+H)@(Y+k3)
            Y=Y+(k1+2*k2+2*k3+k4)/6
        return Y
    assert np.max(abs(integrate(64)-U))<1e-8
    assert np.max(abs(integrate(128)-U))<1e-8
    logints=np.log((z+b*L)/z)/(pi*b)
    return U,V,z+b*L,logints

def run():
    def emit(label,*xs): print(label,*('%.10f'%x for x in xs))
    L=log(80/2)
    b=2/(3*pi)
    q=np.array([[-2.,2.],[4.,-4.]])/(3*pi)
    F=evol(lambda t:q/(128+b*t),0,L)
    analytic=(128/(128+b*L))**3
    assert abs((F[0,0]-F[1,0])-analytic)<1e-10
    emit('QED only',analytic)
    # Build inverse heavy matching witness at the central switch.
    U=interval(80,4.5,10,z80)[0]
    hidden=np.linalg.solve(U,np.eye(10)[:,-1])
    hidden/=np.max(np.abs(hidden))
    emit('b witness seed',*hidden)
    ratios=[]
    had=np.array([.01,.49,0,0,0,.33,.17,0,0])
    for mb in (3.5,4.5,6.):
        A,X,z,j=interval(80,mb,10,z80)
        B,Y,z,k=interval(mb,2,9,z)
        down=B@A[:-1,:]
        up=X[:,:-1]@Y
        assert np.max(abs(down-up.T))<1e-10
        assert np.max(abs(down@np.ones(10)-1))<1e-11
        Ie,Is=j+k
        ratio=exp(-4*Ie/3)
        ds=exp(-4*Ie/27-16*Is/9)
        ratios.append(ratio)
        for i,l,r in [(2,3,ratio),(6,7,ds)]:
            assert max(abs(down[i]-down[l]-r*(np.eye(10)[i]-np.eye(10)[l])))<1e-10
        em=down[0,0]-down[2,0]
        leak=down[0,1]-down[2,1]
        glu=had@down[:,1]
        check=(up@had)[1]
        assert abs(glu-check)<1e-10
        miss=max(abs(down@hidden))
        emit('switch alpha2 alphaS2',mb,*(1/z))
        emit('logs EM S retention emu ds',Ie,Is,ratio,ds)
        emit('gamma-e from photon gluon',em,leak)
        emit('hadron gluon seed IR UV naive',glu,check,had[1])
        emit('hidden max',miss)
        assert ratio>.98 and .5<ds<.9 and em>.9 and abs(leak)>.001
        assert abs(glu-had[1])>.01
        assert miss<1e-10 if mb==4.5 else miss>.001
    assert max(ratios)-min(ratios)<.001
    print('all gauge-transfer checks passed')

if __name__=='__main__':
    run()
