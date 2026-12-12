"""Conservative transfer of a pressureless source into moving packets, radiation and heat."""
from relic import *
from functools import lru_cache
from scipy.special import expit
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
rinit=.017586596206280933
rate=H(bath(.03)[0])
# tag, visible, return rate in Gamma, excitation and support in initial excitation units
runs=[('prompt',1,-1,1,0),('delay',1,0,1,0),('base',.99,1,1,0),('dissolve',.99,1,1,4),
      ('partition',.99,1,.2,.8),('noreturn',.99,0,1,0),('mixed',.5,1,1,0),('mixed5',.5,0,1,4)]
def population_model(f,b,e,s,n):
    grid=np.arange(10*n+1)/n
    def rhs(x,y):
        a,X,J,S,W,U=y[:6]
        P=y[6:]
        T=start*np.exp(-x)
        rho,w,c=bath(T)
        B=np.exp(4*a)/rho0
        z=rate/H(rho+(X+J+P.sum())/B)
        ret=max(b,0)*P.sum()
        alpha=10*expit(2*(a-grid))
        heat=f*X if b<0 else alpha@P
        da=c/(3*w-z*heat/B)
        emit=-alpha*P-max(b,0)*P
        if b>=0:
            i=int(a*n)
            emit[i]+=f*X*(1-(a*n-i))
            emit[i+1]+=f*X*(a*n-i)
        # W integrates the stress trace in total comoving energy units.
        return da*np.r_[1,X+z*(ret-X),z*(1-f)*X,z*heat*rho0*np.exp(-a)/T/s0,
                         (4*rho-3*w)*B+X,z*ret*np.exp(-a),z*emit]
    x=np.linspace(0,np.log(start/end),2049)
    # The time coordinate is -log T. Require monotone cooling.
    v=solve_ivp(rhs,(0,x[-1]),np.r_[0,rinit*(s+e),0,1,0,0,np.zeros_like(grid)],t_eval=x,
                method='DOP853',atol=3e-11,rtol=3e-9,max_step=.04)
    assert v.success
    a,X,J,S,W,U=v.y[:6]
    P=v.y[6:]
    t=start*np.exp(-x)
    rho,w,c=bath(t)
    B=np.exp(4*a)/rho0
    heat=f*X if b<0 else 10*(expit(2*(a[None,:]-grid[:,None]))*P).sum(0)
    hub=H(rho+(X+J+P.sum(0))/B)
    du=c/(3*w-rate/hub*heat/B)
    total=rho*B+X+J+P.sum(0)
    defect=np.max(abs(total-total[0]-W)/total)
    assert min(du)>0 and abs(np.exp(3*a[-1])*ent1/end/s0-S[-1])<1e-6
    delta=J[-1]/B[-1]/(7*pi*pi/120*end**4)
    residual=(abs(X[-1])+abs(P[:,-1]).sum())/B[-1]/rho[-1]
    history=np.stack([x,t,a,aend*np.exp(a-a[-1]),X/B,hub,du,S,J/B,P.sum(0)/B,U,W]).T
    return history,np.array([S[-1],delta,residual,defect,U[-1]/rinit,P.min()]),grid,P

def loadcases():return list(csv.DictReader(open('cases.csv')))
@lru_cache(None)
def population(tag):
    row=next(r for r in loadcases() if r['case']==tag)
    data=np.loadtxt('cool_'+tag+'.csv',skiprows=1,delimiter=',').T
    return *data[:8],float(row['delta']),data[8]
if __name__=='__main__':
    hot=fac*m*np.loadtxt('distribution.csv',delimiter=',',skiprows=1)[:,1:].sum()
    with open('cases.csv','w') as file,open('packets.csv','w') as pkt:
        out=csv.writer(file,lineterminator='\n');spec=csv.writer(pkt,lineterminator='\n')
        out.writerow('case,visible,D,delta,lambda,mass_GeV,omega,free_rel,residue,work_error,returned,min_bin,dD,dDelta'.split(','))
        spec.writerow(['case','T','p_over_injection','energy_over_rho_initial'])
        for name,f,b,e,s in runs:
            ref=population_model(f,b,e,s,12)[1]
            h,y,grid,P=population_model(f,b,e,s,24)
            D,delta=y[:2];err=y[:2]-ref[:2]
            print(name,y,'omega',hot/D,'refinement',err,flush=True)
            for i in [512,1024,1280,1536,1792,2048]:
                for z,a in zip(grid,P[:,i]):
                    if a>1e-13:spec.writerow([name,h[i,1],exp(z-h[i,2]),a*exp(-4*h[i,2])])
            rel=delta*(7/8)*(4/11)**(4/3)*2.4728e-5/4.18e-5
            out.writerow([name,f,D,delta,L,m,hot/D,rel,*y[2:],*err])
            # Thin over the cooling coordinate. Nuclear rates interpolate in log T.
            np.savetxt('cool_'+name+'.csv',h[::4],delimiter=',',fmt='%.16g',comments='',
                       header='x,T,log_a,A,X,H,du,S,dark,packets,returned,work')
