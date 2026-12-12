"""Cooling plasma receiving oscillator energy in a weak-field population limit."""
from relic import *
from functools import lru_cache
rinit=.017586596206280933
rate=H(bath(.03)[0])
@lru_cache(None)
def population(f):
    def rhs(x,y):
        a,z,J,S=y
        t=start*exp(-x)
        rho,w,c=bath(t)
        X=rinit*rho0*exp(-3*a-z)
        dark=J*rho0*exp(-4*a)
        ratio=rate/H(rho+X+dark)
        step=c/(3*w-f*ratio*X)
        return [step,ratio*step,(1-f)*ratio*step*X*exp(4*a)/rho0,
                f*ratio*step*X*exp(3*a)/t/s0]
    sol=solve_ivp(rhs,(0,np.log(start/end)),[0,0,0,1],method='DOP853',atol=1e-12,rtol=1e-10,dense_output=True)
    assert sol.success
    x=np.linspace(0,sol.t[-1],2049)
    a,z,J,S=sol.sol(x)
    T=start*np.exp(-x)
    rho,w,c=bath(T)
    X=rinit*rho0*np.exp(-3*a-z)
    dark=J*rho0*np.exp(-4*a)
    hub=H(rho+X+dark)
    du=c/(3*w-f*rate*X/hub)
    A=aend*np.exp(a-a[-1])
    delta=dark[-1]/(7*pi*pi/120*end**4)
    assert min(du)>0 and abs(np.exp(3*a[-1])*ent1/end/s0-S[-1])<1e-7
    return x,T,a,A,X,hub,du,S,delta,J

def loadcases():return list(csv.DictReader(open('cases.csv')))
if __name__=='__main__':
    hot=fac*m*np.loadtxt('distribution.csv',delimiter=',',skiprows=1)[:,1:].sum()
    print('Gamma [GeV], omega_hot',rate,hot)
    with open('cases.csv','w') as f,open('redshift.csv','w') as s:
        out=csv.writer(f,lineterminator='\n')
        spec=csv.writer(s,lineterminator='\n')
        out.writerow('case,visible,D,delta,lambda,mass_GeV,omega,remnant_per_X,max_fraction,free_rel'.split(','))
        spec.writerow('visible,T_GeV,A_over_end,extra_Neff_bin'.split(','))
        for branch in [0,.5,.99,1]:
            x,t,u,A,X,hub,du,S,delta,J=population(branch)
            D=S[-1]
            # Bound for a stable comoving dust mass equal to a fraction of initial X.
            unit=fac*rho0*rinit/s0/D
            rel=delta*(7/8)*(4/11)**(4/3)*2.4728e-5/4.18e-5
            print('visible,D,delta,omega,stable fraction ceiling,relative radiation',branch,D,delta,hot/D,.12/unit,rel)
            out.writerow(['v'+str(branch),branch,D,delta,L,m,hot/D,unit,.12/unit,rel])
            # An emitted monochromatic energy redshifts by A/A_end.
            for i in range(0,2048,8):
                weight=(J[i+8]-J[i])*rho0*exp(-4*u[-1])/(7*pi*pi/120*end**4)
                spec.writerow([branch,t[i+4],A[i+4]/aend,weight])
