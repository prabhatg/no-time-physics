"""Weak scalar follow-up. Independent radius-domain solver in km, G=c=1."""
import numpy as np
from math import sqrt, exp, log, expm1, pi
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import norm

C = 299792458.
G = 6.67430e-11
SOLAR = 1.47662504
PARSEC_KM = 3.085677581491367e13
EPS = 1.2040144963345359e-5  # LAW-0351 Cassini endpoint, alpha_DEF squared
PARAM = {'SLy': (34.384,3.005,2.988,2.851), 'APR4': (34.269,2.830,3.445,3.348)}
# Published LAW-0352 frequencies, amplitude/Q, no-metric ratio, power ratio
REF = {'SLy': (3.0136667119,1.5570894302,1.1473663084,.63517241682),
       'APR4': (3.4924978922,1.6910065288,1.1355840101,.94242421484)}

def material(label):
    P,g,h,k=PARAM[label]
    # cgs pressure and rest mass density, convert to geometric density
    rho=[0.,0.,10.**14.7,1.e15]
    gam=[1.35692395,g,h,k]
    coef=[3.59389e13,10.**(P-14.7*g),10.**(P-14.7*h),10.**(P-14.7*h+15*(h-k))]
    rho[1]=(coef[0]/coef[1])**(1/(g-gam[0]))
    pieces=[]
    for i,(r,K,q) in enumerate(zip(rho,coef,gam)):
        t=K/(100*C)**2
        a=1. if not i else edge-t*r**(q-1)*q/(q-1)
        h0=log(a+t*r**(q-1)*q/(q-1))
        if i<3:edge=a+t*rho[i+1]**(q-1)*q/(q-1)
        def state(ent,a=a,t=t,q=q):
            b=max(0.,expm1(ent)+(1-a))*(q-1)/q
            d=(b/t)**(1/(q-1))*1e9*G/C**2
            return d*(a+b/(q-1)),d*b,q
        pieces.append((h0,state))
    return pieces

def integrate(rhs,r0,r1,A,tol,**kw):
    sol=solve_ivp(rhs,(r0,r1),A,method='DOP853',rtol=tol,atol=tol*1e-11,dense_output=True,**kw)
    assert sol.success,sol.message
    return sol

def model(label,target,tol):
    pieces=material(label)
    def background(H,ret=False):
        a=1e-4
        profile=[]
        for floor,state in reversed(pieces):
            if floor>=H: continue
            if not profile:
                e,p,_=state(H)
                y=[4*pi*a**3*e/3,H-2*pi*(e/3+p)*a*a,4*pi*a**3*(e-3*p)*exp(-H)/3]
            def rhs(r,Y):
                m,h,_=Y
                e,p,_=state(h)
                return [4*pi*r*r*e,-(m+4*pi*r**3*p)/(r*(r-2*m)),
                        4*pi*r*r*(e-3*p)*exp(-h)/sqrt(1-2*m/r)]
            def boundary(r,Y):return Y[1]-max(floor,2e-7)
            boundary.terminal=True
            seg=integrate(rhs,a,22,y,tol,events=boundary)
            assert seg.status==1
            profile.append((a,seg.t[-1],state,seg.sol))
            y=seg.y[:,-1]
            a=seg.t[-1]
        if ret:return profile,a,y[0],y[2]*sqrt(1-2*y[0]/a)
        return y[0]-SOLAR*target
    h=brentq(background,.12,.4,xtol=1.e-11)
    return background(h,True)

