from common import *
from scipy.special import jv
D=16
k0=pi/2+pi/64
J=h*D/(2*leg*sin(k0))
g=.2
def packet(sig,n):
    y=((np.arange(n)+.5)/n-.5)*16
    w=exp(-y*y/2);w/=sum(w)
    return (k0+sig*y)[:,None],w
def port(x,k,walk):
    a1=g*angle(x)/angle(.02)
    a2=-angle(.02)*m/g
    f=1 if walk else sin(k0)/sin(k)
    ta=1/(1+1j*a1*f);tb=1/(1+1j*a2*f)
    return ta+0*k,tb+0*k
def result(x,k,walk=False):
    ta,tb=port(x,k,walk)
    ra,rb=ta-1,tb-1
    z=exp(2j*k*D)
    r=ra*rb*z
    T=ta*tb/(1-r);R=ra+ta**2*rb*z/(1-r)
    # Compare single-center phase references at k0, constant across bandwidth.
    ua,ub=port(x,k0,False)
    cal=np.exp(-1j*(np.angle(ua)+np.angle(ub)))
    assert abs(abs(T)**2+abs(R)**2-1).max()<1e-12
    return T*cal,R*cal,cal,r,ta,tb
def independent():
    err=0.
    for k in (k0,k0-.08,k0+.17):
        for x in (-.02,0,.02):
            # Boundary outgoing unit wave. Backwards recurrence through both sites.
            T,R,c,_,ta,tb=result(x,k)
            y=exp(1j*k*(D+1));v=exp(1j*k*D)
            for j in range(D,-1,-1):
                V=2*sin(k0)*(g*angle(x)/angle(.02) if j==0 else -angle(.02)*m/g if j==D else 0)
                y,v=v,(2*cos(k)+V)*v-y
            inc=(y*exp(1j*k)-v)/(2j*sin(k))
            err=max(err,max(abs(T-c/inc)),max(abs(R-c*(y/inc-1))))
    print('recurrence',err)
    assert err<1e-11
def run():
    f,w=table('scatter','model x width samples Re Im idealRe error transmitted focus conditionalMinus conditionalPlus phasePlus pathNorm energyError')
    l,u=table('ports','x m singleA singleB trans reflect mixed target unconditionalRe unconditionalIm')
    for sig in (0.,1/64,1/16):
        for n in ([1] if sig==0 else [512,1024,2048]):
            k,weights=packet(sig,n)
            for x in (.02,-.02,0.):
                goal=exp(1j*angle(x)*m)
                for kind in ['chain','walk','marked']:
                    walk=kind=='walk'
                    T,R,c,r,ta,tb=result(x,k,walk)
                    T0,R0,c0,*_=result(0.,k,walk)
                    F=lambda X:abs(X@p)**2
                    if kind=='marked':
                        # Prompt reflection, then right and left outputs at every traversal.
                        # At x=0 the reference can only exit on its first pass each way.
                        left=ta**2*(tb-1)*exp(2j*k*D)*c
                        right=ta*tb*c
                        z=right*T0.conj()+left*R0.conj()
                        reflect=abs(ta-1)**2+abs(left)**2/(1-abs(r)**2)
                        tc=abs(right)**2/(1-abs(r)**2)
                        foc=F((ta-1)*c)
                        for j in range(22):
                            foc+=F(left)+F(right)
                            left*=r;right*=r
                        assert abs(r).max()**44<1e-10
                    else:
                        z=T*T0.conj()+R*R0.conj()
                        tc=abs(T)**2;reflect=abs(R)**2
                        foc=F(T)+F(R)
                    C=weights@z
                    V=C@p;expected=goal@p
                    ce=abs(C-goal)
                    energy=J*(3-2*cos(k)) if not walk else h*k*D/leg
                    norm=tc+reflect
                    assert abs(norm-1).max()<1e-11
                    err=weights@((energy*(norm-1))@p)
                    ph=np.angle(1/(1-r[:,65]))
                    w(kind,x,sig,n,V.real,V.imag,expected.real,abs(V-expected),weights@(tc@p),weights@foc,ce[63],ce[65],weights@ph,abs(norm-1).max(),err)
                    if n==2048 and sig==1/64 and x==.02:print(kind,V,expected,weights@(tc@p),weights@foc,ce[65])
                    if n==1 and kind=='chain':
                        for i in range(len(m)):
                            u(x,m[i],abs(ta[0,0])**2,abs(tb[0,i])**2,tc[0,i],reflect[0,i],np.angle(T[0,i]),angle(x)*m[i],C[i].real,C[i].imag)
    f.close();l.close()
def full():
    f,w=table('ladders','width samples jointFidelity meanTransmission focusB error')
    # Amplitudes with the same on-site potentials as the probe, streamed across A.
    for sig in [1/64,1/16]:
        for n in (512,1024):
            k,y=packet(sig,n)
            a=b=0j;tr=focus=err=0
            for x,prob in zip(delta[0]*m,p):
                t,r,*_=result(x,k)
                e=exp(-1j*angle(x)*m)
                a+=prob*(t@(p*e));b+=prob*(r@(p*e))
                tr+=prob*(y@(abs(t)**2@p))
                focus+=prob*(y@(abs(t@p)**2+abs(r@p)**2))
                err=max(err,abs(abs(t)**2+abs(r)**2-1).max())
            w(sig,n,y@(abs(a)**2+abs(b)**2),tr,focus,err)
    f.close()
def travel():
    f,w=table('travel','fraction t siteProbability beyondOrAt walkReach walkAt bound')
    # Infinite clean chain impulse response. The walk uses one unit shift per step.
    for j in range(33):
        t=leg*j/16;z=2*J*t/h
        w(j/16,t,jv(D,z)**2,sum(jv(np.arange(D,200),z)**2),int(j>=D),int(j==D),min(1.,(z/2)**(2*D)/math.factorial(D)**2))
    f.close()
    print('J, energy, potential extrema',J,J*(3-2*cos(k0)),2*J*sin(k0)*np.array([g,64*angle(.02)/g]))
    print('width arrival rms',*[leg/(2*D*s) for s in [1/64,1/16]])
if __name__=='__main__':independent();run();full();travel()
