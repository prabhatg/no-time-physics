import csv, gzip, io, json, math, sys
from pathlib import Path
import numpy as np
from machine import *

specfile=json.loads(Path('inputs.json').read_text())
eid=specfile['id']
cfg=specfile['conditions']
models=specfile['models']
def calibrate():
    with open('pair-census.csv') as f:
        counts=np.array([[int(r[k]) for k in ['00','01','10','11']] for r in csv.DictReader(f)])
    def moments(x):
        n=sum(x); return np.array([(x[1]+x[2]+2*x[3])/(2*n),x[3]/n])
    mu,pair=moments(counts.sum(axis=0))
    cov=pair-mu*mu
    sd=math.sqrt(cov)
    lo=.05; hi=mu+cov/(mu-lo)
    skew=[((hi-mu)/(hi-lo),lo),((mu-lo)/(hi-lo),hi)]
    return {'symmetric':[(.5,mu-sd),(.5,mu+sd)],'skewed':skew,'iid':[(1.,mu)]}, {'mu':mu,'pair':pair,'covariance':cov,'block_SE_mu':np.std([moments(x)[0] for x in counts],ddof=1)/8,'block_SE_pair':np.std([moments(x)[1] for x in counts],ddof=1)/8}
def aliases(model):
    return model if model in ('symmetric','skewed','iid') else 'symmetric'
def pair(m):return [round(float(complex(m).real),14),round(float(complex(m).imag),14)]
def combine(a,b):
    for k,v in b.items():a[k]=a.get(k,0)+v
def samples(spec):
    return [(0,.75),(1,.25)] if eid=='G192' else [(0,1.)]
def predicted():
    rates,cal=calibrate(); pred={}
    for name,spec in cfg.items():
        bits=words(gate_bits(spec))
        pred[name]={}
        for model in models:
            law=population_prediction(bits,rates[aliases(model)])
            out={}
            for charge,prob in samples(spec):
                state=simulate(spec,bits,charge,unbounded=model=='unlimited',spectator=model=='spectator',one_way=model=='one_way')
                combine(out,readout(state,law*prob,eid,spec))
            pred[name][model]={k:pair(z) for k,z in out.items()}
    Path('predictions.json').write_text(json.dumps({'calibration':cal,'models':rates,'readouts':pred},sort_keys=True,indent=1)+'\n')
