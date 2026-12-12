"""Local energy flux and the exterior mass for an outgoing excited shell."""
import numpy as np,csv
from scipy.integrate import solve_ivp,simpson
def shell(rate,n,averaged=False):
    K=.001;rest=.1;w=80.
    def eq(t,y):
        r,v,q,p,u,M,B=y
        energy=q if averaged else .5*(p*p+(w*q)**2)
        lum=rate*(energy if averaged else p*p)
        mass=K*r*r+rest+energy
        inside=np.hypot(1,v)
        z=inside-mass/r+v
        acc=-inside/mass*(lum+2*K*r*(inside-mass/r)+mass**2/(2*r*r))
        return [v,acc,-lum if averaged else p,0 if averaged else -w*w*q-rate*p,1/z,-lum*z,lum]
    m=K*100+rest+.05
    M0=m*np.hypot(1,.1)-m*m/20
    times=np.linspace(0,3,n+1)
    sol=solve_ivp(eq,(0,3),[10,.1,.05 if averaged else 0,0 if averaged else np.sqrt(.1),0,M0,0.],
                  method='DOP853',t_eval=times,max_step=3/n,rtol=1e-10,atol=1e-13)
    assert sol.success
    R,v,q,p,u,M,B=sol.y
    inside=np.hypot(1,v)
    f=1-2*M/R
    outer=np.sqrt(v*v+f)
    z=outer+v
    energy=q if averaged else .5*(p*p+(w*q)**2)
    lum=rate*(energy if averaged else p*p)
    mass=K*R**2+rest+energy
    assert min(f)>0 and min(z)>0
    defects=[max(abs(inside-outer-mass/R)),max(abs(M-(mass*inside-mass**2/(2*R)))),
             max(abs(B+energy-.05)),abs(simpson(lum*z*z,x=u)-(M0-M[-1]))]
    if not averaged:
        # Linear damped oscillator with fixed impedance has an independent closed solution.
        om=np.sqrt(w*w-rate**2/4)
        qa=np.sqrt(.1)*np.exp(-rate*times/2)*np.sin(om*times)/om
        defects.append(max(abs(qa-q)))
        if n==8192:
            for row in np.array([times,u,R,v,M,energy,lum,z,w*z,lum*z**2]).T[::32]:
                path.writerow([rate,*row])
            hist,edges=np.histogram(w*z,bins=np.linspace(40,90,101),weights=lum*z*3/n*np.r_[.5,np.ones(n-1),.5])
            for freq,weight in zip((edges[1:]+edges[:-1])/2,hist):spec.writerow([rate,freq,weight])
    return np.array([M0-M[-1],B[-1],R[-1],v[-1],u[-1],min(z),max(z),max(defects)])
with open('emission.csv','w') as a,open('spectrum.csv','w') as b:
    path=csv.writer(a,lineterminator='\n')
    spec=csv.writer(b,lineterminator='\n')
    path.writerow('gamma,tau,u,R,v,M,E,L,z,omega_inf,L_inf'.split(','))
    spec.writerow(['gamma','frequency','energy'])
    for g in [0,.25,.5]:
        low=shell(g,4096)
        high=shell(g,8192)
        ref=shell(g,4096,True)
        print('rate, loss, local energy, R, v, u, min/max shift, defect',g,*high)
        print('max refinement',max(abs(low[:-1]-high[:-1])),'averaging correction',ref[0]-high[0])
        assert high[-1]<1e-8 and max(abs(low[:5]-high[:5]))<1e-8
