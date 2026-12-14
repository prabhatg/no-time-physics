"""Ideal deterministic preparations. Gate and resolution are explicit resources."""
import itertools, csv, math
from collections import Counter
alpha=.01
q=math.sqrt(4*math.pi*alpha)
N=2**20
budget=.02
def arm(m,f,g):
    # No access to subsequent modes, time stamps or arrival sequence.
    return -N*alpha*(f-g)**2/(12*math.pi*m**4)
def measure(m,f,g,sign):
    # Linearized speed ratio via independent two-field heat kernel.
    x=sign*(f-g)/q
    a=4*q**4/(8*math.pi**2*24*m**4)
    return -N*a*x**2
settings=[('null',1,0.,0.),('base',1,.05,0.),('twice',1,.1,0.),
          ('mass',2,.05,0.),('equal',1,.05,.05),('opposite',1,.05,-.05)]
rows=[]
for label,m,f,g in settings:
    pred=arm(m,f,g)
    print(label,'cycles %.10f, ±%.2f, rejects null: %s'%(pred,budget,abs(pred)>budget))
    for direction,gap,order,fault in itertools.product((-1,1),(1,7),('yz','zy'),
                ('clean','loss','overlap','unsigned','late','shift')):
        observed={}
        for pol in order:
            lag=measure(m,f,g,direction)
            assert abs(pred-lag)<1e-12
            if fault=='shift':lag+=.25
            observed[pol]=round(128*lag)/128
        if fault=='loss':observed.pop('z')
        if fault=='overlap':observed={'sum':sum(observed.values())}
        if fault=='unsigned':observed={i:v%1 for i,v in observed.items()}
        if fault=='late':observed={}
        if fault in ('loss','overlap','unsigned','late'):
            status={'loss':'missing','overlap':'unresolved','unsigned':'unresolved','late':'revoked'}[fault]
        else:
            status='success' if all(abs(pred-observed[i])<=budget for i in 'yz') else 'error'
        rows.append([label,direction,gap,order,fault,'%.10f'%pred,
                     *[observed.get(i,'') for i in ('y','z','sum')],status])
counts=Counter(row[-1] for row in rows)
assert counts==dict(success=48,error=48,missing=48,unresolved=96,revoked=48)
print(counts)
with open('records.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['setting','orientation','idle_slots','arrival','challenge','armed_cycles','y','z','sum','status'])
    w.writerows(rows)
