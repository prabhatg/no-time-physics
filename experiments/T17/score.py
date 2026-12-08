"""After locking forecasts, score every held-out target and validate the instrument."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]='1'
import argparse
from pathlib import Path
import numpy as np
from design import METHODS,FEATURES,routes,read,write,digest
from marker import read_local,read_B,full_blocks,route_model,local_raw
from reference import timed


def run(root,out):
    for line in (root/'forecast_lock.sha256').read_text().splitlines():
        h,name=line.split()
        if digest(root/name)!=h:
            raise ValueError(f'Pre-score digest failed for {name}.')
    out.mkdir(parents=True,exist_ok=True)
    preds={r['case']:r for r in read(root/'predictions.csv')}
    locs={(r['case'],int(r['active'])):r for r in read(root/'heldout_inputs.csv')}
    records=[]; entries=[]; checks=[]; bench=[]; scores=[]; cases=[]
    def check(label,case,observed,limit,rel='<='):
        checks.append(dict(case=case,test=label,value=observed,relation=rel,limit=limit,
                           passed=int(observed<=limit if rel=='<=' else observed>limit)))
    for route in routes(False):
        case=route['case'];abc=[route[k] for k in 'abc']
        mod=route_model(route['upper'],route['lower'],abc)
        qb={}
        for on in (0,1):
            ds=full_blocks(mod,bool(on)); s=read_local(mod,bool(on)); qb[on]=read_B(mod,bool(on))
            F=s['F']; Nmass=sum(ds['near',z].trace().real for z in (0,1))
            dark=(mod.dark_plus+mod.dark_minus)/2 if on else mod.dark_plus
            check('total_mass',case+str(on),abs(F+Nmass+dark-1),1e-8)
            check('locked_features',case+str(on),max(abs(s[k]-float(locs[case,on][k])) for k in FEATURES),1e-8)
            scored={}
            for z in (0,1):
                d=ds['far',z]/F
                weight=d.trace().real
                qA=-2*d[1,0].imag;qB=-2*d[2,0].imag
                scored[f'p_bit{z}']=weight
                scored[f'joint_Q_A_{z}']=qA; scored[f'joint_Q_B_{z}']=qB
                for j in (1,2):
                    q=-2*d[j,0].imag
                    p0=d[3-j,3-j].real
                    bra=np.zeros(3,complex);bra[0]=1/np.sqrt(2);bra[j]=1j/np.sqrt(2)
                    pp=(bra@d@bra.conj()).real;bra[j]*=-1;pm=(bra@d@bra.conj()).real
                    check(f'joint_analyzer_{z}_{j}',case+str(on),max(abs(pp+pm+p0-weight),abs(pp-pm-q)),1e-8)
            check('Q_B_reconstruction',case+str(on),abs(scored['joint_Q_B_0']+scored['joint_Q_B_1']-qb[on]),1e-8)
            if on:
                raw=(local_raw(mod.plus)+local_raw(mod.minus))/2
                check('register_trace_local',case+str(on),max(abs(raw-np.array([F,F*s['Q_A'],F*s['p_A'],F*s['p0']]))),1e-8)
            else:
                check('disabled_wrong_bit',case,abs(scored['p_bit1']),1e-9)
            for (channel,bit),matrix in ds.items():
                check(f'positivity_{channel}{bit}',case+str(on),max(0.,-np.linalg.eigvalsh(matrix).min()),1e-8)
                check(f'hermitian_{channel}{bit}',case+str(on),np.max(abs(matrix-matrix.conj().T)),1e-8)
                for i in range(3):
                    for j in range(3):
                        entries.append(dict(case=case,active=on,channel=channel,bit=bit,i='SAB'[i],j='SAB'[j],
                                            real=matrix[i,j].real,imag=matrix[i,j].imag))
            records.append(dict(**route,active=on,**s,near=Nmass,dark=dark,Q_B=qb[on],**scored))
            if route['setting']==1:
                ts,surv=timed(route['upper'],route['lower'],abc,bool(on))
                err=max(np.max(abs(ds[key]-ts[key])) for key in ts)
                normerr=abs(sum(d.trace().real for d in ts.values())+surv-1)
                bench.append(dict(case=case,active=on,max_raw_entry_error=err,survival_65536=surv,
                                  asymptotic_dark=dark,finite_mass_error=normerr))
                check('timed_complex_matrix',case+str(on),err,1e-7)
                check('finite_window_normalization',case+str(on),normerr,1e-8)
        row=dict(**route)
        for method,(on,_) in METHODS.items():
            pred=float(preds[case][method]); err=pred-qb[int(on)]
            row[method+'_forecast']=pred;row[method+'_error']=err
        row.update(Q_B_active=qb[1],Q_B_disabled=qb[0],backaction_delta=qb[1]-qb[0])
        cases.append(row)

    f=next(routes(False))
    for desc,upper,lower,abc,correct in [
        ('upper_only',f['upper'],f['lower'],(f['a'],0,f['c']),1),
        ('lower_only',f['upper'],f['lower'],(0,f['b'],f['c']),0),
        ('blank','...','...',(f['a'],f['b'],f['c']),None)]:
        mod=route_model(upper,lower,abc); blocks=full_blocks(mod,True)
        F=sum(blocks['far',z].trace().real for z in (0,1))
        check('acceptance',desc,F,.01,'>')
        if correct is not None:
            wrong=blocks['far',1-correct].trace().real/F
            check('wrong_bit_probability',desc,abs(wrong),1e-8)
        else:
            probe=max(np.max(abs(blocks['far',z][1:,:])) for z in (0,1))/F
            check('blank_excitation_phase',desc,probe,1e-8)

    for family in ['all']+sorted({r['family'] for r in cases}):
        subset=cases if family=='all' else [r for r in cases if r['family']==family]
        for method in METHODS:
            err=np.array([r[method+'_error'] for r in subset])
            scores.append(dict(group=family,method=method,n=len(err),MAE=np.abs(err).mean(),
                               RMSE=np.sqrt((err**2).mean()),worst=np.abs(err).max(),bias=err.mean()))
    joint,unread,off=[v['MAE'] for v in scores[:3]]
    gain=1-joint/unread if unread else float('nan')
    primary=[dict(active_joint_MAE=joint,active_unread_MAE=unread,disabled_MAE=off,relative_gain=gain,
                  absolute_pass=int(joint<=.05),gain_pass=int(gain>=.2),primary_pass=int(joint<=.05 and gain>=.2),
                  mean_abs_backaction=np.mean([abs(r['backaction_delta']) for r in cases]),
                  max_abs_backaction=max(abs(r['backaction_delta']) for r in cases))]
    for name,rows in [('outcomes',cases),('records',records),('densities',entries),('scores',scores),('primary',primary),('checks',checks),('benchmark',bench)]:
        write(out/(name+'.csv'),rows)
    print(primary[0],flush=True)
    print(f'{sum(c["passed"] for c in checks)}/{len(checks)} instrument checks')
    if any(not c['passed'] for c in checks):
        print([c for c in checks if not c['passed']]);raise SystemExit(1)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--lock-dir',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    args=p.parse_args();run(args.lock_dir,args.out)
