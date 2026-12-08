"""Score the independently calibrated devices against the precommitted unclocked predictions."""
import os
for v in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[v]='1'
from pathlib import Path
import argparse
import numpy as np
from common import CASES,STRENGTHS,write,load,sha
from transport import rates,backward
from packet_time import integral


def main(lock,out):
    for line in (lock/'prediction_lock.sha256').read_text().splitlines():
        h,name=line.split()
        if sha(lock/name)!=h:raise ValueError(f'Changed prediction: {name}')
    out.mkdir(exist_ok=True,parents=True)
    forecast={r['case']:r for r in load(lock/'predictions.csv')};cal=load(lock/'calibration.csv')
    fit={r['probe']:float(r['fit_rate']) for r in cal}
    checks=[]; strengths=[];extrap=[];packets=[];bins=[]
    def check(c,test,val,limit,op='<='):
        checks.append(dict(case=c,test=test,value=val,relation=op,limit=limit,
                           passed=int(val<=limit if op=='<=' else val>limit)))
    for row in cal:
        check(row['probe'],f"rest_calibration_{row['time']}",float(row['prediction_error']),1e-11)
    for row in load(lock/'prediction_checks.csv'):
        check(row['case'],'unclocked_quadrature',float(row['quadrature_error']),1e-9)
        check(row['case'],'raw_slope_sum_equals_dwell',float(row['field_and_port_identity']),1e-9)
        check(row['case'],'packet_weight',float(row['weight_error']),1e-10)
        check(row['case'],'unit_incident_flux',float(row['baseline_flux_error']),1e-10)
    for c in CASES:
        ref=forecast[c.name];records={}
        for s in STRENGTHS:
            row=rates(c,192,s,fit['spin'],fit['capture'],ref)
            coarse=rates(c,96,s,fit['spin'],fit['capture'],ref)
            raw=['Pspin_T','Pspin_R','Pcap_T','Pcap_R','N_T_re','N_T_im','N_R_re','N_R_im','capture']
            diff=max(abs(row[key]-coarse[key]) for key in raw)
            row.update(quad_difference=diff);records[s]=row
            strengths.append(dict(case=c.name,s=s,**row))
            tag=str(s)
            for col in ('norm_spin','norm_capture','signed_loss_identity'):
                check(c.name,tag+'_'+col,row[col],1e-10)
            check(c.name,tag+'_all_complex_solutions',row['max_solver_error'],1e-9)
            check(c.name,tag+'_quadrature',diff,1e-9)
        methods=['spin_pooled','jump_pooled','spin_raw_T','loss_raw_T','spin_raw_R','loss_raw_R',
                 'spin_cond_T','loss_cond_T','spin_cond_R','loss_cond_R']
        results={}
        for method in methods:
            key='dwell' if method.endswith('pooled') else method.split('_',1)[1]
            if ref[key]=='':
                extrap.append(dict(case=c.name,method=method,reference='',coarse='',fine='',fine_error='',coarse_fine=''))
                continue
            def estimate(j):
                x=[records[2.**(-i)][method] for i in range(j,j+3)]
                return ((4*x[2]-x[1])/3 if method.startswith('spin') else (x[0]-6*x[1]+8*x[2])/3)
            a,b=estimate(8),estimate(10);refv=float(ref[key]);err=b-refv
            extrap.append(dict(case=c.name,method=method,reference=refv,coarse=a,fine=b,fine_error=err,coarse_fine=b-a))
            results[method]=b
            check(c.name,method+'_forecast',abs(err),2e-5 if key=='dwell' else 5e-4)
            check(c.name,method+'_refinement',abs(b-a),5e-4)
            if c.name=='empty':check(c.name,method+'_zero',abs(b),1e-8)
        check(c.name,'independent_pooled_readers',abs(results['spin_pooled']-results['jump_pooled']),2e-5)
        if c.mark:check(c.name,'nontrivial_residence',float(ref['dwell']),.1,'>')
        if c.name=='resonant_broad':
            r,t,psi=backward(c,np.array([c.center]),0.)
            check(c.name,'center_reflectionless',abs(r[0]),1e-10)
            check(c.name,'cavity_amplitude',abs(psi[0,1]-(3+1j)),1e-10)
            check(c.name,'center_dwell',abs(abs(psi[0,1])**2/2-5),1e-10)
            for cap in (0.,1/16):
                reference=float(ref['dwell']) if not cap else records[cap]['capture']
                vals=[]
                for n in (8192,16384):
                    norm,fraction=integral(c,n,cap)
                    value=norm*(cap or 1.)
                    vals.append(value)
                    packets.append(dict(case=c.name,points=n,capture_rate=cap,integrated_density=norm,
                                        residence_or_jump=value,reference=reference,error=value-reference,
                                        fraction_in_abs_t_le_400=fraction))
                    check(c.name,f'time_packet_{cap}_{n}',abs(value-reference),1e-4)
                check(c.name,f'time_grid_{cap}',abs(vals[1]-vals[0]),1e-4)
    check('resonance','packet_width_response',abs(float(forecast['resonant_narrow']['dwell'])-float(forecast['resonant_broad']['dwell'])),.1,'>')
    for name,rows in [('strengths',strengths),('weak_limits',extrap),('time_packet',packets),('checks',checks)]:write(out/(name+'.csv'),rows)
    print(f'{sum(r["passed"] for r in checks)}/{len(checks)} checks passed.')
    if not all(r['passed'] for r in checks):
        print([r for r in checks if not r['passed']]);raise SystemExit(1)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--lock-dir',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();main(a.lock_dir,a.out)
