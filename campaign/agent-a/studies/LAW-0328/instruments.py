from flux import *
from scipy.integrate import quad

def test():
    om=.12
    y=2*pi*np.arange(2048)/2048
    p,r=backwards(om,y)
    t=np.roll(r,len(r)//2)
    D=np.mean(der(np.log(r))**2);A=np.mean((r-1)**2)
    V=np.mean((r-t)**2)/4
    u=.6;_,a,G,b,_,_=fields(u)
    # Real local pressure extrema occur at surface phase 0 and pi.
    H=u*a*b/2
    print('balanced missing stress, flux',H,V)
    for w in [0.,.1,.25,.5,.75,1.]:
        x=2*w-1
        def meanp(q):return fields(q)[1]*(1-x)
        step=1e-5;grad=(meanp(u+step)-meanp(u-step))/(2*step)
        avg=meanp(u)
        predicted=avg+u/2*(grad+(1+avg)*G*(1+3*avg))
        actual=w*tang(u,1)+(1-w)*tang(u,-1)
        stress=actual-predicted
        shortcut=actual-tang(u,x)
        assert abs(shortcut-2*stress)<1e-11
        mean=w*r+(1-w)*t
        J=np.mean((mean-1)**2)
        flux=D-J
        assert max(abs(stress/H-4*w*(1-w)),abs(flux/V-stress/H))<1e-8
        print('weight normalized stress and line excess',w,stress/H,flux/V)
    # Excited fraction of a two-state thermometer with gap hbar Omega_s
    for extra,hot,hiss in [(0,0,0),(1,1,0),(1,0,0),(0,0,D)]:
        f=[]
        for beta in [np.inf,2.,4.]:
            excited=np.exp(-beta)/(1+np.exp(-beta))
            theta=(2*pi/np.log((1-excited)/excited))**2 if excited else 0
            f.append(D*(1+extra)+A*theta*(1+hot)+hiss)
        gain=(f[1]-f[0])/pi**2
        assert abs(f[2]-(3*f[0]+f[1])/4)<1e-14
        print('extra heated offset, readings, slope/A, intercept-gain',extra,hot,hiss,*f,gain/A,f[0]-gain)
    # Equal time ratios, scaled gaps and unequal spans.
    X=np.linspace(0,2*pi,512,endpoint=False)
    delay=echo(om,X)[1]-X
    for scale in (1.,2.):
        length=quad(lambda u:scale*R/np.sqrt(fields(u)[0]),0,1)[0]
        assert abs(length-scale*R*np.arcsin(np.sqrt(C))/np.sqrt(C))<1e-12
        omega=om/scale/np.sqrt(1-C)
        radar=delay/(2*omega)
        assert min(delay)>0 and abs((radar*omega*2-delay)).max()<1e-12
        print('scale period length radar range dimensionless product',scale,2*pi/omega,length,radar.min(),radar.max(),omega*length)
if __name__=='__main__':test()
