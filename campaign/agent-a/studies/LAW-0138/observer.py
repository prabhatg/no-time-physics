"""No stochastic sampling. ROM predicate from outward intervals, evaluator uses independent slabs."""
import math,csv,itertools,collections
# Milliscale readings. Conservatively bound phase magnitude in [.55, 2.55].
def lock(mu,p):
    if mu<=1 or p< -1:return 0
    lo=max(0,p-1)/1000
    hi=(p+1)/(mu-1)
    if lo>hi:return 0
    if 3*hi-1.065+.02<=-.55 and 3*lo-1.065-.02>=-2.55:return -1
    if 3*lo-1.065-.02>=.55 and 3*hi-1.065+.02<=2.55:return 1
    return 0
def meter(G):
    # Integer readings certified within .001 of true values.
    return [range(math.ceil(z*1000-1),math.floor(z*1000+1)+1)
            for z in (math.cos(G),G*math.sin(G))]
def toggle(i,armed,ready,source,left,right):
    if not armed or not ready:return source,left,right
    if i==-1:return left,source,right
    if i==1:return right,left,source
    return source,left,right
for i,armed,ready in itertools.product((-1,0,1),(False,True),(False,True)):
    for state in itertools.product((0,1),repeat=3):
        y=toggle(i,armed,ready,*state)
        assert sum(state)==sum(y) and toggle(i,armed,ready,*y)==state
cases=collections.Counter()
totals=collections.defaultdict(lambda:[0]*6)
rows=[]
with open('slabs.csv') as f:
    tab={r['signs']+r['g_abs']:complex(float(r['relative_real']),float(r['relative_imag']))
         for r in csv.DictReader(f)}
def score(amp):
    return .5*(1+(amp*complex(math.cos(-1.065),math.sin(-1.065))).imag)
for G in (0.,.3,.8):
    worst=1
    for mu,p,word,spacing,phase,fault in itertools.product(*meter(G),('PPMM','PMPM','MMPP','MPMP'),
        ('short','long'),(-.02,.02),('clean','late','missing','overlap','changed','withheld')):
        i=lock(mu,p)
        assert i==(1 if G==.8 else -1)
        armed=fault!='late'
        ready=fault!='withheld'
        kept,L,R=toggle(i,armed,ready,1,0,0)
        assert L+R+kept==1
        # A changed target has the same scout memory but a different pump after the split.
        actual=(.3 if G==.8 else .8) if fault=='changed' else G
        amp=tab[word+str(actual)]*complex(math.cos(phase),math.sin(phase))
        high=score(amp)
        success=high if R else 1-high
        status={'late':'revoked','missing':'missing','overlap':'unresolved',
                'withheld':'no_work'}.get(fault,'delivered')
        if status!='delivered':success=0.
        if fault=='clean':
            assert success>=.75
            worst=min(worst,success)
        if fault=='changed':assert success<.5
        cases[status]+=1
        error=(1-success if status=='delivered' else 0.)
        row=totals[fault]
        for j,v in enumerate([1,success,error,kept,L,R]):row[j]+=v
        rows.append([G,mu,p,word,spacing,phase,fault,i,kept,L,R,status,
                     '%.12g'%success,'%.12g'%error])
    print('G, readings, worst conditional',G,[list(t) for t in meter(G)],worst)
for x in [(500,300),(0,0)]:assert lock(*x)==0
print('ambiguous lens blank holds source',toggle(0,1,1,1,0,0))
print('denominators',len(rows),cases)
for key,values in totals.items():print(key,'n E[ok] E[error] held L R',*values)
with open('records.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['g_abs','width_milli','convergence_milli','word','spacing','phase_error',
        'challenge','ROM','held','left','right','status','success_weight','error_weight'])
    w.writerows(rows)
for sel in (['clean'],['clean','changed']):
    sub=[r for r in rows if r[0]>0 and r[6] in sel]
    rate=lambda i:sum(float(r[i]) for r in sub)/len(sub)
    high=sum(float(r[-2] if r[10] else r[-1]) for r in sub)/len(sub)
    print('equal non-null prior',sel,len(sub),'forecast',rate(-2),'best constant',max(high,1-high))
