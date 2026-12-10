"""Compare each nonblank forecast and preserve the discrepancies."""
import csv,math
from fractions import Fraction
from collections import defaultdict,Counter
def val(x):return float(Fraction(x))
def rows(path):
    with open(path+'.csv') as f:return list(csv.DictReader(f))
def key(r):return (r['world'],r['wiring'],r['v'])
def save(name,arr):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(arr[0]),lineterminator='\n')
        w.writeheader()
        for r in arr:w.writerow({k:('%.12g'%v if isinstance(v,float) else v) for k,v in r.items()})
def signed(c,H,J):
    v=(4*c-1)/3
    if v<=.125:return None
    return (32*J-(8-6*v)*H)/v
def numbers(group,col,n):
    def total(pred):return math.fsum(float(e[col]) for e in group if pred(e))/n
    result={k:total(lambda e:e['label']==k) for k in 'ISD?'}
    result['J']=total(lambda e:e['label']=='D' and e['singlet']=='1')
    result['wrong']=total(lambda e:e['status']=='wrong')
    result['loss']=total(lambda e:e['status']=='loss')
    result['silent']=total(lambda e:e['status']=='silent')
    assert abs(sum(result[k] for k in 'ISD?')-1)<1e-10
    assert abs(result['loss']+result['silent']-result['?'])<1e-10
    return result
cal={x['v']:x for x in rows('calibration')}
trial={key(x):x for x in rows('trials')}
work={key(x):x for x in rows('ledger')}
events=defaultdict(list)
for x in rows('events'):events[key(x)].append(x)
assert len(events)==len(work)==len(trial)==64
pred=rows('forecast')
assert len(set(map(key,pred)))==64
details=[];checks=[];draws=[];cov=[]
uncertainty=defaultdict(list)
for r in pred:
    k=key(r)
    name,wire,setting=k
    scene=dict(world=name,wiring=wire,v=setting)
    N=int(trial[k]['admitted'])
    assert N+int(trial[k]['rejected'])==int(trial[k]['issued'])==320000
    assert len(events[k])==16
    pop=numbers(events[k],'conditional',1)
    observed=numbers(events[k],'count',N)
    w=work[k]
    assert abs(float(w['waste'])+float(w['unspent'])-35)<1e-10
    assert abs(float(w['reject'])+float(w['issued_return'])+float(w['issued_fail'])-1)<1e-10
    c=float(cal[setting]['cal'])
    v=(4*c-1)/3
    ch=int(cal[setting]['singlet'])/int(cal[setting]['issued'])
    H,J=pop['D'],pop['J']
    est=signed(c,H,J)
    A=signed(ch,observed['D'],observed['J'])
    assert (est is None)==(A is None)==(r['estimated']=='')
    variance=None
    if est is not None:
        variance=J*(6+24/v)**2+(H-J)*(6-8/v)**2-est**2
    stats=dict(cal=c,I=pop['I'],S=pop['S'],H=H,J=J,wrong=pop['wrong'],abstain=pop['?'],
               estimated=est,variance=variance,recovery=float(w['recovery']),issued_wrong=pop['wrong']*5/16)
    for label,a in stats.items():
        if r[label]=='':
            assert a is None
            continue
        expected=val(r[label])
        checks.append(dict(**scene,field=label,predicted=expected,measured=a,difference=a-expected,
                           status='PASS' if abs(a-expected)<=1e-10 else 'FAIL'))
    delta='' if est is None else est-pop['wrong']
    details.append(dict(**scene,**stats,missing=pop['loss'],intrinsic=pop['silent'],bias=delta))
    sd=z=grad=share=''
    if est is not None:
        grad=(6*H-est)/v
        share=16*c*(1-c)/(9*int(cal[setting]['issued']))
        sd=math.sqrt(variance/N+grad*grad*share)
        z=(A-est)/sd
        uncertainty[setting].append((name+'_'+wire,grad,variance/N,share))
    draws.append(dict(**scene,admitted=N,visibility_hat=(4*ch-1)/3,H_hat=observed['D'],J_hat=observed['J'],
        signed=A,expected=est,empirical_wrong=observed['wrong'],se=sd,z=z,
        status='NO_CALL' if A is None else 'WARN' if abs(z)>4.5 else 'IN_RANGE'))
for setting,items in uncertainty.items():
    for a,g,u,b in items:
        for c,h,_,_ in items:
            cov.append(dict(v=setting,row=a,col=c,shared=g*h*b,covariance=g*h*b+(u if a==c else 0.)))
save('scores',checks);save('population',details);save('samples',draws);save('covariance',cov)
fails=[x for x in checks if x['status']=='FAIL']
print('Nonblank forecasts',len(checks),'discrepancies',len(fails),dict(Counter(x['field'] for x in fails)))
print('Failed worlds',sorted({x['world'] for x in fails}))
print('Largest absolute discrepancy %.10f'%max(abs(x['difference']) for x in checks))
print('Finite sample',dict(Counter(x['status'] for x in draws)))
print('Largest |z| %.6f'%max(abs(x['z']) for x in draws if x['z']!=''))
print('Shared covariance cells',len(cov))
# Replay guard for the recorded failure set. This is a post-score check.
assert len(checks)==672 and len(draws)==64 and len(cov)==768
assert len(fails)==30 and {r['field'] for r in fails}=={'recovery'}
assert {(r['world'],r['wiring'],r['v']) for r in fails}=={
    (k,b,v) for k in ('clean','flat_A','flat_B','unequal','linked_D')
    for b in ('direct','keyed') for v in ('1/2','1/4','0')}
assert sum(r['status']=='NO_CALL' for r in draws)==16
