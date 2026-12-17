"""Projected mobile pair, neutral thermal Fock detector and charge-resolved winding tests."""
import numpy as np
from itertools import product
M=8
fmt=lambda *items:' '.join('%.8g'%z if abs(z)>1.e-14 else '0' for z in items)
def H(p):
    assert min(p)>-1.e-12 and abs(sum(p)-1)<1e-10
    return -sum(a*np.log(a) for a in p if a>0)
def energy(k):
    B=np.prod((2+np.cos(k))/3,axis=-1)
    return np.arccosh(1+(.01+1.5*(1-B))/(.5*B))
def photon(k):return 4*np.arcsinh(np.linalg.norm(np.sin(k/4)))
def bath(L,T,J):
    momenta=np.array(list(product(range(L),repeat=3)))*2*np.pi/L
    z=np.exp(2j*np.pi*np.arange(J)/J)
    e=energy(momenta)
    x=np.exp(-T*e[:,None])*z
    logZ=-4*np.log(np.abs(1-x)).sum(axis=0)
    et=4*np.real(e@(x/(1-x)))
    f=np.exp(logZ)
    w=f/f.sum()
    p=f.mean()/f[0]
    thermo=[p,np.log(f.mean()),w@et,np.log(f.mean())+T*(w@et),logZ[0]+T*et[0],H([p,1-p])]
    return z,w,np.array(thermo)
def coeff(a,b,T,z,w):
    x=np.exp(-a*T);y=np.exp(-b*T)
    A=1/((1-x*z)*(1-y/z))
    B=z/((1-x*z)*(1-y*z))
    assert abs((w@A).imag)+abs((w@B).imag)<1.e-11
    assert abs(B.mean())<1e-11
    assert abs(A.mean()-1/(1-x*y))<1e-11
    return (w@A).real,(w@B).real
def pair(a,b,T,mode,t):
    A,B=mode
    return A*(np.exp(-(a+b)*t)+np.exp(-(a+b)*(T-t)))+B*(np.exp(-a*t-b*(T-t))+np.exp(-b*t-a*(T-t)))
def detector(a,b,T,z,w):
    # Four oscillator modes, with occupations n=0,...,M. Select the charging
    # ladder on the first species and opposite charging ladder on the second.
    x,y=np.exp(-T*a),np.exp(-T*b)
    R=np.array([x*z,x/z,y/z,y*z])
    def moment(h,sign):
        n=np.arange(M+1)
        factors={1:(n+1)*(n<M),-1:n,0:np.ones_like(n)}
        return (1-h)*np.sum(factors[sign][:,None]*h**n[:,None],axis=0)
    ps=[];gaps=[]
    for i,j in ((1,1),(-1,-1),(1,-1),(-1,1)):
        rules=[max(i,0),min(i,0),max(j,0),min(j,0)]
        val=w@np.prod([moment(h,l) for h,l in zip(R,rules)],axis=0)/(4*M*M)
        assert abs(val.imag)<1e-12 and val.real>=-1e-13
        ps.append(max(val.real,0))
        gaps.append(i*a+j*b)
    p=np.array(ps)
    gap=np.array(gaps)
    # Conjugate sectors have identical weights in the projected heat bath.
    assert abs(p[1]-p[0]*np.exp(-T*(a+b)))<1e-12
    assert abs(p[3]-p[2]*np.exp(-T*(a-b)))<1e-12
    work=p@gap
    assert min(p)>=0 and p.sum()<=1 and work>=-1e-11
    assert np.max(abs(gap))<=a+b+1.e-12
    success=p[0]+p[1];scatter=p[2]+p[3]
    assert success>0
    tau=8
    echo=p[:2]@np.exp(-1j*tau*gap[:2])
    full=p@np.exp(-1j*tau*gap)
    closed=p@np.exp(-1j*tau*(gap-gap))
    assert abs(closed-p.sum())<1e-12
    s1,s2=np.exp(-np.array([4,12])/16)
    S=success*(s1+s2)/2
    D=abs(echo)*np.sqrt(s1*s2)*np.exp(-tau/4)
    assert D<=S+1e-13
    # Status and signed port/tag at zero phase. Ancillary sign registers may add costs.
    raw=echo.real*np.sqrt(s1*s2)*np.exp(-tau/4)
    probs=[1-p.sum(),scatter,success-S,(S+raw)/4,(S-raw)/4,(S-raw)/4,(S+raw)/4]
    return np.r_[success,scatter,work,abs(full)/p.sum(),echo.real/success,S,D,D/S,H(probs)]
def speed(e,e0,p):return np.sqrt(np.maximum(0,e**2-e0**2))/np.linalg.norm(p)
def step(L,T):
    z,w,thermo=bath(L,T,128)
    z2,w2,test=bath(L,T,256)
    assert max(abs(test-thermo))<1e-10
    print('bath L T projProb logZ E S Sfull Hflag',L,T,fmt(*thermo))
    delta=2*np.pi/L
    k=np.array(list(product(range(L),repeat=3)))
    rest=None
    for u,v in [(0,0),(1,0),(1,1),(2,0),(2,2)]:
        P=np.array([u,v,0])*delta
        total=energy(k*delta)+energy(P-k*delta)
        idx=np.where(total<total.min()+1e-12)[0][0]
        modes=[('min',k[idx]*delta)]
        if T==16 and u==2:modes.append(('split',P/2))
        for label,k0 in modes:
            a=energy(k0);b=energy(P-k0)
            A,B=coeff(a,b,T,z,w)
            assert max(abs(np.array([A,B])-coeff(a,b,T,z2,w2)))<1.e-10
            assert B>=-1e-11
            W=[(1,1),(A,B),(1,0)]
            e=np.array([np.arccosh((wa*np.cosh(a+b)+wb*np.cosh(a-b))/(wa+wb)) for wa,wb in W])
            assert abs(e[-1]-a-b)<1.e-12
            # signed temporal filter, scalar model with delta=|a-b| known
            for m in W:
                c=[pair(a,b,T,m,t) for t in [2,3,4]]
                assert abs(c[0]+c[2]-2*np.cosh(a-b)*c[1]-2*(np.cosh(a+b)-np.cosh(a-b))*pair(a,b,T,(m[0],0),3))<1.e-10
            slopes=np.array([[np.log(pair(a,b,T,m,t)/pair(a,b,T,m,t+1)) for m in W] for t in (2,3)])
            print('energy',u,v,label,'a b B/A midpoint(full neutral uniform)',fmt(a,b,B/A,*e))
            if not u:rest=(e,slopes)
            else:
                values=speed(e,rest[0],P)
                c=photon(P)/np.linalg.norm(P)
                half=photon(P/2)/np.linalg.norm(P/2)
                print('speed full neutral uniform photon halfPhoton',fmt(*values,c,half))
                if label=='split':
                    for t,s in enumerate(speed(slopes,rest[1],P),2):
                        print('window',L,u,v,t,'speeds full neutral uniform ratiosToHalf neutralToFullPhoton',fmt(*s,*(s/half),s[1]/c))
            if T==16 and (label=='split' or u<2):
                print('detector',L,u,v,'pair scatter work fullVis cosPair survive incident conditional nats',fmt(*detector(a,b,T,z,w)))
for L in (4,6,8):
    for T in (12,16,18,32):step(L,T)
