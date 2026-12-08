"""Synthetic matter observations and independent order-only prediction for D02."""
import csv
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve_triangular
from scipy.special import j0
from d01_reader import Order
from matter import chain_sum,density
from predictor import field,fit,order_moments,signed_area

THETA=(0.,.5,1.);M1=6.;M2=6.75;OMEGA=3.


def pair(center,d,eta,kind):
    span=d*np.exp([eta,-eta])*np.array([1,1 if kind=='time' else -1]);c=np.array(center)
    return np.stack((c-span/2,c+span/2))

CAL=pair((.35,.40),.28,.1,'time'); PROBE=pair((.68,.65),.32,-.2,'time'); SPACE=pair((.62,.66),.18,.1,'space')


def warp(p,alpha,beta=None):
    t=np.array([alpha,alpha if beta is None else beta]);return (1-t)*p+t*p*p


def radar(target):
    # Independent oracle: boost to common rest, solve the outbound and return
    # null-ray intersections, advance the observer oscillator on those events.
    t=target.mean(axis=1);x=(target[:,0]-target[:,1])/2
    v=(t[1]-t[0])/(x[1]-x[0]);g=(1-v*v)**-.5
    rest_t=g*(t-v*x);rest_x=g*(x-v*t)
    assert abs(rest_t[1]-rest_t[0])<1e-12
    travel=abs(rest_x[1]-rest_x[0]);t_emit=rest_t[1]-travel;t_recv=rest_t[1]+travel
    proper=t_recv-t_emit
    return proper/2, np.exp(1j*OMEGA*proper)


def relations(points,targets,seed):
    # Marker rows of an actual anonymous relation suffice. Ordinary event IDs
    # are randomly permuted with the marker IDs. No area or coordinate enters
    # the order-only reader, which cannot inspect unspecified event rows.
    n=len(points); ordered=np.concatenate((points,[[0.,0.],[1.,1.]],*targets));perm=np.random.default_rng(seed).permutation(len(ordered));allp=ordered[perm]
    ids=np.argsort(perm); mark=list(map(int,ids[n:]))
    def mask(bits):return int.from_bytes(np.packbits(bits,bitorder='little').tobytes(),'little')
    past={idx:mask(np.all(allp<allp[idx],axis=1)) for idx in mark}
    future={idx:mask(np.all(allp>allp[idx],axis=1)) for idx in mark}
    return [order_moments(Order(past,future),mask(perm<n),*mark[:2],a,b) for a,b in zip(mark[2::2],mark[3::2])]


def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader()
        for r in rows:out.writerow({k:format(float(v),'.11g') if isinstance(v,(float,np.floating)) else v for k,v in r.items()})


def dense_response(points,interval,theta,mass,lam):
    q=points[np.all((points>interval[0])&(points<interval[1]),axis=1)];q=q[np.argsort(q[:,0])]
    w=-mass**2*density(theta)(q)/(4*lam)
    before=np.all(q[:,None,:]<q[None,:,:],axis=2)
    # Ordinary linear solve over all relations including paths of all lengths.
    arriving=solve_triangular(np.eye(len(q))-before.T*w[None,:],np.ones(len(q)),lower=True)
    return .5*(1+w@arriving)


def audit():
    rows=[]
    rng=np.random.default_rng(990044); points=rng.random((200,2));wide=np.array([[0.,0.],[1.,1.]])
    def record(name,v,tol):
        rows.append(dict(test=name,residual=v,tolerance=tol,passed=abs(v)<tol))
    for t in THETA:
        jac=density(t)
        a=chain_sum(points,wide,[M1,0.,lambda q:M1/np.sqrt(jac(q)),M1,M1/2],
                    [jac,jac,jac,density(0.),lambda q:4*jac(q)],200.)
        record('dense_chain_'+str(t),a[0]-dense_response(points,wide,t,M1,200.),1e-11)
        record('massless_'+str(t),a[1]-.5,1e-11)
        record('variable_mass_'+str(t),a[2]-a[3],1e-11)
        record('global_mass_rescale_'+str(t),a[4]-a[0],1e-11)
        constant=chain_sum(points,CAL,[M1],[density(0.)],200.)[0]
        inwarped=chain_sum(warp(points,t),warp(CAL,t),[M1],[density(0.)],200.)[0]
        record('constant_event_weight_'+str(t),inwarped-constant,1e-11)
        d=abs(np.prod(np.diff(warp(PROBE,t),axis=0)))**.5
        integral=quad(lambda x:np.cos(M2*d*np.cos(x)),0,np.pi,epsabs=1e-13)[0]/np.pi/2
        record('continuum_integral_'+str(t),integral-.5*j0(M2*d),1e-11)
        l,z=radar(warp(SPACE,t));record('global_clock_covariation_'+str(t),abs(np.exp(1j*(OMEGA/2)*(4*l))-z),1e-11)
    alpha=.75;target=.85*.90;beta=(1-target/(1-.30*alpha))/.20
    c=.5*j0(M1*np.sqrt(abs(np.prod(np.diff(warp(CAL,.5),axis=0)))))
    cc=.5*j0(M1*np.sqrt(abs(np.prod(np.diff(warp(CAL,alpha,beta),axis=0)))))
    record('two_parameter_calibration_ambiguity',c-cc,1e-11)
    extra=pair((.30,.70),.18,0.,'space');lx,_=radar(warp(extra,.5));ly,_=radar(warp(extra,alpha,beta))
    altfield=[]
    for aa,bb in ((.5,.5),(alpha,beta)):
        d=np.sqrt(abs(np.prod(np.diff(warp(PROBE,aa,bb),axis=0))));altfield.append(.5*j0(M2*d))
    save('two_parameter_counterexample',[dict(alpha=a,beta=b,cal_response=cal,held_field=f,extra_space=s) for (a,b),cal,f,s in zip(((.5,.5),(alpha,beta)),(c,cc),altfield,(lx,ly))])
    save('checks',rows);assert all(r['passed'] for r in rows)
    return abs(ly/lx-1)


