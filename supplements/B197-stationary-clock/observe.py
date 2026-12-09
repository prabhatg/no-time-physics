"""Recover physical port probabilities from tomography and verify full graph constraints."""
from pathlib import Path
import csv
import json
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
def read(filename):
    with (root/filename).open() as f:
        return list(csv.DictReader(f))
I=np.eye(2,dtype=complex)
def rotate(t):
    return np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]],complex)
def phase(t):
    return np.diag([1,np.exp(1j*t)])

def evaluate(row):
    beta=2*math.atan(float(row['s']))
    a,b=[float(row[k])*math.pi for k in ('a_over_pi','b_over_pi')]
    if row['reverse']=='1':a=-a
    # Six physical contacts, two closed routes with a common preparation.
    edges=[(0,1,I),(1,2,phase(a)),(2,0,I),(0,3,rotate(-beta/2)),(3,4,phase(b)),(4,0,rotate(beta/2))]
    chart=[rotate(0.19*(i+1))@phase(.47*i) if row['chart']=='1' else I for i in range(5)]
    d=np.zeros((12,10),complex)
    link=[]
    for i,(u,v,m) in enumerate(edges):
        m=chart[v]@m@chart[u].conj().T
        d[2*i:2*i+2,2*v:2*v+2]=I
        d[2*i:2*i+2,2*u:2*u+2]=-m
        link.append(m)
    def ports(x):
        probs=[]
        for group in [link[:3],link[3:]]:
            final=x
            for contact in group:final=contact@final
            neg=(x-final)/2; pos=(x+final)/2
            p,q=[float((v.conj()@v).real) for v in [neg,pos]]
            assert abs(p+q-1)<2e-14
            probs.append(p)
        return sum(probs)/2
    h,v=I[:,0],I[:,1]
    ph,pv=ports(h),ports(v)
    re=ports((h+v)/2**.5)-(ph+pv)/2
    im=(ph+pv)/2-ports((h+1j*v)/2**.5)
    op=np.array([[ph,re+1j*im],[re-1j*im,pv]])
    eig,vec=np.linalg.eigh(op)
    q=ports(vec[:,0])
    assert abs(q-eig[0])<2e-14
    sv=np.linalg.svd(d,compute_uv=False)
    size=int(np.sum(sv<1e-9))
    # Each of two serial half-length links has independent compliance 1/(2k).
    f,k=float(row['load']),float(row['stiffness'])
    lengths=[sum(1+force/(2*k) for _ in range(2)) for force in (f,f+.4)]
    mark=(1-q)*lengths[0]+q*lengths[1]
    return q,size,mark,sv[-1]
pred={x['case']:x for x in read('forecasts.csv')}
records=[]
for case in read('cases.csv'):
    name=case['case']
    x={'case':name,'status':case['status']}
    if case['status']=='returned':
        q,n,mark,sv=evaluate(case)
        f=pred[name]
        x.update(p_minus=q,nullity=n,span=mark,smallest_constraint_singular=sv,
                 probability_error=float(f['negative_probability'])-q,
                 rival_probability_error=float(f['rival_negative'])-q,
                 nullity_error=int(f['nullity'])-n,span_error=float(f['span'])-mark,
                 rival_span_error=float(f['rival_span'])-mark)
    records.append(x)
with (root/'scores.csv').open('w') as fp:
    w=csv.DictWriter(fp,fieldnames=list(records[0]))
    w.writeheader();w.writerows(records)
valid=[r for r in records if r['status']=='returned']
audit={'issued':len(records),'returned':len(valid),'missed':1,'exhausted':1,
       'max_probability_error':max(abs(r['probability_error']) for r in valid),
       'max_mark_error':max(abs(r['span_error']) for r in valid),
       'nullity_mismatches':sum(r['nullity_error']!=0 for r in valid),
       'separate_input_rival_probability_misses':sum(abs(r['rival_probability_error'])>2e-10 for r in valid)}
(root/'summary.json').write_text(json.dumps(audit,indent=2)+'\n')
plt.rcParams.update({'svg.hashsalt':'fixedspace-B197','svg.fonttype':'none','font.size':9})
fig,ax=plt.subplots(figsize=(7.5,3.5),layout='constrained')
ax.barh([r['case'].replace('_',' ') for r in valid],[r['p_minus'] for r in valid],color='#365d7b')
ax.set_xlabel('Smallest negative-port probability for a single common input')
ax.invert_yaxis()
fig.savefig(root/'figure.svg',metadata={'Date':None})
