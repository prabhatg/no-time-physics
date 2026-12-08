"""Evaluate sealed numerical forecasts against independent published held fixtures."""
import csv,math,sys
from pathlib import Path
import numpy as np
from common import read_csv,write_csv,LABELS
from bench import line_forward,line_kernel,spin_vector,spin_amplitudes

def phase(row,name):
    return complex(float(row[name+'_x_mass']),float(row[name+'_y_mass']))
def main():
    actual_dir=Path(sys.argv[1])
    truth={}
    units={}
    residual=0.
    for row in csv.DictReader(open(actual_dir/'T123'/'held-words.csv')):
        route=row['route'];word=tuple(1 if x=='0' else -1 for x in row['word'])
        p=float(row['probability']);units[route]=len(word)
        bench=np.r_[line_forward(word)[0],spin_amplitudes(word)]
        check=np.r_[line_kernel(word),spin_vector(word)]
        residual=max(residual,float(max(abs(bench-check))),abs(sum(bench[:3])-len(word)))
        truth[route]=truth.get(route,np.zeros(6))+p*bench
    assert residual<1e-12
    benchrows=[]
    for row in read_csv('bench-forecast.csv'):
        tr=truth[row['route']];pr=[float(row[k]) for k in ('far','near','stored','spin_x','spin_y','spin_z')]
        for i,k in enumerate(('far','near','stored','spin_xy','spin_z')):
            if k=='spin_xy': p=complex(*pr[3:5]);v=complex(*tr[3:5])
            elif k=='spin_z':p,v=pr[-1],tr[-1]
            else:p,v=pr[i],tr[i]
            benchrows.append(dict(route=row['route'],model=row['model'],reading=k,predict_x=complex(p).real,predict_y=complex(p).imag,observed_x=complex(v).real,observed_y=complex(v).imag,error=abs(p-v),passed=int(abs(p-v)<.01)))
    write_csv('bench-scores.csv',benchrows)
    observed=read_csv(str(actual_dir/'T122'/'measurements.csv.gz'))
    forecast=read_csv('clock-forecast.csv.gz')
    bins=[];summ=[]
    for route in truth:
        for det in ('encounter','independent'):
            ref=[r for r in observed if r['route']==route and r['detector']==det]
            assert len(ref)==80
            for model in ('pair','electrical'):
                pred=[r for r in forecast if (r['route'],r['detector'],r['model'])==(route,det,model)]
                assert len(pred)==80
                errs=[]
                for t,r in zip(pred,ref,strict=True):
                    assert float(t['end'])==float(r['end'])
                    hp,ho=float(t['home']),float(r['home'])
                    for lab in LABELS:
                        err=abs(phase(t,lab)/hp-phase(r,lab)/ho) if ho>=1e-6 and hp>0 else (2 if ho>=1e-6 else '')
                        if err!='':errs.append(err)
                        bins.append(dict(route=route,detector=det,model=model,end=t['end'],clock=lab,pred_home=hp,obs_home=ho,eligible=int(ho>=1e-6),err=err))
                def mass(rr,key):return sum(float(x[key]) for x in rr)
                def pooled(rr,lab): return sum(phase(x,lab) for x in rr)/mass(rr,'home')
                pool=[abs(pooled(pred,c)-pooled(ref,c)) for c in LABELS]
                yerr=max(abs(mass(pred,y)-mass(ref,y)) for y in ('home','bypass','blank','timeout'))
                summ.append(dict(route=route,detector=det,model=model,eligible_readings=len(errs),failed=sum(e>=.01 for e in errs),max_bin_error=max(errs),max_pooled_error=max(pool),max_outcome_error=yerr))
    write_csv('clock-scores.csv',summ);write_csv('bin-scores.csv.gz',bins)
    print('Largest independent apparatus/energy check residual',format(residual,'.4g'))
if __name__=='__main__':main()
