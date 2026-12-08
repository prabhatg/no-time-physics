from pathlib import Path
import csv
import json
import os
import numpy as np
from model import simulate, verify, LABELS

ROOT=Path(__file__).resolve().parent
cfg=json.loads((ROOT/'inputs'/'cases.json').read_text())
key=cfg['experiment']
energy_names=('carrier','support','controller','store','contact','travel_clock','home_clock')
ports=['home_yield','bypass_yield','survivor','home_misses','home_converted','bypass_converted',
       'home_mean_t','bypass_mean_t','home_converted_mean_t','bypass_converted_mean_t','edge_max']
base=['case','eta','p','d','transparent']
diagonal=[port+'_R'+state for port in ('home','bypass') for state in ('00','10','01','11')]
phase=[str(part)+'_'+c for c in LABELS for part in ('full_real','full_imag','forecast_real','forecast_imag','full_error',
                                'excess_real','excess_imag','excess_forecast_real','excess_forecast_imag','excess_error','fixed_error')]
chosen={'T92':['held','detector_weak','detector_projective','transparent'],
        'T93':['held','weak','strong','rate_off','transparent'],
        'T94':['held','weak','strong','rate_off','transparent'],
        'G156':['held','weak','strong','detector_projective','transparent'],
        'G157':['held','short']}
def write(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,'.14g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})

def draw(rows,arrivals):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'svg.hashsalt':key,'svg.fonttype':'none','font.size':9})
    fig,ax=plt.subplots(figsize=(7,3.7),layout='constrained')
    labs=[r['case'].replace('_',' ') for r in rows]
    if key=='T92':
        h=[r for r in arrivals if r['case']=='held']
        for k,n in [('home','Home'),('bypass','Bypass'),('home_converted','Converted home')]:
            ax.plot([r['t'] for r in h],[r[k] for r in h],label=n)
        ax.set(xlabel='First detection time (generator units)',ylabel='Probability per half-unit bin')
    elif key=='T93':
        for c in LABELS: ax.plot(labs,[r['full_error_'+c] for r in rows],'o-',label=c)
        ax.axhline(.01,color='black',ls='--',label='Bound')
        ax.set_ylabel('Full-flight complex fringe error')
    elif key=='T94':
        for c in ('00','10','01','11'): ax.plot(labs,[r['home_R'+c] for r in rows],'o-',label=c)
        ax.set_ylabel('Home capture probability by input')
    elif key=='G156':
        for c in ('detector_work','total_energy_delta'): ax.plot(labs,[r[c] for r in rows],'o-',label=c.replace('_',' '))
        ax.set_ylabel('Energy per launch (hopping units)')
    else:
        for c in ('tagged','all'):
            ax.bar(c,rows[0][c+'_inferred_delta'],label=c)
        ax.axhline(6,color='black',ls='--',label='Prepared difference')
        ax.set_ylabel('Inferred baseline difference (lattice units)')
    ax.legend(frameon=False,fontsize=8)
    ax.grid(axis='y',alpha=.25)
    ax.set_title(key+' · '+cfg['title'])
    fig.savefig(ROOT/'figure.svg',metadata={'Date':None})
    plt.close(fig)

def run():
    check=verify()
    assert check<1e-9
    rows=[]
    bins=[]
    for case in cfg['cases']:
        if case['case'] not in chosen[key]: continue
        row,records=simulate(case)
        row['independent_propagator_error']=check
        assert row['trace_error']<1e-9 and abs(row['energy_error'])<1e-8
        assert min(x[i] for x in records for i in (2,3,4,5,6))>=0
        rows.append(row)
        for b in records:
            bins.append(dict(case=case['case'],**dict(zip(('step','t','home','home_converted','bypass','bypass_converted','survivor','dark_home','weak_contact_exposure','single_excitation_home',
                         'real_A','imag_A','real_B','imag_B','real_pair','imag_pair'),b))))
    held=rows[0]
    for row in rows:
        row['pass_full_joint']=int(all(row['full_error_'+c]<.01 for c in LABELS))
        row['pass_excess_joint']=int(all(row['excess_error_'+c]<.01 for c in LABELS))
        row['passive_rescale_yield_error']=row['home_yield']-row['p']/held['p']*held['home_yield']
        row['passive_rescale_mean_error']=row['home_mean_t']-held['home_mean_t']
    details={'T92':['passive_rescale_yield_error','passive_rescale_mean_error'],
             'T93':phase+['dark_mean_t','dark_mean_exposure','pass_full_joint','pass_excess_joint'],
             'T94':diagonal+['home_span','bypass_span','survivor_span','B_home_excited','B_global_excited']+
                  [prefix+c for c in LABELS for prefix in ('full_error_','fixed_error_')],
             'G156':['delta_'+c for c in energy_names]+['detector_work','total_energy_delta','energy_error','component_check','stored_survivor'],
             'G157':[]}
    if key=='G157':
        long,short=rows
        for prefix,which in [('tagged','home_converted_mean_t'),('all','home_mean_t')]:
            difference=long[which]-short[which]  # free group velocity v=2; multiplier v/2=1.
            for row in rows:
                row[prefix+'_single_signed_bias']=row[which]-row['d']
                row[prefix+'_inferred_delta']=difference
                row[prefix+'_signed_error']=difference-6
                row[prefix+'_common_latency_residual']=((long[which]+3)-(short[which]+3))-difference
                row[prefix+'_differential_latency_shift']=((long[which]+2)-short[which])-difference
                assert abs(row[prefix+'_common_latency_residual'])<1e-9
                assert abs(row[prefix+'_differential_latency_shift']-2)<1e-9
            details[key].extend(prefix+'_'+val for val in ('single_signed_bias','inferred_delta','signed_error','common_latency_residual','differential_latency_shift'))
    fields=base+ports+details[key]+['trace_error','independent_propagator_error']
    out=[{k:r[k] for k in fields} for r in rows]
    write('observations.csv',out)
    write('arrival_bins.csv',bins)
    draw(rows,bins)
if __name__=='__main__':
    run()
