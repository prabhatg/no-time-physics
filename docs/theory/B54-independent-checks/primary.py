"""Independent calibration, selection, range, atom-interference and matter-work checks."""
import argparse
import cmath
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path
from independent import LONG,fields,read,write

def run(root,supp,out):
    rows=[]
    def add(exp,setting,q,p,z,eps,strict=True):
        err=abs(p-z)
        rows.append(dict(experiment=exp,setting=setting,reading=q,calculated_re=complex(p).real,
                         calculated_im=complex(p).imag,observed_re=complex(z).real,observed_im=complex(z).imag,
                         error=err,tolerance=eps,passes=int(err<eps)))
        if strict:assert err<eps,(exp,setting,q,err,eps)
    def inst(exp):return {(r['layout'],r['fixture'],r['obs']):complex(float(r['real']),float(r['imag'])) for r in read(root/exp/'instrument.csv')}
    mfit=read(supp/'meter-fit.csv')[0];meter=root/'G217'/'source-meter.json'
    m=json.loads(meter.read_text());assert hashlib.sha256((root/'G217'/'meter-raw.csv').read_bytes()).hexdigest()==m['raw_sha256']
    add('G217','fit','strength',float(mfit['estimate']),m['fit']['energy_per_quantum'],1e-13)
    for f,i in [('low95',0),('high95',1)]:add('G217','fit',f,float(mfit[f]),m['fit']['ci95'][i],1e-13)
    observed=inst('G216')
    for row in read(supp/'shelf-forecasts.csv'):
        reading=row['reading']
        if reading not in ('rod','radar'):continue
        case=row['layout'];q=int(row['quanta']);r=float(row['plane']);tag='on' if q else 'zero';a,b,mi,_,_=LONG[case]
        obs=observed[case,tag,f'{reading}/{r}']
        high=fields(a,b,mi,r,q,float(mfit['high_balance_estimate']),0)[reading]
        for which,p,tol,strict in [('meter',float(row['nominal']),.0001,False),('shelf',float(row['trapped']),.0001,False),('aux_force',high,1.01e-6,True)]:
            add('G216',f'{case}/{r}/{tag}/{which}',reading,p,obs,tol,strict)
    for exp in ('T152','T153','T154'):
        dd=root/exp;det=read(dd/'detector.csv');branches=read(dd/'branches.csv');obs=inst(exp)
        for ledger in det:
            layout,fx=ledger['layout'],ledger['fixture'];qdet=1e-8
            group=[r for r in branches if (r['layout'],r['fixture'])==(layout,fx)]
            weights=[.25,.5,.25];reach={};masses=defaultdict(float);fr=defaultdict(complex)
            E=C=M=dead=kin=0.;avg=0
            for r in sorted(group,key=lambda x:(int(x['plane']),int(x['start_class']),int(x['speed_class']))):
                j=int(r['plane']);key=(int(r['start_class']),int(r['speed_class']))
                w=reach.get(key,weights[key[1]]/3);t=float(r['proper_carrier']);speed=float(r['speed']);age=float(r['detector_age'])
                active=1 if .4<=age<2.65 else .64 if 2.65<=age<5.60 else 0.
                p=active*((.025+.94*speed**4) if j==0 else (.90-.81*speed**3))
                hit=w*p;miss=w-hit;reach[key]=miss
                assert abs(w-float(r['reach']))<2e-10 and abs(hit-float(r['captured']))<2e-10
                for tag in ('all','p'+str(j),f'p{j}/'+('early' if age<2.65 else 'late')):
                    masses[tag]+=hit
                    for c,spec in [(1.8,'spring'),(4.4,'doublet')]:fr[tag,spec]+=hit*cmath.exp(1j*c*t)
                E+=w;C+=hit;M+=miss;avg+=hit*t;kin+=hit*1e-7*(1/math.sqrt(1-speed**2)-1)
                if j==1:dead+=miss
            setg=layout+'/'+fx
            for k,v in [('launches',1.),('captures',C),('encounters',E),('missed_visits',M),('no_capture_launches',dead),
                        ('detector_store_spent',(1+E+2*C)*qdet),('capture_kinetic_heat',kin)]:
                add(exp,setg,k,v,float(ledger[k]),3e-10 if k in ('launches','captures','encounters','missed_visits','no_capture_launches') else 3e-18)
            assert abs(C+dead-1)<1e-10
            for (k,sp),v in fr.items():
                name=k+'/'+sp
                if (layout,fx,name) in obs:add(exp,setg,name,v/masses[k],obs[layout,fx,name],3e-10)
                if exp=='T154' and k=='all':add(exp,setg,sp+'_common_interval',v/C,obs[layout,fx,sp+'_common_interval'],3e-10)
            if exp=='T154':add(exp,setg,'mean_proper_interval',avg/C,obs[layout,fx,'mean_proper_interval'],3e-10)
    for exp in ('T160','T161','G223','G224'):
        assert meter.read_bytes()==(root/exp/'source-meter.json').read_bytes()
    exp='T160';raw=read(root/exp/'raw.csv');d=json.loads((root/exp/'design.json').read_text())
    order={(r['case'],r['world'],r['observable']):float(r['value']) for r in read(root/exp/'observations.csv')}
    forecasts=read(supp/'atom-forecasts.csv')
    for row in raw:
        case,law,src=row['case'],row['world'],row['source'];c=next(c for c in d['cases'] if c['name']==case);setting=f'{case}/{law}/{src}'
        # Recompute laser and closure phases from raw states independently of stage readouts.
        laser=4*math.pi/d['wavelength']*((c['x0']-float(row['upper_mid_m']))+(float(row['lower_end_m'])-float(row['lower_mid_m'])))
        sep=-d['atom_mass']*math.pi/d['h']*(float(row['upper_exit_v'])+float(row['lower_exit_v']))*(float(row['upper_end_m'])-float(row['lower_end_m']))
        for k,x in [('laser_rad',laser),('separation_rad',sep),('loop_total_rad',float(row['kin_diff_rad'])+float(row['potential_diff_rad'])+laser+sep)]:
            add(exp,setting,k,x,float(row[k]),8e-6)
    for r in forecasts:
        for kernel,q in [('first_order_action','phase_rad'),('bright','bright'),('fringe_re','signal_re'),('fringe_im','signal_im')]:
            eps=.01 if r['source']=='meter' else .00001
            add(exp,r['site']+'/'+r['response']+'/'+r['source'],q,float(r[kernel]),order[r['site'],r['response'],q],eps)
    exp='G224';raw=read(root/exp/'raw.csv');obs={(r['case'],r['world'],r['observable']):float(r['value']) for r in read(root/exp/'observations.csv')}
    for key in sorted({(r['case'],r['world']) for r in raw}):
        group=[r for r in raw if (r['case'],r['world'])==key]
        total=sum(float(r['probability']) for r in group);assert abs(total-1)<1e-12
        def ave(k):return sum(float(r['probability'])*float(r[k]) for r in group)
        for r in group:
            assert abs(float(r['first_work'])-float(r['recovered'])-(float(r['final_bath'])-float(r['initial_bath']))-float(r['matter_gain']))<1e-11
        for k,v in [('bath_gain',ave('bath_gain')),('matter_gain',ave('matter_gain')),('total_work',ave('first_work')-ave('recovered')),('excited_on',ave('on_state')),('excited_final',ave('final')),
                    ('fluctuation',sum(float(r['probability'])*(float(r['bath_gain'])-ave('bath_gain'))**2 for r in group))]:
            add(exp,'/'.join(key),k,v,obs[*key,k],1e-11)
    write(out,rows)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('supplement',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();run(a.experiments,a.supplement,a.output)
