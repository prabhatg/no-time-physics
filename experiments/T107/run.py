import numpy as np
from apparatus import EIG,bins,plot,require,save,state


def run():
    data=bins()
    gate=sum(b['home'] for b in data)
    triggered=sum(b['trigger'] for b in data)
    mean=sum(b['home']*b['t_hi'] for b in data)/gate
    rows=[]
    for label in ('physical home','marginal trigger','fixed home mean','home midpoint'):
        mass=np.zeros(2)
        ref=np.zeros(2)
        avg=0.
        for b in data:
            w=b['trigger']*gate/triggered if label=='marginal trigger' else b['home']
            t={'fixed home mean':mean,'home midpoint':(b['t_lo']+b['t_hi'])/2}.get(label,b['t_hi'])
            avg+=w*t/gate
            mass+=w*state(t).diagonal().real
            a,l=np.exp(-1j*t*EIG)
            ref+=w*np.array([abs(a+l)**2,abs(a-l)**2])/4
        orig,flip=mass
        decay=gate-orig-flip
        rows.append(dict(schedule=label,home=gate,nonhome=1-gate,home_decayed=decay,
            home_original=orig,home_converted=flip,converted_given_home=flip/gate,
            decay_given_home=decay/gate,mean_assay_time=avg,
            reference_residual=max(abs(ref-mass)),budget_residual=abs(1-gate+decay+sum(mass)-1)))
    p=rows[0]['home_converted']
    for row in rows:
        q=row['home_converted']
        row['ideal_launches_per_arm_vs_home_3se']=(9*(p*(1-p)+q*(1-q))/(p-q)**2 if q!=p else '')
    save(rows)
    plot([b['t_hi'] for b in data],{'Home capture':[b['home']/gate for b in data],
        'Marginal trigger':[b['trigger']/triggered for b in data]},
        'End of capture bin (generator units)','Conditional probability per half-unit bin',
        'The finite sensor changes which clock ages reach the analyzer')
    require(max(max(r['reference_residual'],r['budget_residual']) for r in rows)<1e-11,'weak budget')
    require(abs(rows[0]['converted_given_home']-rows[1]['converted_given_home'])>1e-6,'selection contrast')


if __name__=='__main__':
    run()
