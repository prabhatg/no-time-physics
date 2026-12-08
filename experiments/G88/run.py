"""Frozen G88 comparisons. Auxiliary benchmark schedules never enter event_model."""
import csv
from collections import Counter
from math import asin, cos, sin, pi, sqrt
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from event_model import Case, RING, KICK, network,schedule,all_schedules,evaluate,joint

def store(file,rows):
    with open(file+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader()
        for r in rows:w.writerow({k:(f'{v:.15g}' if isinstance(v,(float,np.floating)) else v) for k,v in r.items()})

def fixed(name,axes,**kw):
    return Case(name,axes,(1.,)*len(axes),kw.pop('stop',len(axes)),**kw)

def cases():
    return [*(fixed('pure_'+str(n),'X'*n) for n in (0,1,2,3,4,5,7)),
            fixed('XYX','XYX'),fixed('XXY','XXY'),fixed('return_before_last','XXX',stop=2),
            Case('routed_five','XXXXX',(1.,.5,.25,.75,1.),5),
            fixed('entry_blind','XXX',blind_entry=(2,)),
            fixed('exit_blind','XXX',blind_exit=(2,)),
            Case('blind_half','XXX',(1.,1.,.5),3,(2,),(2,)),
            Case('blind_bypass','XXX',(1.,1.,0.),3,(2,),(2,))]

def exact_receipt(word):
    # Gaussian integers preserve both coherent phases exactly; denominator is 17 per hit.
    ar,ai,br,bi=1,0,0,0
    for axis in word:
        if axis=='X':
            ar,ai,br,bi=15*ar+8*bi,15*ai-8*br,15*br+8*ai,15*bi-8*ar
        else:
            ar,ai,br,bi=15*ar-8*br,15*ai-8*bi,15*br+8*ar,15*bi+8*ai
    den=17**(2*len(word))
    assert ar*ar+ai*ai+br*br+bi*bi==den
    return br*br+bi*bi,den

def calibrate(p):
    return asin(sqrt(p))

def coherent_model(axes,theta):
    # Independent SU(2) product obtained from a single measured angle and supplied relative phases.
    x=np.array([[0,1],[1,0]],complex);y=np.array([[0,-1j],[1j,0]])
    state=np.array([1.,0.],complex)
    for a in axes:state=(cos(theta)*np.eye(2)-1j*sin(theta)*({'X':x,'Y':y}[a]))@state
    return abs(state[1])**2

def pulse_emulator(word,gaps,theta):
    state=np.array([1.,0.],complex)
    for ax,length in zip(word,gaps):
        s=np.array([[0,1],[1,0]],complex) if ax=='X' else np.array([[0,-1j],[1j,0]])
        # Integrated smooth pulse area is theta even when its duration is changed.
        def rhs(t,v):
            pulse=theta*(1-cos(2*pi*t/length))/length
            return -1j*pulse*(s@v)
        sol=solve_ivp(rhs,(0,length),state,method='DOP853',rtol=3e-13,atol=2e-15)
        assert sol.success
        state=sol.y[:,-1]
    return abs(state[1])**2

def main():
    summaries=[]; probability_rows=[]; truth_rows=[]; sort_rows=[]; resources=[]; exact_rows=[]
    result={}; histograms={}; schedule_error=0.; resource_error=0.
    for c in cases():
        graph=network(c,0)
        history=evaluate(c,schedule(graph,0))
        distribution=joint(history)
        norm=sum(distribution.values())
        p=sum(value for (a,b,flag),value in distribution.items() if flag)
        mismatch=sum(value for (a,b,flag),value in distribution.items() if a!=b)
        for (a,b,flag),mass in sorted(distribution.items()):
            probability_rows.append(dict(case=c.name,entry=a,exit=b,receipt=flag,probability=mass))
        variants=set(); maximum=0.
        for spectators in (0,7):
            g=network(c,spectators)
            for seed in range(32):
                order=schedule(g,seed)
                variants.add(order)
                other=joint(evaluate(c,order))
                err=max(abs(distribution.get(k,0)-other.get(k,0)) for k in set(other)|set(distribution))
                maximum=max(err,maximum)
        schedule_error=max(schedule_error,maximum)
        sort_rows.append(dict(case=c.name,scheduled_runs=64,distinct_linearizations=len(variants),max_joint_change=maximum))
        summaries.append(dict(case=c.name,tokens=len(c.axes),before_return=c.stop,retained=p,
                          counter_disagreement=mismatch,normalization=norm))
        result[c.name]=p;histograms[c.name]=distribution
        active=[]
        truth={}
        for branch in history:
            prob=abs(branch.amp)**2
            mass=prob.sum()
            key=(branch.truth_at_return,branch.a_at_return,branch.b_at_return)
            a=truth.setdefault(key,np.zeros(2))
            a+=prob.sum(axis=0)
            active.append(prob.sum(axis=1))
        for key,pair in sorted(truth.items()):
            truth_rows.append(dict(case=c.name,accepted_truth=key[0],entry=key[1],exit=key[2],mass=pair.sum(),retained=pair[1]))
        q=np.sum(active,axis=0)
        ready=.15*q[0]; address=.05*(q[1]+q[2]);token=.10*(q[1]+q[2]);fleet=.02*len(c.axes)*norm
        residual=ready+address+token+fleet-(.15+.02*len(c.axes))
        resources.append(dict(case=c.name,source_tokens=len(c.axes),ring_levels=RING,route_modes=len(c.axes),
                              exit_tags=len(c.axes),delivery_flags=len(c.axes),receipt_bits=1,
                              ready_energy=ready,address_energy=address,ack_token_energy=token,
                              fleet_energy=fleet,total_energy=ready+address+token+fleet,residual=residual))
        resource_error=max(resource_error,abs(residual),abs(norm-1))
        if all(p==1. for p in c.probabilities):
            num,den=exact_receipt(c.axes[:c.stop])
            exact_rows.append(dict(case=c.name,numerator=num,denominator=den,prediction=num/den,observed=p,
                                   error=abs(num/den-p)))
    small=fixed('exhaustive','XX')
    variants=0;ex_error=0.
    target=histograms['pure_2']
    for order in all_schedules(network(small,1)):
        variants+=1
        out=joint(evaluate(small,order))
        ex_error=max(ex_error,max(abs(out.get(k,0)-target.get(k,0)) for k in set(out)|set(target)))
    sort_rows.append(dict(case='two_token_exhaustive_one_spectator',scheduled_runs=variants,
                          distinct_linearizations=variants,max_joint_change=ex_error))
    theta=calibrate(result['pure_1'])
    preds=[]
    p1=result['pure_1']
    for n in (0,1,2,3,4,5,7):
        val=result['pure_'+str(n)]
        preds.append(dict(hits=n,mark=val,coherent=sin(n*theta)**2,dephased=(1-(1-2*p1)**n)/2))
    conditional=[]
    coeff=np.array([1.])
    for chance in (1.,.5,.25,.75,1.):coeff=np.convolve(coeff,[1-chance,chance])
    table=histograms['routed_five']
    for n,mass in enumerate(coeff):
        if not mass:continue
        total=sum(table.get((n,n,b),0) for b in (0,1));q=table.get((n,n,1),0)/total
        conditional.append(dict(hits=n,observer_mass=total,independent_mass=mass,
                                mark_given_counter=q,predicted=sin(n*theta)**2))
    external=[]
    for name,gaps in [('pure_1',(1.,)),('pure_3',(1.,1.,1.)),('pure_3',(2.,2.,2.)),
                      ('pure_2',(3.,3.)),('XYX',(.3,3.1,.8)),('XXY',(.3,3.1,.8))]:
        word=name if name in ('XYX','XXY') else 'X'*len(gaps)
        external.append(dict(case=name,intervals=' '.join(map(str,gaps)),duration=sum(gaps),
                             counted=result[name],free_rotor=sin(theta*sum(gaps))**2,
                             pulsed_emulator=pulse_emulator(word,gaps,theta)))
    checks=[]
    def check(name,v,op,thr):
        checks.append(dict(test=name,value=v,relation=op,threshold=thr,passed=(v<thr if op=='<' else v>thr)))
    check('full_event_schedule_invariance',max(schedule_error,ex_error),'<',1e-11)
    check('resource_and_norm',resource_error,'<',1e-11)
    check('unitarity',max(np.linalg.norm(u.conj().T@u-np.eye(3)) for u in KICK.values()),'<',1e-11)
    check('integer_history_oracle',max(r['error'] for r in exact_rows),'<',1e-11)
    check('healthy_counter_disagreement',max(r['counter_disagreement'] for r in summaries if 'blind' not in r['case']),'<',1e-11)
    check('homogeneous_coherent_prediction',max(abs(r['mark']-r['coherent']) for r in preds),'<',1e-10)
    check('conditional_coherent_prediction',max(abs(r['mark_given_counter']-r['predicted']) for r in conditional),'<',1e-10)
    check('accepted_count_distribution',max(abs(r['observer_mass']-r['independent_mass']) for r in conditional),'<',1e-11)
    check('dephased_heldout_difference',max(abs(r['mark']-r['dephased']) for r in preds if r['hits']>=4),'>',.15)
    check('distinct_count_same_duration',abs(external[2]['counted']-external[3]['counted']),'>',.10)
    check('same_count_duration_relabel',abs(external[2]['counted']-external[1]['counted']),'<',1e-11)
    check('free_rotor_changes_with_duration',abs(external[2]['free_rotor']-external[1]['free_rotor']),'>',.10)
    check('driven_continuous_emulator',max(abs(r['counted']-r['pulsed_emulator']) for r in external),'<',1e-10)
    check('order_swap',abs(result['XYX']-result['XXY']),'>',.02)
    check('ordered_product',max(abs(result[k]-coherent_model(k,theta)) for k in ['XYX','XXY']),'<',1e-10)
    check('return_before_last',abs(result['return_before_last']-result['pure_2']),'<',1e-10)
    check('one_blind_disagreement',1-min(r['counter_disagreement'] for r in summaries if r['case'] in ('entry_blind','exit_blind')),'<',1e-10)
    check('blind_same_counts_different_receipt',abs(result['blind_half']-result['blind_bypass']),'>',.04)
    check('blind_counters_always_show_two',sum(v for case in ('blind_half','blind_bypass') for (a,b,bit),v in histograms[case].items() if (a,b)!=(2,2)),'<',1e-10)
    for label,rows in [('observations',summaries),('joint_readouts',probability_rows),('hidden_evaluator',truth_rows),
                       ('schedule_checks',sort_rows),('resources',resources),('exact_oracle',exact_rows),
                       ('angle_prediction',preds),('routed_counter',conditional),('continuous_comparators',external),
                       ('checks',checks),('calibration',[dict(single_hit_receipt=p1,angle=theta)])]:
        store(label,rows)
    print(sum(q['passed'] for q in checks),'/',len(checks),'checks; exhaustive schedules',variants)
if __name__=='__main__':main()