def main():
    raw=[];summary=[];pred=[]; uncertainty=[]
    for di,lam in enumerate((512,2048)):
        allmom=[[],[],[]]; obs=[[],[]]
        for j in (0,1):
            target=(CAL,) if j==0 else (PROBE,SPACE)
            for rep in range(240):
                seed=9020000+100000*di+1000*j+rep;rng=np.random.default_rng(seed);pts=rng.random((rng.poisson(lam),2))
                mom=relations(pts,target,seed+4000000)
                allmom[j].append(mom[0]);
                if j:allmom[2].append(mom[1])
                y=chain_sum(pts,target[0],[M1 if j==0 else M2]*3,[density(t) for t in THETA],lam);obs[j].append(y)
                for i,t in enumerate(THETA):
                    for a,m in enumerate(mom):raw.append(dict(density=lam,rep=rep,kind=('calibration' if j==0 else ('second_field','radar')[a]),theta=t,
                      signed_unwarped_square=m[0],past_sum=m[1],null_coordinate_sum=m[2],chain=y[i] if a==0 else ''))
        allmom=np.array(allmom);obs=np.array(obs);mean=allmom.mean(axis=1)
        for i,t in enumerate(THETA):
            known=obs[0,:,i].mean();answer=obs[1,:,i].mean();z,clip=fit(mean[0],known,M1)
            forecast=field(mean[1],z,M2);length=np.sqrt(-signed_area(mean[2],z));phase=np.exp(2j*OMEGA*length)
            true_length,true_phase=radar(warp(SPACE,t));
            cal_d=np.sqrt(abs(np.prod(np.diff(warp(CAL,t),axis=0))));probe_d=np.sqrt(abs(np.prod(np.diff(warp(PROBE,t),axis=0))))
            summary.append(dict(density=lam,theta_truth=t,theta_fit=z,fit_status=clip,cal_chain=known,cal_continuum=.5*j0(M1*cal_d),
                cal_chain_se=np.std(obs[0,:,i],ddof=1)/np.sqrt(240),held_field_forecast=forecast,held_field_observed=answer,held_field_continuum=.5*j0(M2*probe_d),
                held_field_se=np.std(obs[1,:,i],ddof=1)/np.sqrt(240),radar_length_forecast=length,radar_length_truth=true_length,
                cos_forecast=phase.real,sin_forecast=phase.imag,cos_oracle=true_phase.real,sin_oracle=true_phase.imag,phase_vector_error=abs(phase-true_phase)))
            # Paired resampling of independent calibration realizations. Boundary
            # saturation can produce a point mass at the parameter-space edge.
            rg=np.random.default_rng(90209991+di);bs=[]
            for k in range(300):
                ix=rg.integers(0,240,240);bs.append(fit(allmom[0,ix].mean(axis=0),obs[0,ix,i].mean(),M1)[0])
            uncertainty.append(dict(density=lam,theta=t,theta_boot_q025=np.quantile(bs,.025),theta_boot_q975=np.quantile(bs,.975)))
            if lam==2048:
                for name,val,lim in [('theta_error',abs(z-t),.07),('held_field_error',abs(forecast-answer),.015),('radar_length_error',abs(length-true_length),.009),('radar_phase_error',abs(phase-true_phase),.04)]:
                    pred.append(dict(test=name,theta=t,value=val,criterion='<',threshold=lim,passed=val<lim))
    high=[s for s in summary if s['density']==2048];neg=audit()
    for name,v,lim in [('first_separates_flat_and_warp',high[-1]['cal_chain']-high[0]['cal_chain'],.05),('held_flat_positive',high[0]['held_field_observed'],.03),
                       ('held_warp_negative',-high[-1]['held_field_observed'],.03),('two_parameter_space_ambiguity',neg,.05)]:
        pred.append(dict(test=name,theta='pair',value=v,criterion='>',threshold=lim,passed=v>lim))
    save('observations',raw);save('summary',summary);save('bootstrap',uncertainty);save('predictions',pred)
    print('Frozen performance comparisons:',sum(bool(p['passed']) for p in pred),'of',len(pred),'passed.')

if __name__=='__main__':main()
