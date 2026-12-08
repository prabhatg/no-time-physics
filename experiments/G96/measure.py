import json,sys
from fractions import Fraction as F
from pathlib import Path
from math import lcm
from io_study import ROOT,read,write,checking

def poisson(charge):
    # Dirichlet Thomas elimination, without Green function.
    diag=[F(2)]*11;rhs=charge[1:12].copy()
    for i in range(1,11):
        f=-1/diag[i-1];diag[i]+=f;rhs[i]-=f*rhs[i-1]
    x=[F(0)]*13
    for i in range(10,-1,-1):x[i+1]=(rhs[i]+x[i+2])/diag[i]
    return x

def apparatus(phi,x,beta,A,B,cfg):
    waits=[1+beta*p for p in phi]
    # Waits in A-tick units. Half-tile waits occur on both ends of each bond.
    halves=[6*waits[j]/A for j in range(x+1)]
    walk=sum((halves[j]+halves[j+1] for j in range(x)),F(0))
    unit=2*walk;cycle=B*waits[x]/A
    N=cfg['radar_echoes'];K=cfg['B_periods']
    # The return of each nonce enables the next emission; accumulate integer microticks exactly.
    num,den=unit.numerator,unit.denominator
    current=0;first_return=0
    for i in range(N):
        current+=num
        if i==0:first_return=current//den
    # Remote beacons are emitted by completions of B cycles and received after the same static flight.
    be0=walk;be1=walk+K*cycle
    odd=lambda a:a.numerator//a.denominator
    return dict(first_beacon=odd(be0),last_beacon=odd(be1),first_radar_return=first_return,last_radar_return=current//den,
                exact_B_interval=cycle,exact_radar=unit,meas_B_interval=F(odd(be1)-odd(be0),K),meas_radar=F(current//den,N))

def main(out):
    cfg=json.loads((ROOT/'inputs.json').read_text());led=read(ROOT/'T32_source_ledger.csv')
    cal=read(ROOT/'G95_fitted.csv')[0];beta=F(cal['beta']);A=F(cal['A_period']);B=F(cal['B_period'])
    forecast={(r['case'],int(r['receiver']),r['model']):r for r in read(out/'forecast.csv')}
    checks=[];sources=[];prices=[];meas=[];rec=[];res=[];profiles=[]
    for case in cfg['cases']:
        f={};field_energy={}
        for when,key in [('before','energy_before'),('after','energy_after')]:
            q=[F(0)]*13
            for r in led:
                if r['case']==case:q[int(r['site'])]+=F(r[key])
            phi=poisson(q);f[when]=phi
            grad=[b-a for a,b in zip(phi,phi[1:])];E=sum(g*g for g in grad)/2;work=sum(a*b for a,b in zip(q,phi))/2
            field_energy[when]=E
            checking(checks,case+when+' support flux',float(abs(grad[0]-grad[-1]-sum(q))),1e-9)
            checking(checks,case+when+' static work',float(abs(E-work)),1e-9)
            sources.append(dict(case=case,state=when,total_bare_source=float(sum(q)),left_support=float(grad[0]),right_support=float(-grad[-1]),
                                stored_field_energy=float(E),quasistatic_source_work=float(work)))
            for site,(u,v) in enumerate(zip(q,phi)):
                profiles.append(dict(case=case,state=when,site=site,source_weight=float(u),phi=float(v),delay_multiplier=float(1+beta*v)))
        prices.append(dict(case=case,scalar_energy_before=float(field_energy['before']),scalar_energy_after=float(field_energy['after']),
                           quasistatic_external_work=float(field_energy['after']-field_energy['before'])))
        for x in cfg['clock_receivers']:
            a={when:apparatus(phi,x,beta,A,B,cfg) for when,phi in f.items()}
            for when,j in a.items():
                rec.append(dict(case=case,receiver=x,state=when,**{k:float(v) if isinstance(v,F) else v for k,v in j.items()}))
            b,p=a['before'],a['after']
            c=dict(B_frequency_change=float(b['exact_B_interval']/p['exact_B_interval']-1),B_interval_change=float(p['exact_B_interval']-b['exact_B_interval']),
                   radar_change=float(p['exact_radar']-b['exact_radar']))
            m=dict(B_frequency_change=float(b['meas_B_interval']/p['meas_B_interval']-1),B_interval_change=float(p['meas_B_interval']-b['meas_B_interval']),
                   radar_change=float(p['meas_radar']-b['meas_radar']))
            meas.append(dict(case=case,receiver=x,**m,**{'continuous_'+k:v for k,v in c.items()}))
            for model in ('common','clock_only','total_only','ignore_donor'):
                pred=forecast[case,x,model];err={k:float(pred[k])-v for k,v in c.items()}
                res.append(dict(case=case,receiver=x,model=model,**err))
                if model=='common':
                    checking(checks,case+str(x)+' continuous',max(map(abs,err.values())),1e-9)
                    for k,v in m.items():checking(checks,case+str(x)+k,abs(v-float(pred[k])),.0005 if k=='B_frequency_change' else 2/4096+1e-10)
            if case=='cut':checking(checks,'cut '+str(x),max(abs(v) for v in c.values()),1e-9)
    norm=[r for r in meas if r['case']=='normal']
    checking(checks,'normal signed clock increase',max(r['B_frequency_change'] for r in norm),1e-5,'>')
    checking(checks,'normal signed clock decrease',-min(r['B_frequency_change'] for r in norm),1e-5,'>')
    checking(checks,'radar discriminator',max(abs(r['radar_change']) for r in meas),.01,'>')
    rival=[r for r in res if r['model']=='clock_only']
    checking(checks,'clock-only local equivalence',max(abs(r['B_frequency_change']) for r in rival),1e-9)
    checking(checks,'clock-only radar fails',max(abs(r['radar_change']) for r in rival),.01,'>')
    for n,r in [('measurements',meas),('stamps',rec),('field_sites',profiles),('source_budget',sources),('field_work',prices),('rivals',res),('checks',checks)]:
        write(out,n+'.csv',r)
    print(f'{sum(r["pass"] for r in checks)}/{len(checks)} passed')
if __name__=='__main__':main(Path(sys.argv[1]))
