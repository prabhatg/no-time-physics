import csv,json,sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from device import variants,measure,scatter,X
from reduced import solve as forecast
def write(name,rows):
    with open(name,'w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows:w.writerow({k:(format(float(v),'.11g') if isinstance(v,(float,np.floating)) else v) for k,v in r.items()})
def read(name):
    with open(name) as f:return list(csv.DictReader(f))
def fit():
    rows=read('calibration.csv');(x,p,m)=[int(r['accepted_port1'])/int(r['launches']) for r in rows]
    c=1-4.5*x;s=1.5*(p-m)
    v=np.array([z*(1-z)/int(r['launches']) for z,r in zip((x,p,m),rows)])
    jac=np.array([4.5*s,1.5*c,-1.5*c])/(s*s+c*c)
    return np.arctan2(s,c),(v@jac**2)**.5
def dist(n):
    # A separate marker spreads one reversible rod placement from each frontier point.
    bonds=[(17*x+3,17*((x+1)%n)+3) for x in range(n)]
    seen={3};front={3};goal=17*(n//2)+3
    for d in range(n+1):
        if goal in front:return d
        nxt={b for a,b in bonds if a in front}|{a for a,b in bonds if b in front}
        front=nxt-seen;seen|=nxt
    raise ArithmeticError('disconnected target')
def readings(exp,n,res,frame=False):
    rho,energy,loss,first,raw=res;out={}
    for j,p in enumerate(('home','far')):
        for k,v in measure(exp,p,rho[j],energy[j],n,frame).items():
            out[p+'_'+k]=v
    if exp=='G198':out['first_far_front']=float(first)
    if exp=='G200':
        out['lost_massmode_plus']=loss[0];out['lost_massmode_minus']=loss[1]
    return out
def config():
    return json.loads(Path('settings.json').read_text()),Path('experiment.txt').read_text().strip()
def predict():
    cfg,exp=config();theta,se=fit();rows=[]
    write('fit.csv',[dict(action_radians=theta,one_sigma_radians=se)])
    for n,H in cfg['rings']:
        for var in variants(exp):
            for model,kappa in cfg['hypotheses'].items():
                def f(th):return readings(exp,n,forecast(exp,n,H,th,kappa,var))
                nominal=f(theta);low=f(theta-se);high=f(theta+se)
                for key,v in nominal.items():
                    rows.append(dict(ring=n,variant=var,model=model,reading=key,
                                     real=v.real,imag=v.imag,sampling_sensitivity=abs(high[key]-low[key])/2))
    write('predictions.csv',rows)
def held():
    # Imported only during independent physical evaluation.
    from benchmark import solve
    cfg,exp=config();fixture=json.loads(Path('held.json').read_text())
    theta=fixture['angle'];rows=[];raw=[];checks=[]
    for n,H in cfg['rings']:
        for var in variants(exp):
            for world,kappa in fixture['worlds'].items():
                result=solve(exp,n,H,theta,kappa,var)
                readings_here=readings(exp,n,result);other=readings(exp,n,forecast(exp,n,H,theta,kappa,var))
                audit=max(abs(v-other[k]) for k,v in readings_here.items())
                rho,energy,loss,first,layers=result
                total=np.trace(rho.sum(axis=0)).real+sum(loss)+layers[-1][-1]
                assert abs(total-1)<2e-12 and audit<2e-11
                gauges=0.
                if exp=='G199':
                    changed=readings(exp,n,solve(exp,n,H,theta,kappa,var,True),True)
                    gauges=max(abs(v-changed[k]) for k,v in readings_here.items())
                    assert gauges<2e-12
                assert first==dist(n)
                checks.append(dict(ring=n,variant=var,world=world,total_probability=total,max_solver_delta=audit,
                                   relabelled_rod_bonds=dist(n),first_far_layer=first,gauge_frame_delta=gauges))
                for t,a,b,lp,lm,live in layers:
                    raw.append(dict(ring=n,variant=var,world=world,layer=t,home=a,far=b,
                                    massmode_plus_loss=lp,massmode_minus_loss=lm,still_inside=live))
                for k,v in readings_here.items():
                    rows.append(dict(ring=n,variant=var,world=world,reading=k,real=v.real,imag=v.imag))
    write('observations.csv',rows);write('arrivals.csv',raw);write('checks.csv',checks)
    forecasts=read('predictions.csv')
    pred={(r['ring'],r['variant'],r['model'],r['reading']):complex(float(r['real']),float(r['imag'])) for r in forecasts}
    obs={(r['ring'],r['variant'],r['world'],r['reading']):complex(float(r['real']),float(r['imag'])) for r in read('observations.csv')}
    scores=[];ambiguity=[];side=[]
    for (n,v,w,k),z in obs.items():
        for model in cfg['hypotheses']:
            p=pred.get((n,v,model,k))
            err=2 if p is None else abs(p-z)
            scores.append(dict(ring=n,variant=v,world=w,model=model,reading=k,error=err,passed=int(err<.01)))
        if w=='ordinary':
            alt=obs[(n,v,'reactive',k)]
            ambiguity.append(dict(ring=n,variant=v,reading=k,ordinary_x=z.real,ordinary_y=z.imag,reactive_x=alt.real,
                                  reactive_y=alt.imag,error_floor=abs(alt-z)/2))
        if exp=='T135' and k.endswith('_A'):
            port=k[:-2];b=obs[n,v,w,port+'_B']
            side.append(dict(ring=n,variant=v,world=w,port=port,disk_excess=abs(b-z*z)-(1-abs(z)**2)))
    write('scores.csv',scores);write('ambiguity.csv',ambiguity)
    if side:write('moment-disk.csv',side)
    plot(scores)
def plot(rows):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'svg.hashsalt':'event-exchange-b44','font.family':'DejaVu Sans'})
    groups=defaultdict(list)
    for r in rows:groups[r['world'],r['model']].append(r['error'])
    keys=list(groups);vals=[max(groups[k]) for k in keys]
    fig,ax=plt.subplots(figsize=(7.1,3.4),layout='constrained')
    ax.bar(range(len(keys)),vals,color=['#296b80' if k[0]==k[1] else '#be704c' for k in keys])
    ax.set_xticks(range(len(keys)),[w+' source\n'+m+' forecast' for w,m in keys],fontsize=8)
    ax.axhline(.01,color='black',ls='--',lw=.8,label='0.01 tolerance')
    ax.set_ylabel('Largest absolute reading error');ax.set_title(Path('experiment.txt').read_text().strip()+' · Local exchange forecasts')
    ax.legend(fontsize=8);ax.spines[['right','top']].set_visible(False)
    fig.savefig('figure.svg',metadata={'Date':None});plt.close(fig)
if __name__=='__main__':
    {'predict':predict,'held':held}[sys.argv[1]]()
