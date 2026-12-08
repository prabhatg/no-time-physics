"""Recompute the registered observation table and figure from the frozen inputs."""
import csv
import json
from pathlib import Path
import numpy as np
from model import energy, measure, ranging

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT/'inputs'/'cases.json').read_text())
KEY = CONFIG['experiment']
YIELD = ['return_yield','miss_yield','return_elastic','return_converted','miss_elastic','miss_converted','converted_yield']
STATES = [prefix+state+suffix for prefix,suffix in [('R_',''),('pop_','_given_return')] for state in ('00','10','01','11')]
PHASES = [part+'_'+clock for clock in ('A','B','pair') for part in ('real','imag','visibility','phase','target_real','target_imag','error','fixed_cal_error')]
ENERGY = ['carrier_kinetic','support_kinetic','controller_energy','stored_energy','total_energy_delta',
          'carrier_quasimomentum','support_quasimomentum','total_quasimomentum_delta',
          'calorimeter_left','calorimeter_right','field_x','field_x_finite_difference','field_check','analytic_carrier_check']


def observations():
    if KEY == 'G147':
        return [ranging(x) for x in (0.,1.5,3.,4.)]
    rows = []
    for case in CONFIG['cases']:
        raw, reflected, transmitted = measure(case)
        details={'T82':STATES+['yield_span','excited_B_given_return'],
                 'T83':['tau_ref','reference_check']+PHASES,
                 'T84':['tau_ref','reference_check']+PHASES+STATES+['yield_span','excited_B_given_return','pass_all_bound'],
                 'G146':ENERGY}
        if KEY=='G146':
            energy(raw,reflected,transmitted)
        keys=list(case)+YIELD+details[KEY]+['amplitude_check','flux_error','model_fringe_check']
        rows.append({key:raw[key] for key in keys})
    return rows


def check(rows):
    if KEY == 'G147':
        for row in rows:
            assert max(row[key] for key in ('absolute_error','one_k_ambiguity','linear_phase_ambiguity','calibration_check')) < 1e-10
            assert row['second_k_separation'] > .1
        return
    for row in rows:
        assert max(row[key] for key in ('amplitude_check','flux_error','model_fringe_check')) < 1e-10
        if 'reference_check' in row:
            assert row['reference_check'] < 1e-8
        if KEY=='G146':
            assert max(abs(row[key]) for key in ('total_energy_delta','total_quasimomentum_delta','analytic_carrier_check')) < 1e-10
            assert row['field_check'] < 1e-8
    # Physical criteria are retained as observations even if the proposed law fails.


def plot(rows):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'svg.hashsalt':KEY,'font.size':9,'svg.fonttype':'none'})
    fig,ax=plt.subplots(figsize=(7.1,3.8),layout='constrained')
    if KEY=='G147':
        for key,label in [('inferred','Contact-calibrated'),('blind_range','Ignoring contact phase')]:
            ax.plot([r['length'] for r in rows],[r[key] for r in rows],marker='o',label=label)
        ax.set(xlabel='Prepared line length (lattice units)',ylabel='Inferred length (lattice units)')
    else:
        settings=[r['case'].replace('_',' ') for r in rows]
        titles={'T82':('Launch fraction',[('return_elastic','Elastic return'),('return_converted','Converted return'),('miss_yield','Bypass')]),
                'T83':('Absolute complex fringe error',[('error_A','Material A'),('error_B','Material B')]),
                'T84':('Absolute complex fringe error',[('error_A','Material A'),('error_B','Material B'),('error_pair','Exchange')]),
                'G146':('Signed acceleration per launch (model units)',[('field_x','Full source'),('field_x_finite_difference','Potential derivative')])}
        ylabel,curves=titles[KEY]
        for key,label in curves:
            ax.plot(settings,[r[key] for r in rows],marker='o',label=label)
        if KEY in ('T83','T84'):
            ax.axhline(.01,color='black',ls='--',lw=1,label='Reunion bound')
        ax.tick_params(axis='x',rotation=23)
        ax.set_ylabel(ylabel)
    ax.set_title(KEY+' · '+{'T82':'Return and bypass probabilities','T83':'Two continuously running standards',
                            'T84':'The held-out common-interval test','G146':'Field of the sorted energy increments',
                            'G147':'Range from two phase records'}[KEY])
    ax.legend(frameon=False,fontsize=8)
    ax.grid(axis='y',alpha=.25)
    fig.savefig(ROOT/'figure.svg',metadata={'Date':None})
    plt.close(fig)


if __name__=='__main__':
    rows=observations()
    check(rows)
    with (ROOT/'observations.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,'.14g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})
    plot(rows)
