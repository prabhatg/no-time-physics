"""Independent signed integer and trigonometric checks. Reads generated tables only."""
import csv,math,json
def read(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))
def close(x,y):
    assert abs(float(x)-y)<1e-10,(x,y)
def verify(row,k):
    a=2*math.pi*k/17
    d=(1-math.cos(a))/2
    close(row['dark'],d)
    close(row['work'],d/2)
    close(row['sin_L_minus_R'],math.sin(a))
controls=read('controls')
assert len(controls)==66
for row in controls:
    m=row['preparation']
    k=int(row['link'])
    if row['law']=='joint':
        verify(row,int(m) if k>=8 else 0)
    else:
        coef=[1,1,2,2,1,0,1,-2][k-1]
        if m=='independent':
            d=(1-math.cos(8*math.pi*coef/17))/4
            close(row['dark'],d)
            close(row['work'],d/2)
            close(row['sin_L_minus_R'],0)
        else:
            verify(row,{'01':-4,'10':4}.get(m,0)*coef)
trials=read('trials')
assert {(int(t['trial']),int(t['case'])) for t in trials}=={(k,c) for k in range(64) for c in range(2)}
assert len(trials)==128
stats={}
for k,b in [(6,5),(7,3),(8,2)]:
    ratios=[]
    for t in trials:
        err=float(t['err'+str(k)])
        bound=2*math.sqrt(6)*(math.sqrt(float(t['D1']))+math.sqrt(float(t['D'+str(b)])))
        close(t['bound'+str(k)],bound)
        if t['case']=='0':
            assert max(float(t[f'D{i}']) for i in range(1,9))<1e-10
            assert err<1e-10
        else:
            assert 0<err<=bound+1e-10
            ratios.append(err/bound)
    stats[str(k)]=round(max(ratios),6)
s=read('solutions')
assert {(int(t['alpha']),int(t['beta'])) for t in s}=={(a,b) for a in range(17) for b in range(17)}
other=read('neutral')
assert len(other)==64
for row in other:
    a,b=map(int,[row['A'],row['B']])
    # The competing maps are diagonal, so the two superposition probes have equal weights.
    def bits(k): return [k] if k<2 else [0,1]
    for name in ['x0','xr','xu','y','z']:
        phases=[]
        for i in bits(a):
            for j in bits(b):
                k={'linear':1,'binary':1+4*(i if name.startswith('x') else j),
                   'energy3':1+4*(name in ['xu','z']),'parity':1+4*(i^j)}[row['case']]
                phases.append(2*math.pi*k/17)
        for suffix,fn in [('_re',math.cos),('_im',math.sin)]:
            close(row[name+suffix],sum(map(fn,phases))/len(phases))
out=dict(max_perturbed_error_over_bound=stats,exact_cases=64,perturbed_cases=64,
         controls=len(controls),neutral_rows=len(other),solutions=len(s))
open('results.json','w').write(json.dumps(out,indent=2)+'\n')
print('verified',out)
