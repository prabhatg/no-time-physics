"""Reproduce source evolution, apply physical basis rotation and propagate timed apparatus."""
from base import *
from itertools import product
from scipy.linalg import expm
import numpy as np
def apparatus(ring,arm,hop,start):
    # Local clock excitation traverses a ring; echo traverses each edge and is reflected once.
    arrivals=[]; flips=[]
    for length,optical in [(ring,False),(arm,True)]:
        x=0;direction=1; stamp=start
        while True:
            x+=direction;stamp+=hop
            if optical and x==length:direction=-1;flips.append(stamp)
            if optical and x==0:break
            if not optical and x==length:break  # final edge returns to start
        arrivals.append(stamp)
    return arrivals[0],arrivals[1],flips[0]
def joint(out):
    c=config(); std=read('G92_standards.csv'); hop=(int(std[0]['returned'])-int(std[0]['emitted']))//2
    b=read('T42_calibration.csv');g,h=[(float(x['upper'])-float(x['lower']))/2 for x in b]
    H=np.array([[0,g,0],[g,0,h],[0,h,0]])
    t32=[r for r in read('T32_source_ledger.csv') if r['case']=='normal']
    p=float(t32[0]['energy_after'])/sum(float(r['energy_after']) for r in t32)
    start=c['emitted']; stamps=[];paths=[]
    for label,(ring,arm) in enumerate(zip(c['ring'],c['radial'])):
        end,echo,turn=apparatus(ring,arm,hop,start);stamps.append((end-start,echo-start))
        paths.append(dict(branch=['vac','rail0','rail1'][label],ring_stages=ring,one_way_links=arm,emitted=start,clock_reunion=end,mirror_turn=turn,echo_reunion=echo,A_ticks_per_hop=hop))
    write(out,'routes.csv',paths)
    checkrows=[];bins=[];outcomes=[];d={};budgets=[]
    paulis={'Z':np.diag([1,-1]),'X':np.array([[0,1],[1,0]]),'Y':np.array([[0,-1j],[1j,0]])}
    for cut in c['cuts_pi']:
        propagated=expm(-1j*H*cut*math.pi)@np.array([1,0,0]);Q=abs(propagated[-1])**2
        m=float(abs(propagated[1])**2); srcmom=-m-Q; qwork=float(-np.vdot(propagated,H@propagated).real)
        budgets.append(dict(cut_pi=cut,source_momentum=float(srcmom),mediator_momentum=m,receiver_momentum=float(Q),
            source_kinetic=float(-srcmom/8),receiver_kinetic=float(Q/4),switch_off_work=qwork,
            ring_excitation_energy=1,opposed_probe_pair_energy=2,left_mirror_impulse=-2,right_mirror_impulse=2,
            ideal_fixed_support_work=0,pointer_internal_energy_change=0))
        for source in ('plus','minus','quadrature','marked'):
            angle={'plus':0.,'minus':math.pi,'quadrature':math.pi/2,'marked':0.}[source]
            spin=np.zeros((2,2),complex);spin[0,0]=math.sqrt(p);spin[1,int(source=='marked')]=np.exp(1j*angle)*math.sqrt(1-p)
            for basis,op in paulis.items():
                _,ev=np.linalg.eigh(op);probs=(np.abs(ev.T.conj()@spin)**2).sum(axis=1)*Q
                weights=np.array([1-Q,probs[1],probs[0]]);case=f'{cut:g}_{source}_{basis}'
                def moment(pairs):
                    mp=sum(w*stamps[i][0] for w,i,j in pairs);me=sum(w*stamps[j][1] for w,i,j in pairs)
                    return mp,me,sum(w*(stamps[i][0]-mp)*(stamps[j][1]-me) for w,i,j in pairs)
                shared=[(w,i,i) for i,w in enumerate(weights)]
                independent=[(w*v,i,j) for (i,w),(j,v) in product(enumerate(weights),repeat=2)]
                mp,me,cov=moment(shared); _,_,ind=moment(independent)
                # Separate centered noises with the measured marginals added to the fitted means.
                noise=sum(w*v*(stamps[i][0]-mp)*(stamps[j][1]-me) for (i,w),(j,v) in product(enumerate(weights),repeat=2))
                wdiag=Q*(np.abs(ev.T.conj())**2@np.array([p,1-p]))[::-1];rival=(1-Q)*stamps[0][1]+sum(x*y[1] for x,y in zip(wdiag,stamps[1:]))
                data=dict(weight_vac=weights[0],weight_0=weights[1],weight_1=weights[2],period=mp,echo=me,period_change=mp-stamps[0][0],echo_change=me-stamps[0][1],cov=cov,independent_cov=ind,independent_noise_cov=noise,diagonal_source_echo=rival)
                outcomes+=record(case,**data);d[case]=data
                for mode,entries in [('shared',shared),('independent',independent)]:
                    for w,i,j in entries:bins.append(dict(case=case,model=mode,clock_reunion=start+stamps[i][0],echo_reunion=start+stamps[j][1],probability=float(w)))
    time_checks=[(f'branch {i} local return stamps',max(abs(stamps[i][0]-hop*c['ring'][i]),abs(stamps[i][1]-2*hop*c['radial'][i])),'<=',1e-10) for i in range(3)]
    check(out,outcomes,time_checks+[('phase sensitive light record',abs(d['1_plus_X']['echo']-d['1_marked_X']['echo']),'>=',1),('separate fluctuations fail',max(abs(v['cov']) for v in d.values()),'>=',5),('classical Z fit',max(abs(v['echo']-v['diagonal_source_echo']) for k,v in d.items() if k.endswith('_Z')),'<=',1e-10)])
    write(out,'joint_bins.csv',bins);write(out,'probe_budget.csv',budgets)
    figure(out,'Radar echo change after degenerate-rail analysis','Mean A clock ticks relative to the empty routing switch',[(k,v['echo_change']) for k,v in d.items() if k in ['1_plus_Z','1_plus_X','1_minus_X','1_marked_X','1_quadrature_Y']])
if __name__=='__main__':joint(sys.argv[1])
