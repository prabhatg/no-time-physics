"""Exact one-shot reaction law for an independent pre-trigger counter and particle."""
from functools import lru_cache
from math import factorial
import numpy as np
from scipy.linalg import expm
from quantum import Q,B,System,fringe

GAPS=np.array([.2,.65,.45])
NAMES=('A','B','pair')
D=40.

def generator():
    a=np.zeros((5,5))
    for x in range(4):
        up=(12-x)/16
        dn=(4+x)/16 if x else 0.
        a[x,x]=-up-dn
        a[x+1,x]=up
        if x: a[x-1,x]=dn
    return a

@lru_cache(maxsize=4)
def grid(order=4):
    nodes,weights=np.polynomial.legendre.leggauss(order)
    t=(np.arange(80)[:,None]*.5+.25*(1+nodes)).ravel()
    w=np.tile(weights*.25,80)
    a=generator()
    seed=np.eye(5)[:,0]
    f=np.array([((expm(a*z)@seed)[3])*9/16 for z in t])
    end=expm(a*D)@seed
    # Independent Poisson attempt-count mixture with reflecting rejection at zero.
    tick=np.eye(5)+a
    term=np.exp(-D)*seed
    uniform=term.copy()
    for n in range(1,140):
        term=(D/n)*(tick@term)
        uniform+=term
    assert np.max(abs(uniform-end))<1e-12
    assert abs(w@f-end[-1])<1e-9
    return t,w,f,end

def sample(case,order=4,ledger=False):
    model=System(case)
    times,w,hazard,counter=grid(order)
    home=model.pad(-case['d'],-1)
    bypass=model.pad(case['d'],1)
    launch=model.pad(-case['d'],1)
    support=np.sin(np.pi*(np.arange(model.m)+1)/(model.m+1))
    support/=np.linalg.norm(support)
    psi=(launch[:,None,None]*support[None,:,None]*np.array([1.,0.])).reshape(-1,1)
    psi=np.repeat(psi,6,axis=1)
    initial=model.energies(psi)
    terminal=np.zeros(7)
    meter=0.
    offdiag=0.
    grams=[]
    dark=[]
    suscept=[]
    converted=[]
    alpha=1-np.sqrt(1-case['p'])
    previous=0.
    for j,time in enumerate(times):
        psi=model.propagate(psi,time-previous)
        previous=time
        full=psi.reshape(model.n,-1)
        projections=[mode.conj()@full for mode in (home,bypass)]
        histories=[]
        sectors=[]
        response=[]
        for amp in projections:
            amp=amp.reshape(-1,6)
            observed=np.sqrt(case['p'])*amp
            histories.append((observed[:,:4].T @ observed[:,:4].conj())/4)
            sectors.append(np.mean(np.sum(abs(observed[1::2,:4])**2,axis=0)))
            response.append(np.vdot(observed[:,0],observed[:,0]).real)
        grams.append(histories)
        dark.append(response)
        converted.append(sectors)
        amp=projections[0].reshape(-1,6)
        derivative=(amp[:,4]*np.exp(1j*B*time*Q[4])-amp[:,5]*np.exp(1j*B*time*Q[5]))/(2e-4)
        weight=np.vdot(amp[:,0],amp[:,0]).real
        suscept.append(-np.vdot(amp[:,0],derivative).imag/weight if weight>1e-24 else 0.)
        if ledger:
            projected=[np.outer(mode,amp).reshape(-1,6) for mode,amp in zip((home,bypass),projections)]
            proj=projected[0]+projected[1]
            after=(model.energies(psi-alpha*proj)+case['p']*(model.energies(projected[0])+model.energies(projected[1])))
            factor=w[j]*hazard[j]
            terminal+=factor*after
            meter+=factor*(sum(after)-model.total(psi))
            def haction(state):
                return model.h0@state+(model.tag+B*Q+.85)*state
            r=(psi-proj)[:,:4]
            offdiag+=factor*(-2*alpha*np.vdot(r,haction(proj)[:,:4]).real/4
                        -2*case['p']*np.vdot(projected[0][:,:4],haction(projected[1])[:,:4]).real/4)
    if ledger:
        final=model.propagate(psi,D-previous)
        terminal+=sum(counter[:-1])*model.energies(final)
    return dict(grams=np.array(grams),dark=np.array(dark),tau=np.array(suscept),converted=np.array(converted),
                delta=terminal-initial,meter=meter,offdiag=offdiag)

