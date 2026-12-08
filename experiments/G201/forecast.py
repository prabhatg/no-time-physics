"""Forecast executable: sandbox needs no microscopic evaluator or device parameters."""
from pathlib import Path
import numpy as np
from io45 import load,save,table,make_row
from population import setup,pairs,triples,macro,equilibrium
# Probe adapters are physically supplied readout laws. Their forecast functions
# never call their apparatus implementations or access held device.json.

def output(case,world,model,name,values):
    return [make_row(case,world,model,k,v) for k,v in zip(name,values)]

def forecast(exp,case,c,q,design):
    from instruments import predicted_clocks,echo_formula,material_formula
    name=case['name'];ini,K,E=setup(case)
    rows=[]
    if exp=='T138':
        from arrivals import forecast_arrival
        for model in ('finite','fixed_reservoir'):
            b=forecast_arrival(case,q,model=='fixed_reservoir')
            rows.extend(binrows(name,model,b))
        return rows
    if exp=='G201':
        p=equilibrium(case,q)
        for world in design['worlds']:
            for model in ('pair_geometry','three_bond_geometry'):
                cal=c if model=='three_bond_geometry' else {k:v for k,v in c.items() if k!='hot_triple'}
                vec=np.array(list(p.values()))
                L0=np.array([material_formula(s,cal,world,model=='three_bond_geometry',0.) for s in p])
                Lf=np.array([material_formula(s,cal,world,model=='three_bond_geometry',design['forces'][1]) for s in p])
                mu=vec@L0
                rows+=output(name,world,model,['mean_span','span_variance','loaded_span','compliance'],
                             [mu,vec@(L0-mu)**2,vec@Lf,vec@(Lf-L0)/design['forces'][1]])
        return rows
    for model in (('finite','fixed_reservoir') if exp!='T139' else ('cold_speed','pair_geometry','three_bond_geometry')):
        fixed=model=='fixed_reservoir'
        p,blocked=macro(case,q,fixed);vec=np.array(list(p.values()))
        if exp=='T137':
            x=np.array([predicted_clocks(s,c) for s in p]);avg=vec@x
            rows+=output(name,'standard',model,['acoustic_omega','exchange_gap','spin_at_first_zero'],avg)
        elif exp=='G202':
            u=np.array([E+pairs(s) for s in p]);mean=vec@u
            # Infinite bath's signed transfer follows pair formation while its
            # reading electrode is maintained at its initial population.
            occ=case['initial_bath']/K if fixed else mean/K
            vals=[mean-case['initial_bath'],occ,vec@(u-mean)**2,blocked]
            rows+=output(name,'standard',model,['bath_heat','charged_cell_read','heat_variance','capacity_blocked'],vals)
        else:
            tim,amp=np.array([echo_formula(s,c) for s in p]).T
            for world in design['worlds']:
                if model=='cold_speed':length=tim*c['unit_bond']/c['cold_pulse_time']/2
                else:
                    cal=c if model=='three_bond_geometry' else {k:v for k,v in c.items() if k!='hot_triple'}
                    length=np.array([material_formula(s,cal,world,model=='three_bond_geometry',0.) for s in p])
                rows+=output(name,world,model,['wall_return','wall_amplitude','direct_span'],[vec@tim,vec@amp,vec@length])
    return rows

def binrows(case,model,bins):
    rows=[]
    for k,v in enumerate(bins):
        for j,l in enumerate(('home','rotor_mass','spin_mass','exchange_mass')):
            rows.append(make_row(case,'standard',model,f'{l}@{k+1}',v[j]))
    rows.append(make_row(case,'standard',model,'timeout',1-sum(bins[:,0])))
    return rows

def run():
    exp=Path('id.txt').read_text().strip();plan=load('design.json');cal=load('calibration.json')
    q=cal['oriented_open']/cal['attempts']
    rows=[]
    for case in plan['cases']:rows+=forecast(exp,case,cal,q,plan)
    table('predictions.csv',rows)
if __name__=='__main__':run()
