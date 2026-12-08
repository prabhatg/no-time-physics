"""Forecast with the short-record file and operator request only. No evaluator imports."""
from pathlib import Path
from collections import defaultdict
import numpy as np
from common import load,selected,STATES,write_csv,format_row

def decode(plus):
    return np.array([1]+[2*x-1+1j*(2*y-1) for x,y in plus])

def local_kernel(c):
    return {round(2*a['stamp']):a['frequency']*decode(a['plus']) for a in c['short_return']}

def compose(c,n):
    unit=local_kernel(c);dist={0:np.ones(4,complex)}
    for _ in range(n):
        nxt=defaultdict(lambda:np.zeros(4,complex))
        for d,v in dist.items():
            for k,z in unit.items():nxt[d+k]+=v*z
        dist=nxt
    return dist

def predict_route(route,n,det,c,N):
    arrival=compose(c,n);age_ports=[np.array([[1]*4,[0]*4,[0]*4],complex)]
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
    for route,n in plan['blind_launch_commands'].items():
        for detector in selected(exp):
            if detector=='rod':
                short=next(i for i,_,x in c['rod_contact_sweep'] if x)
                rows.append(dict(route=route,placements=n*short))
            else:
                rows+=predict_route(route,n,detector,c,plan['deadline_half_slots'])
    write_csv('forecast.csv.gz',rows)
if __name__=='__main__':main()
