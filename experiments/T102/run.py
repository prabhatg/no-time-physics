"""Replay registered B31 observations and time-bin readouts."""
import csv
import json
from pathlib import Path
import numpy as np
from quantum import verify
from instrument import grid,sample,means,predict,NAMES

ROOT=Path(__file__).resolve().parent
CFG=json.loads((ROOT/'inputs/cases.json').read_text())
KEY=CFG['experiment']
CASES={'T102':['held','short','weak','strong','transparent','pad_off'],
       'T103':['held','short','weak','strong','transparent'],
       'T104':['held','short','weak','strong','rate_off'],
       'G166':['held','weak','strong','transparent','pad_off'],
       'G167':['held','short']}
BASE=['case','d','eta','p','home_yield','bypass_yield','miss_trigger','timeout','home_misses',
      'home_converted','bypass_converted','trigger_yield','closure_error','trigger_check']
def csvfile(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,'.14g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})

def plot(rows,bins):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'svg.hashsalt':KEY,'svg.fonttype':'none','font.size':9})
    fig,ax=plt.subplots(figsize=(7.2,3.8),layout='constrained')
    if KEY=='T102':
        h=[b for b in bins if b['case']=='held']
        for k in ['trigger','home','bypass']:
            ax.plot([b['t_hi'] for b in h],[b[k] for b in h],label=k)
        ax.set(xlabel='Counter trigger time (generator units)',ylabel='Probability per half-unit bin')
    elif KEY in ('T103','T104'):
        h=rows[0]
        pos=np.arange(3)
        for offs,kind in [(-.18,'pooled'),(.18,'mean_bin')]:
            ax.bar(pos+offs,[h['full_'+kind+'_'+c] for c in NAMES],width=.36,label=kind.replace('_',' '))
        ax.axhline(.01,color='black',ls='--',label='0.01 bound')
        ax.set_xticks(pos,['Clock A','Clock B','Exchange'])
        ax.set_ylabel('Absolute complex error')
    elif KEY=='G166':
        labs=[r['case'] for r in rows]
        ax.plot(labs,[r['meter_work'] for r in rows],'o-',label='Meter work')
        ax.plot(labs,[r['total_energy_change'] for r in rows],'x--',label='Terminal energy change')
        ax.set_ylabel('Energy per launch')
    else:
        for k in ('tagged','inverse','counter'):
            ax.bar(k,rows[0][k+'_estimate'],label=k)
        ax.axhline(6,color='black',ls='--',label='Prepared increment')
        ax.set_ylabel('Inferred extra lattice sites')
    ax.set_title(KEY+' · '+CFG['title'],fontsize=11)
    ax.legend(frameon=False,fontsize=8)
    ax.grid(axis='y',alpha=.25)
    fig.savefig(ROOT/'figure.svg',metadata={'Date':None})
    plt.close(fig)
def run():
    numerical=verify()
    assert numerical<1e-9
    cache={}
    def get(c,order=4):
        par=(c['d'],c['eta'],c['p'],c['transparent'],order)
        if par not in cache: cache[par]=sample(c,order,ledger=(KEY=='G166'))
        return cache[par]
    rows=[]
    bins=[]
    for c in CFG['cases']:
        if c['case'] not in CASES[KEY]: continue
        measured=get(c)
        row,table=means(measured,c,4)
        assert row['closure_error']<1e-8 and min(row[k] for k in ['home_yield','bypass_yield','miss_trigger','timeout'])>=0
        if KEY in ('T103','T104'):
            dcal=12 if KEY=='T103' else c['d']
            calibration=get(dict(c,d=dcal))
            pr,extra=predict(measured,calibration,c,c['d']-dcal,4)
            row.update(pr)
            for b,e in zip(table,extra): b.update(e)
            row.update(home_prediction_error=abs(row['home_yield']-pr['predicted_home']),bypass_prediction_error=abs(row['bypass_yield']-pr['predicted_bypass']))
            row['joint_transfer_pass']=int(row['full_bin_pass'] and row['full_pooled_pass'] and row['home_prediction_error']<.01 and row['bypass_prediction_error']<.01)
        if KEY=='G166':
            assert abs(row['energy_residual'])<1e-8 and row['work_crosscheck']<1e-9
        rows.append(row)
        bins.extend(table)
    details={'T102':['home_mean_t','bypass_mean_t','blank_mean_t','counter_mean_t','uniform_time_rival_home','uniform_time_difference'],
             'T103':[],'T104':['R00','R10','R01','R11','yield_span','B_excited_home','B_excited_global','home_mean_t','bypass_mean_t','blank_mean_t'],
             'G166':['battery_change','pointer_change','deposit_heat','recharge_work','record_entropy','meter_work','offdiagonal_work','work_crosscheck','total_energy_change','energy_residual']+
                    ['delta_'+k for k in ('carrier','support','controller','store','contact','travel_clock','home_clock')],
             'G167':['tagged_mean_t','inverse_weighted_tagged_mean_t','counter_mean_t']}
    if KEY in ('T103','T104'):
        for l in ('full','excess'):
            details[KEY]+=[l+'_'+s for s in ('eligible_bins','missing_bins','pooled_pass','bin_pass')]
            details[KEY]+=[l+'_'+a+'_'+k for k in NAMES for a in ('pooled','max_bin','mean_bin','read_re','read_im','pred_re','pred_im')]
        details[KEY]+=['predicted_home','predicted_bypass','home_prediction_error','bypass_prediction_error','joint_transfer_pass']
    if KEY=='G167':
        for k,col in [('tagged','tagged_mean_t'),('inverse','inverse_weighted_tagged_mean_t'),('counter','counter_mean_t')]:
            r0,r1=rows
            gap=r0[col]-r1[col]
            for r in rows:
                for n,val in [('estimate',gap),('signed_error',gap-6),('equal_latency_shift',(r0[col]+3)-(r1[col]+3)-gap),
                              ('unequal_latency_shift',(r0[col]+2)-r1[col]-gap)]:
                    r[k+'_'+n]=val
            details[KEY]+=[k+'_'+s for s in ('estimate','signed_error','equal_latency_shift','unequal_latency_shift')]
    fields=BASE+details[KEY]
    # Independent integration refinement on held output. Primary table always uses order four.
    c=CFG['cases'][0]
    alt=get(c,6)
    high,_=means(alt,c,6)
    diff=[abs(rows[0][s]-high[s]) for s in ('home_yield','bypass_yield','miss_trigger','timeout','home_converted','bypass_converted')]
    if KEY in ('T103','T104'):
        dcal=12 if KEY=='T103' else c['d']
        refined,_=predict(alt,get(dict(c,d=dcal),6),c,c['d']-dcal,6)
        diff.extend(abs(refined[s]-rows[0][s]) for s in refined if 'pooled_' in s or 'mean_bin_' in s)
    if KEY=='G166': diff.append(abs(rows[0]['meter_work']-high['meter_work']))
    if KEY=='G167': diff.append(abs(rows[0]['tagged_mean_t']-high['tagged_mean_t']))
    assert max(diff)<1e-6
    csvfile('checks.csv',[dict(dense_propagator_error=numerical,held_quadrature_max_difference=max(diff),
                              max_trace_error=max(r['closure_error'] for r in rows))])
    csvfile('observations.csv',[{k:r[k] for k in fields} for r in rows])
    csvfile('arrival_bins.csv',bins)
    plot(rows,bins)
if __name__=='__main__': run()
