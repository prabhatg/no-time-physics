"""Coupled Newtonian potentials, perfect radiation and collisionless multipoles."""
import csv,numpy as np
from scipy.integrate import solve_ivp
def solve(f,lmax):
    eps=.0001
    psi0=1.5/(1.5+.4*f)
    phi0=psi0*(1+.4*f)
    y=np.zeros(6+lmax)
    y[0]=phi0
    y[1]=y[5]=-.5*psi0-phi0*eps**2/6
    y[2]=y[6]=psi0*eps/6
    y[3]=3*y[1]
    y[4]=psi0*eps/2
    y[7]=psi0*eps**2/30
    l=np.arange(2,lmax)
    def rhs(x,y):
        phi,T,V,dc,vc=y[:5]
        z=y[5:]
        psi=phi-12*f*z[2]/x**2
        dp=6*((1-f)*V+f*z[1])/x**2-psi/x
        r=np.empty_like(y)
        r[:5]=[dp,-V+dp,(T+psi)/3,-vc+3*dp,psi-vc/x]
        r[5]=-z[1]+dp
        r[6]=(z[0]-2*z[2]+psi)/3
        r[7:-1]=(l*z[1:-2]-(l+1)*z[3:])/(2*l+1)
        r[-1]=z[-2]-(lmax+1)*z[-1]/x
        return r
    x=np.geomspace(eps,80,401)
    sol=solve_ivp(rhs,(eps,80),y,method='DOP853',atol=1e-13,rtol=2e-11,t_eval=x,max_step=.25)
    assert sol.success
    phi,T,V,dc,vc=sol.y[:5]
    z=sol.y[5:]
    psi=phi-12*f*z[2]/x**2
    res=x**2*phi+6*((1-f)*T+f*z[0])+18*((1-f)*V+f*z[1])/x
    if not f:
        h=x/np.sqrt(3)
        exact=3*(np.sin(h)-h*np.cos(h))/h**3
        exact[h<.01]=1-h[h<.01]**2/10
        print('fluid potential error',max(abs(phi-exact)))
    return np.array([x,phi,psi,dc,res])
with open('stress.csv','w') as file:
    out=csv.writer(file,lineterminator='\n')
    out.writerow('case,f,x,phi,psi,cold,Einstein_residual'.split(','))
    nu=1-2.4728/4.18
    cases=[('fluid',0.)]
    for row in csv.DictReader(open('cases.csv')):
        a=float(row['free_rel'])
        cases.extend([(row['case']+'_smooth',nu/(1+a)),(row['case']+'_free',(nu+a)/(1+a))])
    for name,f in cases:
        low=solve(f,96)
        hi=solve(f,144)
        print(name,f,'slip cold residual refinement',max(abs(hi[1]-hi[2])),hi[3,-1],max(abs(hi[-1])),max(abs(low[3]-hi[3])))
        for row in hi.T[::5]:out.writerow([name,f,*row])