def run(name,tol,outer):
    regions,R,M,Q=model(name,1.4,tol)
    nr=sqrt(1-2*M/R)
    def vals(r,reg):
        m,h,F=reg[3](r)
        e,p,gam=reg[2](h)
        L=1/sqrt(1-2*m/r)
        N=nr*exp(-h)
        g=L*L*(m/r**2+4*pi*r*p)
        return N,L,g,e,p,gam,F*nr
    def trial(w,mode=False):
        # X=r^2 xi/N, J=Pi X'=-N^2 L Delta p
        saved=[]
        for j,seg in enumerate(regions):
            a,b,_,_=seg
            def fluid(r,Y):
                N,L,g,e,p,gam,_=vals(r,seg)
                f=L*N**3/r**2
                return [Y[1]/(f*gam*p),
                        -Y[0]*f*(e+p)*(w*w*(L/N)**2+g*g+4*g/r-8*pi*p*L*L)]
            if j==0:
                N,L,g,e,p,gam,_=vals(a,seg)
                initial=[a**3/N,3*N**2*L*gam*p]
            if j==len(regions)-1:
                N,L,g,e,p,gam,_=vals(b,seg)
                surf=[b**3/N,N*N*L*p*(4+b*g+w*w*b*(L/N)**2/g)]
                sol=integrate(fluid,b,a,surf,tol,max_step=.12)
                x,y=sol.y[:,-1]
                if not mode:return y*initial[0]-x*initial[1]
                return [(x/initial[0],s) for s in saved]+[(1.,sol.sol)]
            sol=integrate(fluid,a,b,initial,tol)
            saved.append(sol.sol)
            initial=sol.y[:,-1]
    w=brentq(trial,.04,.09,xtol=2e-12)
    modes=trial(w,True)
    # Simultaneously integrate the regular homogeneous wave, metric perturbation,
    # perturbed Komar overlap, its lapse offset and a frozen-metric control.
    Y=[1.,0.,0.,0.,0.,0.]
    for reg,(f,sol) in zip(regions,modes):
        a,b=reg[:2]
        assert min(f*sol(np.linspace(a,b,101))[0])>0
        def rhs(r,Z):
            u,v,dn,*_=Z
            N,L,g,e,p,gam,F=vals(r,reg)
            X,J=f*sol(r)
            H=r*r*N/L
            W=r*r*L/N
            B=r*r*N*L
            xi=X*N/(r*r)
            dp=-J/(L*N*N)+xi*(e+p)*g
            dl=-4*pi*L*L*r*(e+p)*xi
            dng=(2*g+1/r)*dl+4*pi*r*L*L*dp
            A=w*w*u*W+v/H*(H*g-F)
            P=24*pi*u*B
            return [v/H,-w*w*W*u,dng,A*(dl-dn)-P*(dp+p*(dn+dl)),
                    A+P*p,4*pi*u*B*dp*((e+p)/(gam*p)-3)]
        Y=integrate(rhs,a,b,Y,tol).y[:,-1]
    u,v,dn,num,offset,bare=Y
    num+=dn*offset
    # Unit outgoing r psi integrated IN from a finite Schwarzschild radius.
    def sch(r,Y):
        l=1-2*M/r
        return [Y[1]/l,(2*M/r**3-w*w/l)*Y[0]]
    b=outer*R
    out=integrate(sch,b,R,[1.+0j,1j*w],tol*.02).y[:,-1]
    wr=R*u*out[1]-(nr**2*u+v/R)*out[0]
    assert abs(np.imag(out[1]*out[0].conjugate())/w-1)<1.e-6
    amp=abs(num/wr)
    gain=amp/Q
    fkhz=w*C/(2*pi*1e6)
    power=(gain*w*R)**2/2
    err=max(abs(a/b-1) for a,b in zip((fkhz,gain,bare/num,power),REF[name]))
    assert err<2.e-4,err
    return np.array([fkhz,gain,bare/num,power,amp,Q/M,err,M/(2*w*b*b)])

if __name__=='__main__':
    print('EOS b/R f_kHz gain frozenOverFull powerRatio A_km Q/M maxFractionError outerLogBound')
    for name in PARAM:
        for t,b in [(5e-8,50),(1e-9,100)]:
            row=run(name,t,b)
            print(name,b,*('%.9g'%v for v in row),flush=True)
        fk,gain,bare,powratio,A,q,err,eta=row
        print('distance_kpc phiPer_alpha_d hbPer_eps_d hbAtCassini_d1e-3')
        for D in (10,40000):
            coeff=A/(D*1000*PARSEC_KM)
            print(D,*('%.8g'%z for z in (coeff,2*coeff,2*coeff*EPS*1e-3)))
        watts=C**5/(2*G)*(2*pi*fk*1e6*A/C)**2
        assert abs(watts/(C**5/G*powratio*(q*1.4*SOLAR/model(name,1.4,1e-9)[1])**2)-1)<1e-7
        print('wattsPer_eps_d2 %.8g wattsAtCassini_d1e-3 %.8g'%(watts,watts*EPS*1e-6))
    # PSR J1738+0333, PDG 2026 21.68-69 and Zhao et al. Table 1
    obs=1.6
    sigma=np.hypot(3.1,1.9)
    mu=1.47*.181/(1.47+.181)
    K=4*pi*pi*SOLAR*1e3/C*mu/(.3547907398724*86400)*1e15
    diff=sqrt((1.96*sigma-obs)/K)
    def power(z):return norm.cdf(z-1.96)+norm.sf(z+1.96)
    need=brentq(lambda z:power(z)-.9,1.,5.)
    print('fs/s sigma %.7g excess %.7g K %.7g chargeDifference %.7g'%(sigma,obs,K,diff))
    print('EOS pulsarQoverM alphaScreen epsScreen CassiniShiftSigma powerAtCassini sigmaFor90_fs_per_s')
    for name in PARAM:
        profile,R,M,Q=model(name,1.47,1e-9)
        alpha=diff/abs(1-Q/M)
        shift=K*(1-Q/M)**2*EPS
        print(name,*('%.8g'%x for x in (Q/M,alpha,alpha**2,shift/sigma,power(shift/sigma),shift/need)))
    print('LAW0352_driftPower %.9g sigmaFor90_perYear %.8g'%(power(1.66e-15/.9e-12),1.66e-15/need))
    z=1.66e-15/.9e-12
    print('oldKeepAtEndpoint %.8g driftSigma80 %.8g'%(norm.cdf(2)-norm.cdf(2-z),1.66e-15/2.81))
