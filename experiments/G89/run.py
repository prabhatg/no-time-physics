"""Evaluate held-out operational extents and compare independently against exact response laws."""
import csv
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import numpy as np
from material_route import CAPACITY,SPECIES,devices,fly

def store(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader()
        for r in rows:w.writerow({k:f'{v:.15g}' if isinstance(v,(float,np.floating)) else v for k,v in r.items()})

def get_theta():
    with open('G88_calibration.csv',newline='') as f:return float(next(csv.DictReader(f))['angle'])

def means(readouts):
    # This is the complete estimator input: it knows only endpoint joint readouts.
    return {k:np.arange(len(v))@v.sum(axis=1) for k,v in readouts.items()}

def tv(a,b):return np.sum(abs(a-b))/2

def source_possibilities(fuel):
    # Source-local ticks are ordered. No rule relates a returning event to a
    # particular tick. Exhaust all admissible placements explicitly.
    tick_events=[f'tick{i+1}' for i in range(fuel)]
    return [(j,','.join(['launch',*tick_events[:j],'reunion',*tick_events[j:]])) for j in range(fuel+1)]

def main():
    theta=get_theta(); entries=devices()
    bank={}; emission={}; comparisons=[]; reader=[]; result=[]; checks=[]; source=[]; budget=[]
    ordinary=('reference','L3_wait0','L3_wait7','L3_wait4','L4_wait2','zero','AB','BC','ADC','ABC','CBA','ABC_relabelled')
    for d in entries:
        bank[d.name]={}
        for species in SPECIES:
            j=fly(d,species,theta)
            bank[d.name][species]=j
            p=j.sum(axis=1)
            # The evaluator independently knows the number and type of physical response
            # stages. The reader does not. The composite case has two stages in one edge.
            links=2*(d.hidden_links+(1 if d.name=='double_micro' else 0))
            turns=len(d.bank)
            stages=links+turns
            mandatory=stages+((links + sum(x=='linklike' for x in d.bank)) if species=='matter' else 0)
            weights=[Fraction(comb(stages,x),2**stages) for x in range(stages+1)]
            p_oracle=np.zeros(CAPACITY)
            for i,mass in enumerate(weights):p_oracle[mandatory+i]=float(mass)
            root=np.exp(2j*theta)
            predicted=(1-(root**mandatory*((1+root)/2)**stages).real)/2
            report=float(j[:,1].sum())
            from_count=p@np.sin(theta*np.arange(CAPACITY))**2
            counted=np.arange(CAPACITY)@p
            expected_mean=mandatory+.5*stages
            interr=0.
            if stages<=12:
                enum=np.zeros(CAPACITY)
                for bits in product((0,1),repeat=stages):enum[mandatory+sum(bits)]+=1/2**stages
                interr=max(abs(enum-p))
            comparisons.append(dict(case=d.name,species=species,mean_count=counted,exact_count=expected_mean,
                                    phase_mark=report,phase_from_count=from_count,phase_from_pgf=predicted,
                                    full_pmf_error=max(abs(p-p_oracle)),small_enumeration_error=interr,
                                    phase_conditional_error=sum(abs(j[:,1]-p*np.sin(theta*np.arange(CAPACITY))**2))))
            for n in np.flatnonzero(p>0):
                reader.append(dict(case=d.name,species=species,clock_count=n,clear=j[n,0],mark=j[n,1]))
            max_count=mandatory+stages
            energy=.01*counted
            budget.append(dict(case=d.name,species=species,clock_levels=CAPACITY,initial_tokens=CAPACITY,
                               max_tokens_spent=max_count,expected_spent=counted,ready_energy=.01*CAPACITY-energy,
                               spent_energy=energy,clock_token_energy=.15,detour_bits=stages))
    reference=means(bank['reference'])
    scale=reference['matter']-reference['light']
    for d in entries:
        m=means(bank[d.name])
        extent=(m['matter']-m['light'])/scale
        result.append(dict(case=d.name,light_clock=m['light'],matter_clock=m['matter'],difference=m['matter']-m['light'],
                           ruler_extent=extent,builder_link_count=d.hidden_links,endpoint_cells=len(d.bank)))
    pairs=[]
    for a,b,why in [('L3_wait0','L3_wait7','equal_extent_distinct_material_latency'),
                    ('L3_wait4','L4_wait2','equal_light_ordinary'),('imitator_L3','imitator_L4','dual_probe_blind'),
                    ('ordinary_micro','double_micro','hidden_internal_stages'),('ABC','CBA','reciprocal'),
                    ('ABC','ABC_relabelled','abstract_vertex_names')]:
        for probe in SPECIES:
            pairs.append(dict(pair=why,first=a,second=b,species=probe,complete_joint_tv=tv(bank[a][probe],bank[b][probe])))
    def add(label,v,op,t):
        checks.append(dict(test=label,value=v,relation=op,threshold=t,passed=v<t if op=='<' else v>t))
    def D(label,s):return next(r['complete_joint_tv'] for r in pairs if r['pair']==label and r['species']==s)
    ext={r['case']:r['ruler_extent'] for r in result}
    add('ordinary_extent',max(abs(r['ruler_extent']-r['builder_link_count']) for r in result if r['case'] in ordinary),'<',1e-10)
    add('ordinary_equal_light',D('equal_light_ordinary','light'),'<',1e-12)
    add('ordinary_matter_distinguishes',D('equal_light_ordinary','matter'),'>',.2)
    add('imitator_all_accessible_distributions',max(D('dual_probe_blind',s) for s in SPECIES),'<',1e-12)
    add('micro_all_accessible_distributions',max(D('hidden_internal_stages',s) for s in SPECIES),'<',1e-12)
    add('reciprocity',max(D('reciprocal',s) for s in SPECIES),'<',1e-12)
    add('vertex_relabel',max(D('abstract_vertex_names',s) for s in SPECIES),'<',1e-12)
    add('through_path_additivity',abs(ext['AB']+ext['BC']-ext['ABC']),'<',1e-10)
    add('shorter_competing_path',ext['ABC']-ext['ADC'],'>',.5)
    add('fixed_extent_changed_dwell',abs(ext['L3_wait0']-ext['L3_wait7']),'<',1e-10)
    add('independent_phase_characteristic_function',max(abs(r['phase_mark']-r['phase_from_pgf']) for r in comparisons),'<',1e-10)
    add('histogram_to_phase',max(abs(r['phase_mark']-r['phase_from_count']) for r in comparisons),'<',1e-10)
    add('conditional_phase_joint',max(r['phase_conditional_error'] for r in comparisons),'<',1e-10)
    add('clock_exact_pmf',max(r['full_pmf_error'] for r in comparisons),'<',1e-10)
    add('small_integer_histories',max(r['small_enumeration_error'] for r in comparisons),'<',1e-10)
    add('analytic_means',max(abs(r['mean_count']-r['exact_count']) for r in comparisons),'<',1e-10)
    add('conservation',max(abs(j.sum()-1) for v in bank.values() for j in v.values()),'<',1e-10)
    for count,events in source_possibilities(7):source.append(dict(source_reading=count,local_events=events))
    for name,rows in [('readouts',reader),('extent',result),('kernels',comparisons),('pairs',pairs),('source_clock',source),
                      ('resources',budget),('checks',checks),('calibration',[dict(reference='reference',reference_difference=scale,phase_angle=theta)])]:
        store(name,rows)
    print(f'{sum(x["passed"] for x in checks)}/{len(checks)} comparisons passed.')
if __name__=='__main__':main()
