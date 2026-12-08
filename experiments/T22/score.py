"""Compare locked predictions with the full lattice and score every instrument control."""
import os
for var in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[var]='1'
import argparse
from pathlib import Path
import numpy as np
from data import MODES,ARM_BANK,load,write,digest,signals
from reference import reference


def main(lock,out):
    for line in (lock/'prediction_lock.sha256').read_text().splitlines():
        h,f=line.split()
        if digest(lock/f)!=h:
            raise ValueError(f'Stale prediction file {f}')
    out.mkdir(exist_ok=True,parents=True)
    raw={}
    for r in load(lock/'predicted_scattering.csv'):
        mat=raw.setdefault((r['mode'],r['case']),np.empty((6,6),complex))
        mat[int(r['outgoing']),int(r['incoming'])]=complex(float(r['real']),float(r['imag']))
    predictions={(r['mode'],r['case']):r for r in load(lock/'predictions.csv')}
    rows=[]; densities=[]; scattering=[]; audit=[]; closure=[]
    def check(mode,case,test,value,rel,lim):
        passed=value<=lim if rel=='<=' else value>lim
        audit.append(dict(mode=mode,case=case,test=test,value=value,relation=rel,limit=lim,passed=int(passed)))
    for c in load(lock/'calibration_checks.csv'):
        for col in ('incident_error','unitarity','reciprocity'):
            check(c['mode'],c['specimen'],'isolated_'+col,float(c[col]),'<=',1e-10)
    for mode,k in MODES:
        for case,arms in ARM_BANK:
            s,cond=reference(k,arms);pred=raw[mode,case]; lockrow=predictions[mode,case]
            m=signals(s[3:,0]); refl=np.vdot(s[:3,0],s[:3,0]).real
            for j in range(6):
                incoming_left=j<3
                left=np.vdot(s[:3,j],s[:3,j]).real; right=np.vdot(s[3:,j],s[3:,j]).real
                closure.append(dict(mode=mode,case=case,column=j,incoming_end='left' if incoming_left else 'right',
                                    reflected=left if incoming_left else right,transmitted=right if incoming_left else left))
            check(mode,case,'all_column_flux',max(abs(q['reflected']+q['transmitted']-1) for q in closure[-6:]),'<=',1e-9)
            check(mode,case,'full_unitarity',np.max(abs(s.conj().T@s-np.eye(6))),'<=',1e-9)
            check(mode,case,'full_reciprocity',np.max(abs(s-s.T)),'<=',1e-9)
            check(mode,case,'full_scattering',np.max(abs(s-pred)),'<=',1e-9)
            check(mode,case,'return_condition_number',float(lockrow['condition']),'<=',1e12)
            check(mode,case,'lattice_condition_number',cond,'<=',1e12)
            check(mode,case,'transmitted_nonzero',m['T'],'>',1e-6)
            for channel,sl in [('left',slice(0,3)),('right',slice(3,6))]:
                v,w=s[sl,0],pred[sl,0]; D=np.outer(v,v.conj());Dhat=np.outer(w,w.conj())
                check(mode,case,channel+'_raw_density',np.max(abs(D-Dhat)),'<=',1e-9)
                check(mode,case,channel+'_positivity',max(0.,-np.linalg.eigvalsh(D).min()),'<=',1e-9)
                for i in range(3):
                    for j in range(3):
                        densities.append(dict(mode=mode,case=case,output=channel,i='SAB'[i],j='SAB'[j],
                                              real=D[i,j].real,imag=D[i,j].imag,pred_real=Dhat[i,j].real,
                                              pred_imag=Dhat[i,j].imag))
            errs={}
            for col in ('T','Q_A','Q_B'):
                errs['prediction_error_'+col]=float(lockrow[col])-m[col]
                errs['forward_error_'+col]=float(lockrow['forward_'+col])-m[col]
                check(mode,case,col+'_prediction',abs(errs['prediction_error_'+col]),'<=',1e-9)
            rows.append(dict(mode=mode,case=case,topology='loop' if len(arms)==2 else 'chain',arms='|'.join(arms),
                             green_condition=cond,R=refl,**m,**errs))
            for i in range(6):
                for j in range(6):
                    scattering.append(dict(mode=mode,case=case,outgoing=i,incoming=j,real=s[i,j].real,imag=s[i,j].imag))
            if case=='control_blank':
                check(mode,case,'blank',max(abs(m['T']-1),abs(m['Q_A']),abs(m['Q_B'])),'<=',1e-9)
            if case=='control_A':
                check(mode,case,'isolated_reflection',refl,'>',1e-5)
                check(mode,case,'isolated_A',abs(m['Q_A']),'>',1e-5)
                check(mode,case,'isolated_B',abs(m['Q_B']),'<=',1e-9)
    loops=[r for r in rows if r['topology']=='loop']
    prim=[r for r in rows if not r['case'].startswith('control')]
    delta=max(abs(r['forward_error_'+q]) for r in loops for q in ('Q_A','Q_B'))
    dT=max(abs(r['forward_error_T']) for r in loops)
    for key in ('Q_A','Q_B'):
        check('both','primary','positive_response_'+key,max(abs(r[key]) for r in prim),'>',.05)
    check('both','loops','feedback_phase',delta,'>',.02)
    check('both','loops','feedback_transmission',dT,'>',.02)
    summary=dict(heldout=len(prim),loop_cases=len(loops),
                 max_primary_phase_error=max(abs(r['prediction_error_'+q]) for r in prim for q in ('Q_A','Q_B')),
                 max_primary_transmission_error=max(abs(r['prediction_error_T']) for r in prim),
                 max_loop_forward_phase_error=delta,max_loop_forward_T_error=dT)
    for f,data in [('scored',rows),('raw_density',densities),('reference_scattering',scattering),
                   ('flux',closure),('checks',audit),('primary',[summary])]:
        write(out/(f+'.csv'),data)
    print(summary)
    print(f'{sum(r["passed"] for r in audit)}/{len(audit)} checks')
    if not all(r['passed'] for r in audit):
        print([r for r in audit if not r['passed']]);raise SystemExit(1)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--lock-dir',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    args=p.parse_args();main(args.lock_dir,args.out)
