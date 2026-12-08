"""Forecast with the short-record file and operator request only. No evaluator imports."""
from pathlib import Path
from collections import defaultdict
import numpy as np
from common import load,cases,models,STATES,write_csv,format_row

def decode(plus):
    return np.array([1]+[2*x-1+1j*(2*y-1) for x,y in plus])

def memory_law(c,n,model,lam):
    """Observable two-delay classes. The state retains two labels for the next event."""
    one=c['home_returns']['1'];two=c['home_returns']['2']
    stamps=[round(2*x['stamp']) for x in one]
    pi=[x['frequency'] for x in one]
    phase=[decode(x['plus']) for x in one]
    q=two[0]['frequency']/pi[0]
    # Canonical orientation from stationary, reversible, balanced two-state preparation.
    if model=='iid': q=.5
    live={(i,i,stamps[i]):pi[i]*phase[i] for i in (0,1)}
    for k in range(1,n):
        nxt=defaultdict(lambda:np.zeros(4,complex))
        for (a,b,d),v in live.items():
            for j in (0,1):
                f=q if j==b else 1-q
                if k>=2: f=lam*float(j==a)+(1-lam)*f
                nxt[b,j,d+stamps[j]]+=f*v*phase[j]
        live=nxt
    dist=defaultdict(lambda:np.zeros(4,complex))
    for (_,_,d),v in live.items():dist[d]+=v
    return dist

def predict_route(route,n,det,c,N,model,lam):
    arrival=memory_law(c,n,model,lam);age_ports=[np.array([[1]*4,[0]*4,[0]*4],complex)]
    contacts=[1.]
    transfer=np.zeros((4,3,3),complex)
    for row in c['ports']:
        i,j=(STATES.index(row[k]) for k in ('before','after'))
        transfer[:,i,j]=row['frequency']*decode(row['plus'])
    for _ in range(N):
        prev=age_ports[-1]
        contacts.append(contacts[-1]+(prev[2,0]*transfer[0,2,0]).real)
        age_ports.append(np.einsum('ij,jik->kj',prev,transfer))
    Q=np.zeros((4,4))
    f=np.array([r['advance'] for r in c['counter']])
    b=np.array([r['retreat'] for r in c['counter']])
    for x,row in enumerate(c['counter']):
        Q[x,x]=row['stay']
        if x<3:Q[x,x+1]=f[x]
        if x:Q[x,x-1]=b[x]
    start=np.eye(4)[0]
    occupancy=[start@np.linalg.matrix_power(Q,k) for k in range(N+1)]
    hit=np.array([0.]+[p[-1]*f[-1] for p in occupancy[:-1]])
    uf=np.array([0.]+[p@f for p in occupancy[:-1]])
    db=np.array([0.]+[p@b for p in occupancy[:-1]])
    # Independent reference courier uses separately convolved local short-unit records.
    witness={d:v[0].real for d,v in arrival.items()}
    w=c['work_meter'];eh=c['capture_efficiency']['home'];eb=c['capture_efficiency']['bypass']
    answer=[]
    for t in range(1,N+1):
        out=np.zeros(4);z=np.zeros(3,complex);miss=0.;visits=0.;stats=np.zeros(8)
        for r,v in arrival.items():
            p=v[0].real
            starts=witness if det=='independent' else {r:1.}
            for s,ps in starts.items():
                age=t-s
                if age==0:stats[0]+=p*ps
                h=hit[age] if age>=0 else 0.
                remainder=(occupancy[age].sum() if age>=0 else 1.) if t==N else 0.
                regs=(age_ports[t-r] if t>=r else np.zeros((3,4),complex))
                home,by=(regs[0,0].real*eh,regs[2,0].real*eb)
                out+=p*ps*np.array([h*home,h*by,h*(1-home-by),remainder])
                z+=ps*v[1:]*regs[0,1:]*eh*h
                if t>=r:
                    miss+=p*ps*(h+remainder-h*home)
                    visits+=p*ps*((h+remainder)*contacts[t-r]-h*home)
                stats[1]+=p*ps*h
                if age>=0:
                    stats[2]+=p*ps*uf[age];stats[3]+=p*ps*db[age]
                    stats[4]+=p*ps*(4*h+(occupancy[age]@np.arange(4) if t==N else 0.))
                    stats[5]+=p*ps*(h+remainder)*w['arm']
                stats[6]+=p*ps*h*w['read']
                stats[7]+=p*ps*h*(home*w['home']+by*w['bypass'])
        answer.append(format_row(route,det,t,out,z,miss,visits,stats))
    return answer

def main():
    c,plan=load('short-records.json'),load('plan.json')
    exp=Path('id.txt').read_text().strip()
    rows=[]
    if exp=='T124': triple=load('three-record.json')
    for route,n in plan['blind_launch_commands'].items():
        if exp=='G187':
            span={k:next(i for i,_,x in sweep if x) for k,sweep in c['rod_contact_sweep'].items()}
            rows.append(dict(route=route,placements=span['1']+(n-1)*(span['2']-span['1']),unit_only=n*span['1']))
            continue
        for case in cases(exp):
            for detector in ('encounter','independent'):
                for model in models(exp):
                    lam=0.
                    if model=='lag2':lam=plan['second_order_candidate']
                    if model=='triple':
                        p0=c['home_returns']['1'][0]['frequency']
                        p00=c['home_returns']['2'][0]['frequency']
                        q=p00/p0
                        lam=(triple[route]['earliest_probability']/p00-q)/(1-q)
                        if case=='erased':lam=0.
                    data=predict_route(route,n,detector,c,plan['deadline_half_slots'],model,lam)
                    rows.extend([dict(**r,case=case,model=model,inferred_lag_weight=lam) for r in data])
    write_csv('forecast.csv.gz',rows)
if __name__=='__main__':main()