def means(sample,case,order):
    t,w,hazard,end=grid(order)
    mu=w*hazard
    g=sample['grams']
    portmass=np.trace(g,axis1=-2,axis2=-1).real
    home,bypass=portmass.T
    blank=1-home-bypass
    trigger=mu.sum()
    totals=np.array([mu@home,mu@bypass,mu@blank,sum(end[:-1])])
    answer=dict(case,home_yield=totals[0],bypass_yield=totals[1],miss_trigger=totals[2],timeout=totals[3],
                home_misses=1-totals[0],trigger_yield=trigger,closure_error=abs(totals.sum()-1),trigger_check=abs(trigger-end[-1]))
    def mean(values,weights):
        den=sum(weights)
        return np.dot(values,weights)/den if den>1e-17 else -1.
    for side,values in [('home',home),('bypass',bypass),('blank',blank)]:
        answer[side+'_mean_t']=mean(t,mu*values)
    answer['counter_mean_t']=mean(t,mu)
    answer['uniform_time_rival_home']=trigger*(w@home)/D
    answer['uniform_time_difference']=totals[0]-answer['uniform_time_rival_home']
    answer['home_converted']=mu@sample['converted'][:,0]
    answer['bypass_converted']=mu@sample['converted'][:,1]
    tag=sample['converted'][:,0]
    answer.update(tagged_mean_t=mean(t,mu*tag),inverse_weighted_tagged_mean_t=mean(t,w*tag),
                  counter_x=end@np.arange(5),battery_change=-(end@np.arange(5)),pointer_change=end@np.arange(5),
                  deposit_heat=end@np.arange(5),recharge_work=end@np.arange(5),
                  record_entropy=-sum(v*np.log(v) for v in totals if v>0))
    for idx,state in enumerate(('00','10','01','11')):
        answer['R'+state]=mu@(4*g[:,0,idx,idx].real)
    answer['yield_span']=np.ptp([answer['R'+s] for s in ('00','10','01','11')])
    answer['B_excited_home']=((answer['R01']+answer['R11'])/(4*totals[0]) if totals[0]>0 else -1.)
    # Evaluate B excitations after all three terminal outcomes plus the untriggered counter.
    diag=np.diagonal(g,axis1=-2,axis2=-1).real
    bhome,bpass=(diag[:,:,2]+diag[:,:,3]).T
    answer['B_excited_global']=mu@(bhome+bpass+(.5-bhome-bpass))+.5*sum(end[:-1])
    answer.update(meter_work=sample['meter'],offdiagonal_work=sample['offdiag'],
                  work_crosscheck=abs(sample['meter']-sample['offdiag']),
                  energy_residual=sum(sample['delta'])-sample['meter'],total_energy_change=sum(sample['delta']))
    for name,value in zip(('carrier','support','controller','store','contact','travel_clock','home_clock'),sample['delta']):
        answer['delta_'+name]=value
    bins=[]
    for i in range(80):
        sl=slice(i*order,(i+1)*order)
        factor=mu[sl]
        bins.append(dict(case=case['case'],t_lo=i*.5,t_hi=(i+1)*.5,home=factor@home[sl],bypass=factor@bypass[sl],
                         blank=factor@blank[sl],trigger=sum(factor),home_converted=factor@tag[sl],
                         bypass_converted=factor@sample['converted'][sl,1]))
    return answer,bins

def predict(sample,calibration,case,offset,order):
    t,w,hazard,_=grid(order)
    mu=w*hazard
    n=len(mu)
    pad=int(round(offset/.5))*order
    def lag(a):
        if not pad: return a.copy()
        return np.concatenate([np.zeros_like(a[:pad]),a[:-pad]],axis=0)
    dark=lag(calibration['dark'])
    tau=lag(calibration['tau'])
    true=sample['grams'][:,0]
    true_weight=np.trace(true,axis1=1,axis2=2).real
    true_pairweight=(true[:,1,1]+true[:,2,2]).real
    numerators=2*np.column_stack([true[:,1,0]+true[:,3,2],true[:,2,0]+true[:,3,1],true[:,2,1]])
    denom=np.column_stack((true_weight,true_weight,true_pairweight))
    def ratio(a,b):
        return np.divide(a,b,out=np.zeros_like(a,dtype=complex),where=b>1e-23)
    result=dict(predicted_home=mu@dark[:,0],predicted_bypass=mu@dark[:,1])
    bin_records=[]
    for corrected,label in ((False,'full'),(True,'excess')):
        obs=numerators*np.exp(1j*np.outer(B*t,GAPS)) if corrected else numerators
        target=np.exp(-1j*np.outer(tau+(0 if corrected else B*t),GAPS))
        predicted_n=dark[:,[0]]*target
        obs_cond=ratio(mu@obs,mu@denom)
        pred_cond=ratio(mu@predicted_n,np.repeat(result['predicted_home'],3))
        wb=(mu[:,None]*denom).reshape(80,order,3).sum(axis=1)
        wtrue=(mu*true_weight).reshape(80,order).sum(axis=1)
        wpred=(mu*dark[:,0]).reshape(80,order).sum(axis=1)
        obin=ratio((mu[:,None]*obs).reshape(80,order,3).sum(axis=1),wb)
        pbin=ratio((mu[:,None]*predicted_n).reshape(80,order,3).sum(axis=1),wpred[:,None])
        err=abs(obin-pbin)
        err[wpred<1e-23,:]=2.
        eligible=wtrue>=1e-6
        result[label+'_eligible_bins']=int(sum(eligible))
        result[label+'_missing_bins']=int(sum(eligible & (wpred<1e-23)))
        for j,clock in enumerate(NAMES):
            pooled=abs(obs_cond[j]-pred_cond[j])
            worst=np.max(err[eligible,j])
            avg=np.average(err[eligible,j],weights=wb[eligible,j])
            for stem,value in [('pooled',pooled),('max_bin',worst),('mean_bin',avg),
                               ('read_re',obs_cond[j].real),('read_im',obs_cond[j].imag),
                               ('pred_re',pred_cond[j].real),('pred_im',pred_cond[j].imag)]:
                result[label+'_'+stem+'_'+clock]=value
        if label=='full':
            for i in range(80):
                r=dict(eligible=int(eligible[i]),dark_predicted_mass=wpred[i])
                for j,c in enumerate(NAMES):
                    for name,val in [('re',obin[i,j].real),('im',obin[i,j].imag),('forecast_re',pbin[i,j].real),
                                     ('forecast_im',pbin[i,j].imag),('error',err[i,j])]:
                        r[c+'_'+name]=val
                bin_records.append(r)
        result[label+'_pooled_pass']=int(all(result[label+'_pooled_'+c]<.01 for c in NAMES))
        result[label+'_bin_pass']=int(all(result[label+'_max_bin_'+c]<.01 for c in NAMES))
    return result,bin_records
