"""Shared Einstein system for radiation and an uncompressed massive momentum distribution."""
from plasma import *
q,y1,y2=np.loadtxt('distribution.csv',skiprows=1,delimiter=',').T
W=y1+y2
dq=leggauss(len(q))[1]*35
slope=-CubicSpline(np.log(q),np.log(W/(q*q*dq)))(np.log(q),1)
def solve(row,k,free,lmax,lm,control=False):
    D,extra=map(float,[row['D'],row['free_rel']])
    rad=4.18e-5*(1+extra)
    F=1-2.4728e-5/rad if free else 0
    factor=k*299792.458/(100*np.sqrt(rad))
    p=q*start*T0/start*(entropy(start,3.91)/s0/D)**(1/3)
    def mass(x):
        pscale=np.hypot(p,m*x/factor)
        r=fac*W*pscale/(rad*D)
        if control:r*=0
        return r,p/pscale
    # Initial data for a common monopole and leading superhorizon dipoles.
    x0=aend*factor
    r,v=mass(x0)
    psi=1.5/(1.5+.4*F)
    phi=psi*(1+.4*F)
    E=np.sqrt(1+r.sum())
    v1=psi*x0/6
    T=-x0*x0*phi/(1.5*(4+r@slope))-3*E*v1/x0
    i=6+lmax
    y=np.zeros(i+(lm+1)*len(q))
    y[:5]=[phi,T,v1,3*T,3*v1]
    y[5:8]=[T,v1,psi*x0**2/30]
    U=y[i:].reshape(lm+1,-1)
    U[0]=T;U[1]=v1/v;U[2]=psi*x0*x0/30
    l=np.arange(2,lmax);j=np.arange(2,lm)[:,None]
    def step(x,y,read=False):
        phi,t,V,c,u=y[:5]
        z=y[5:i]
        Y=y[i:].reshape(lm+1,-1)
        r,v=mass(x)
        E=np.sqrt(1+r.sum())
        w=r*slope
        momentum=4*((1-F)*V+F*z[1])+(w*v)@Y[1]
        psi=phi-(12*F*z[2]+3*(w*v*v)@Y[2])/x**2
        dp=1.5*momentum/(E*x*x)-psi/x
        if read:
            res=x*x*phi+1.5*(4*((1-F)*t+F*z[0])+w@Y[0])+4.5*E*momentum/x
            return x,phi,psi,c,0 if control else (w@Y[0])/r.sum(),res,r.sum(),t,z[0]
        a=np.empty_like(y)
        a[:5]=[dp,-V/E+dp,(t+psi)/(3*E),-u/E+3*dp,psi/E-u/x]
        b=a[5:i]
        b[0]=-z[1]/E+dp
        b[1]=(z[0]-2*z[2]+psi)/(3*E)
        b[2:-1]=(l*z[1:-2]-(l+1)*z[3:])/(E*(2*l+1))
        b[-1]=z[-2]/E-(lmax+1)*z[-1]/x
        d=a[i:].reshape(lm+1,-1)
        d[0]=-v*Y[1]/E+dp
        d[1]=(v*(Y[0]-2*Y[2])+psi/v)/(3*E)
        d[2:-1]=(j*Y[1:-2]-(j+1)*Y[3:])*(v/E)/(2*j+1)
        d[-1]=v*Y[-2]/E-(lm+1)*Y[-1]/x
        return a
    x=np.geomspace(x0,45,241)
    sol=solve_ivp(step,(x0,45),y,method='DOP853',t_eval=x,max_step=.35,rtol=2e-9,atol=2e-12)
    assert sol.success
    return np.array([step(t,u,True) for t,u in zip(x,sol.y.T)])
with open('metric.csv','w') as file,open('hierarchy.csv','w') as tab:
    out=csv.writer(file,lineterminator='\n')
    stats=csv.writer(tab,lineterminator='\n')
    out.writerow('case,k,free,x,phi,psi,cold,massive,residual,mass_over_rad,fluid,free_mono'.split(','))
    stats.writerow('case,k,free,slip,cold,massive,ratio,residual,dcold,dmass'.split(','))
    for row in loadcases():
        name=row['case']
        if name not in ['base','dissolve','mixed']:continue
        if name=='base':
            a=solve(row,500,False,64,24,True)
            z=a[:,0]/np.sqrt(3)
            exact=3*(np.sin(z)-z*np.cos(z))/z**3
            print('leading-start fluid check',max(abs(a[:,1]-exact)),max(abs(a[:,5])),flush=True)
        for k in [500,1500,3000]:
            for free in [0,1]:
                lo=solve(row,k,free,56,24)
                hi=solve(row,k,free,80,40)
                phi,psi,c,massive,res=hi.T[1:6]
                diff=np.max(abs(hi[:,3:5]-lo[:,3:5]),axis=0)
                result=[name,k,free,max(abs(phi-psi)),c[-1],massive[-1],massive[-1]/c[-1],max(abs(res)),*diff]
                print(*result,flush=True)
                stats.writerow(result)
                for a in hi[::3]:out.writerow([name,k,free,*a])