def table(path,keys,rows):
    with open(path,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(keys)
        for row in rows:w.writerow([format(x,'.12g') if isinstance(x,(float,np.floating)) else x for x in row])
def outcome_rows(rows,state,weights,bits,condition,world,charge):
    keys=list(state)
    for i,z in enumerate(weights):
        if eid[0]=='T': vals=[state['A'][i].real,state['A'][i].imag,state['B'][i].real,state['B'][i].imag,state['exchange'][i].real,state['exchange'][i].imag,state['gate'][i]]
        else: vals=[state[k][i] for k in ('W','Q','WQ','source_accept','source_block','final_kinetic')]
        bitstr=''.join(map(str,bits[i].astype(int)))
        rows.append([condition,world,charge,bitstr,z,*vals])
def score():
    frozen=json.loads(Path('predictions.json').read_text())
    predictions=frozen['readouts']; rates=frozen['models']; raw=[]; scores=[]; mc=[]; maxnorm=0; maxcheck=0; refs={}
    worlds={'symmetric':[(.5,.2),(.5,.8)],'skewed':[(4/13,.05),(9/13,.7)]}
    for cond_index,(condition,spec) in enumerate(cfg.items()):
        bits=words(gate_bits(spec))
        for wi,world in enumerate(specfile['worlds']):
            truth=worlds[world]; ref={}
            mass=population_reference(bits,truth)
            assert abs(sum(mass)-1)<1e-10
            maxcheck=max(maxcheck,float(max(abs(mass-population_prediction(bits,truth)))))
            for charge,prob in samples(spec):
                state=simulate(spec,bits,charge)
                combine(ref,readout(state,mass*prob,eid,spec))
                outcome_rows(raw,state,mass*prob,bits,condition,world,charge)
            refs[condition,world]=ref
            # Block checks draw a material type once per launch then physically play each contact.
            for block in range(6):
                N=4096; rng=np.random.Generator(np.random.PCG64(410900+100*cond_index+10*wi+block))
                picks=rng.choice(len(truth),N,p=[w for w,p in truth])
                draws=rng.random((N,gate_bits(spec)))<np.array([p for w,p in truth])[picks,None]
                charge1=rng.random(N)<(.25 if eid=='G192' else 0)
                observed={}
                for charge in (0,1):
                    take=charge1==bool(charge)
                    if np.any(take):
                        local=simulate(spec,draws[take],charge)
                        combine(observed,readout(local,np.ones(sum(take))/N,eid,spec))
                for k,v in observed.items():mc.append([condition,world,block+1,k,v.real,v.imag])
            for model,kvs in predictions[condition].items():
                for key,val in kvs.items():
                    pred=complex(*val); actual=complex(ref[key]); actual_mass=1.; population_pred=1.
                    if eid=='T129' and not key.endswith('_mass'):
                        masskey=key.split('_')[0]+'_mass'
                        actual_mass=float(ref[masskey]);population_pred=kvs[masskey][0]
                        if actual_mass<1e-6:continue
                        if population_pred<=0:raise ValueError('Missing eligible forecast')
                        pred/=population_pred;actual/=actual_mass
                    limit=.01 if eid[0]=='T' else .02
                    err=abs(pred-actual)
                    scores.append([condition,world,key,model,actual_mass,pred.real,pred.imag,actual.real,actual.imag,err,int(err<=limit)])
    head=['held','world','channel','model','observed_mass','pred_re','pred_im','obs_re','obs_im','error','pass']
    table('observations.csv',head,scores)
    table('trajectory-blocks.csv',['held','world','block','channel','real_per_launch','imag_per_launch'],mc)
    keys=['A_real','A_imag','B_real','B_imag','exchange_real','exchange_imag','trigger_contact'] if eid[0]=='T' else ['source_work','receiver_heat','work_times_heat','accepted_strokes','blocked_strokes','gas_energy_change']
    buf=io.StringIO(); writer=csv.writer(buf,lineterminator='\n');writer.writerow(['held','world','receiver_initial','reflect_word','population_probability',*keys])
    for row in raw: writer.writerow([format(x,'.12g') if isinstance(x,(float,np.floating)) else x for x in row])
    with open('records.csv.gz','wb') as f:
        with gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0) as zipf:zipf.write(buf.getvalue().encode())
    # Diagnostic uncertainty for population expectations from independent trajectory blocks.
    stats=[]; global_mc_max=0
    for (cond,world),ref in refs.items():
        for key,z in ref.items():
            vals=np.array([complex(re,im) for c,w,b,k,re,im in mc if (c,w,k)==(cond,world,key)])
            mean=vals.mean(); se=vals.std(ddof=1)/np.sqrt(len(vals)); global_mc_max=max(global_mc_max,abs(z-mean))
            stats.append([cond,world,key,mean.real,mean.imag,float(se),abs(z-mean)])
    table('trajectory-check.csv',['held','world','channel','MC_re','MC_im','SE_complex_RMS','abs_error'],stats)
    summary={'calibration':frozen['calibration'],'exact_record_law_difference':maxcheck,'MC_max_unconditional_error':float(global_mc_max),'worlds':{}}
    for world in specfile['worlds']:
        summary['worlds'][world]={}
        for model in models:
            fit=[r for r in scores if r[1]==world and r[3]==model]
            worst=max(fit,key=lambda r:r[-2])
            summary['worlds'][world][model]={'comparisons':len(fit),'outside':sum(1-r[-1] for r in fit),'largest':worst[-2],'case':worst[0],'observable':worst[2]}
    Path('summary.json').write_text(json.dumps(summary,indent=1,sort_keys=True)+'\n')
    from figure import chart
    chart(eid,scores)
if __name__=='__main__':
    if sys.argv[1]=='freeze':predicted()
    elif sys.argv[1]=='score':score()
    else:raise SystemExit('use freeze or score')
