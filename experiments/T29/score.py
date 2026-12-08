"""Score the prelocked fringes against direct real-space propagation and a physical mixer."""
import os
for var in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[var]='1'
import argparse
from pathlib import Path
import numpy as np
from events import evolve,analyzer
from shared import ROOT,N,X,FRONTS,load,write,sha,calibration,settings,receiver,rate


def main(lock,out):
    out.mkdir(exist_ok=True,parents=True)
    for line in (lock/'forecast_lock.sha256').read_text().splitlines():
        h,name=line.split()
        if sha(lock/name)!=h:raise ValueError(f'Forecast lock changed at {name}')
    finite={(r['case'],r['receiver'],int(r['n'])):r for r in load(lock/'finite_band.csv')}
    rays={(r['case'],int(r['n'])):r for r in load(lock/'ray_forecasts.csv')}
    tab={r['case']:r for r in load(lock/'setups.csv')}
    freq={r['case']:float(r['rate']) for r in load(lock/'forecast_rates.csv')}
    checks=[];trace=[]; summaries=[]; measured={}; tags=[]
    def check(label,test,value,lim,op='<='):
        checks.append(dict(case=label,test=test,value=value,relation=op,limit=lim,
                           passed=int(value<=lim if op=='<=' else value>lim)))
    for r in load(lock/'rest_fixture.csv'):
        check('rest_fixture','fit_at_'+r['n'],float(r['rest_error']),1e-11)
    coins=calibration()
    for cfg in settings(coins):
        rows=[]; errors={k:0. for k in ['complex','raw','centroid','norm','analyzer','visibility_excess','negative','boundary']}
        for n,psi in evolve(coins,cfg):
            x=receiver(cfg,n)
            den=np.sum(abs(psi)**2,axis=2)
            cent=den@X/den.sum(axis=1)
            errors['boundary']=max(errors['boundary'],den[:,abs(X)>=1000].sum())
            errors['norm']=max(errors['norm'],abs(1-den.sum()))
            for which,inds in [('local',slice(x+N//2,x+N//2+1)),('pooled',slice(None))]:
                rr=analyzer(psi[0,inds],psi[1,inds],cfg.tag)
                base=finite[cfg.name,which,n]
                errors['complex']=max(errors['complex'],abs(complex(rr['F_re']-float(base['F_re']),rr['F_im']-float(base['F_im'])))) if rr['mass']>=1e-12 else errors['complex']
                errors['raw']=max(errors['raw'],*[abs(rr[key]-float(base[key])) for key in
                                                  ('Xplus','Xminus','Yplus','Yminus','pA','pB','mass','raw_re','raw_im')])
                errors['analyzer']=max(errors['analyzer'],abs(rr['Xplus']+rr['Xminus']-rr['mass']),abs(rr['Yplus']+rr['Yminus']-rr['mass']))
                errors['negative']=max(errors['negative'],*[-rr[key] for key in ('Xplus','Xminus','Yplus','Yminus','outside')])
                errors['visibility_excess']=max(errors['visibility_excess'],rr['visibility']-1.)
                errors['centroid']=max(errors['centroid'],abs(cent[0]-float(base['centroid_A'])),abs(cent[1]-float(base['centroid_B'])))
                fr=complex(rr['F_re'],rr['F_im'])
                er=el=''
                if which=='local' and (cfg.name,n) in rays:
                    r=rays[cfg.name,n];er=abs(fr-complex(float(r['ray_re']),float(r['ray_im'])))
                    if r['rest_continuum_re']!='':
                        el=abs(fr-complex(float(r['rest_continuum_re']),float(r['rest_continuum_im'])))
                row=dict(case=cfg.name,n=n,receiver=which,x=x if which=='local' else '',**rr,centroid_A=cent[0],centroid_B=cent[1],
                         ray_error=er,rest_continuum_error=el)
                rows.append(row);measured[cfg.name,n,which]=row
        trace.extend(rows)
        for label,err in errors.items():
            lim={'complex':1e-9,'raw':1e-9,'centroid':1e-9,'norm':1e-10,'analyzer':1e-10,
                 'negative':1e-12,'visibility_excess':1e-10,'boundary':1e-12}[label]
            check(cfg.name,label,err,lim)
        local=[r for r in rows if r['receiver']=='local']
        est=rate(rows,cfg);final=local[-1]
        ts=np.array([r['n'] for r in local])
        speeds=[np.polyfit(ts,[r[key] for r in local],1)[0] for key in ('centroid_A','centroid_B')]
        if est:check(cfg.name,'beat_rate_forecast',abs(est[0]-freq[cfg.name]),1e-9)
        ref=tab[cfg.name]
        summaries.append(dict(case=cfg.name,W=cfg.W,v=cfg.v,measured_v_A=speeds[0],measured_v_B=speeds[1],
                              fitted_rate=est[0] if est else '',usable=est[1] if est else 0,
                              max_phase_step=est[2] if est else '',ray_rate=ref['ray_rate'],
                              continuum_rate=ref['continuum_rate'],init_visibility=local[0]['visibility'],
                              final_local_mass=final['mass'],final_local_visibility=final['visibility'],
                              final_pooled_visibility=rows[-1]['visibility'],final_local_ray_error=final['ray_error'],
                              final_local_continuum_error=final['rest_continuum_error'],
                              final_separation=final['centroid_A']-final['centroid_B']))
        if cfg.name=='matched_+0.8_w80':
            check(cfg.name,'visible_final',final['visibility'],.8,'>')
            check(cfg.name,'finite_continuum_miss',final['rest_continuum_error'],.05,'>')
            check(cfg.name,'matched_speed_error',max(abs(s-cfg.v) for s in speeds),.015)
            check(cfg.name,'nonzero_moving_contrast',max(max(abs(q['F_re']),abs(q['F_im'])) for q in local[1:]),.5,'>')
        if cfg.name=='common_k_w12':
            init=measured[cfg.name,0,'pooled'];last=measured[cfg.name,240,'pooled']
            check(cfg.name,'pooled_visibility_drop',init['visibility']-last['visibility'],.15,'>')
            check(cfg.name,'separation',abs(cent[0]-cent[1]),10,'>')
            check(cfg.name,'positive_motion',min(cent),0.,'>')
    for which in ('local','pooled'):
        for n in FRONTS:
            h=measured['which_material',n,which]; coherent=measured['matched_+0.8_w80',n,which]
            tags.append(dict(receiver=which,n=n,tagged_visibility=h['visibility'],clean_visibility=coherent['visibility'],
                             tag_mass=h['mass'],coherent_mass=coherent['mass'],mass_shift=h['mass']-coherent['mass']))
        check('which_material',which+'_zero',max(r['tagged_visibility'] for r in tags if r['receiver']==which),1e-10)
        check('which_material',which+'_unchanged_acceptance',max(abs(r['mass_shift']) for r in tags if r['receiver']==which),1e-10)
    for w in (16,80):
        g=[]
        for sign in ('+','-'):
            name=f'matched_{sign}0.8_w{w}'
            p,q=measured[name,0,'local'],measured[name,240,'local']
            f0=complex(p['F_re'],p['F_im']);fn=complex(q['F_re'],q['F_im'])
            g.append(fn/(f0/abs(f0)))
        check('velocity_reversal',f'phase_corrected_w{w}',abs(g[0]-g[1]),1e-8)
    for f,r in [('readout',trace),('results',summaries),('tag_control',tags),('checks',checks)]:write(out/(f+'.csv'),r)
    print(f'{sum(r["passed"] for r in checks)}/{len(checks)} checks passed')
    if any(not r['passed'] for r in checks):
        print('Frozen misses:',[r for r in checks if not r['passed']])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--lock-dir',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();main(a.lock_dir,a.out)
