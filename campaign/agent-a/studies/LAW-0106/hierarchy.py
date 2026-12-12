"""Perturbations of an unstable pressureless population, massless emission and a bath.
Units 8πG/3=1, H_bath(a=1)=1. State channels carry a^4 times physical densities.
"""
import numpy as np,csv
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
def solve(f,total,k,n,lmax,fluid):
    lmax=1 if fluid else lmax
    z,w=leggauss(n)
    y=(z+1)/2
    share=f*1.5*w*y*y
    emit=np.r_[1-f,share]
    alpha=np.r_[0.,10/(1+y*y)]
    back=np.r_[0.,np.ones(n)]
    loss=back+alpha
    # Row 0 = background, rows 1,2,... = energy, momentum, quadrupole etc.
    X=total*.017586596206280933
    R=1+X
    v=2*k*np.sqrt(R)/(3*(X+4/3))
    ad=-(2*R+2*k*k/3)/(X+4/3)
    init=np.zeros(10+(n+1)*(lmax+2))
    init[:10]=[1,X,1,ad*X,v*X,ad*4/3,v*4/3,ad,v,1/np.sqrt(R)]
    l=np.arange(2,lmax)[:,None]
    def rhs(t,h,measure=False):
        a=np.exp(t)
        phi,X,B,dX,jX,dB,jB,cold,speed,tau=h[:10]
        A=h[10:].reshape(lmax+2,-1)
        P=A[0];F=A[1:]
        r=np.sqrt(X+B+P.sum())
        wave=k*a/r;rate=a*a/(1024*r)
        mom=jX+jB+F[1].sum()
        psi=phi if fluid else phi-3*F[2].sum()/(k*a)**2
        dp=1.5*mom/(k*a*r)-psi
        if measure:
            constraint=((k*a)**2*phi+1.5*(dX+dB+F[0].sum())+4.5*r*mom/(k*a))
            return [a,phi,psi,cold,X,B,P[0],P[1:].sum(),constraint/r**2,tau]
        # Rates defined per local proper time. The lapse perturbation contributes to energy.
        ex=dX+X*psi;beam=F[0]+P*psi
        out=np.empty_like(h)
        out[:10]=[dp,X+rate*(back@P-X),rate*(alpha@P),
                  dX+3*X*dp-wave*jX+rate*(back@beam-ex),
                  X*psi*wave+rate*(back@F[1]-jX),
                  4*B*dp-wave*jB+rate*(alpha@beam),
                  wave*(dB+4*B*psi)/3+rate*(alpha@F[1]),
                  -wave*speed+3*dp,wave*psi-speed,a/r]
        d=out[10:].reshape(A.shape)
        d[0]=rate*(emit*X-loss*P)
        d[1]=4*dp*P-wave*F[1]+rate*(emit*ex-loss*beam)
        d[2]=wave*(F[0]+4*psi*P-(0 if fluid else 2*F[2]))/3+rate*(emit*jX-loss*F[1])
        if not fluid:
            d[3:-1]=wave*(l*F[1:-2]-(l+1)*F[3:])/(2*l+1)-rate*loss*F[2:-1]
            d[-1]=wave*F[-2]-(lmax+1)*a/(tau*r)*F[-1]-rate*loss*F[-1]
        return out
    t=np.linspace(0,np.log(180),401)
    sol=solve_ivp(rhs,(0,t[-1]),init,method='DOP853',t_eval=t,rtol=2.e-10,atol=1.e-13,max_step=.032)
    assert sol.success
    return np.array([rhs(x,h,True) for x,h in zip(t,sol.y.T)])
with open('modes.csv','w') as file,open('gravity.csv','w') as tab:
    rec=csv.writer(file,lineterminator='\n');out=csv.writer(tab,lineterminator='\n')
    rec.writerow('f units k fluid a phi psi cold source bath free packets constraint tau'.split())
    out.writerow('f units k fluid slip cold residual refine transfer_energy'.split())
    baseline=solve(1,0,.01,8,48,True)
    z=baseline[:,0]*.01/np.sqrt(3)
    fine=3*(np.sin(z)-z*np.cos(z))/z**3
    print('analytic potential error from finite start',max(abs(baseline[:,1]-fine)),flush=True)
    for f in [.99,.5]:
        for units in [1,5]:
            for k in [.01,.05,.2]:
                for fluid in [0,1]:
                    lo=solve(f,units,k,12,48,fluid)
                    hi=solve(f,units,k,24,72,fluid)
                    diff=max(abs(hi[:,3]-lo[:,3]))
                    row=[f,units,k,fluid,max(abs(hi[:,1]-hi[:,2])),hi[-1,3],max(abs(hi[:,8])),diff,hi[-1,4]+hi[-1,7]]
                    print(*row,flush=True);out.writerow(row)
                    for t in hi[::5]:rec.writerow([f,units,k,fluid,*t])
