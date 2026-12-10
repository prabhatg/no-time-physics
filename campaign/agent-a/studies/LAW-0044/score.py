"""Blind functions use only supplied observables. Truth enters the comparison outside."""
import csv
from fractions import Fraction as F
def read(name):
    with open(name+'.csv') as src:return list(csv.DictReader(src))
def emit(name,data):
    with open(name+'.csv','w',newline='') as dst:
        w=csv.DictWriter(dst,list(data[0]),lineterminator='\n')
        w.writeheader();w.writerows(data)
def agree(a,b):return abs(a-b)<F(1,10**10)
def infer(c,w,T,H):
    if c<=F(1,4) or T<=0:return None
    d=(c-w)/(c-F(1,4))
    z=12*(d*T-H)/(3*T+15*H)
    g=160*T/(12+15*z)
    assert 0<=z<=d<=1 and 0<g<=1
    return d,z,g,9*g*z/80
data={}
for r in read('observed'):
    key=tuple(r.pop(k) for k in ('truth','link','policy'))
    data[key]={k:F(v) for k,v in r.items()}
assert len(data)==24
def mix(t,q,p,k):
    return (1-q)*data[t,'real',p][k]+q*data[t,'spare',p][k]
n=0
for r in read('forecast'):
    key=tuple(r.pop(k) for k in ('truth','link','policy'))
    for k,v in r.items():
        if v:
            assert agree(data[key][k],F(v)),(key,k,v,data[key][k])
            n+=1
print('Matched',n,'nonblank single-path forecasts.')
def cal(x):
    c=mix('I',x,'W','singlet')
    assert c==mix('S',x,'W','singlet')
    return c
transfers=[]
for r in read('transfer'):
    x,y=F(r['x']),F(r['y'])
    c=cal(x)
    def errors(p):return mix('D',y,p,'I')+mix('D',y,p,'S')
    f=errors('none')
    o=dict(law=r['law'],control=c,D_singlet=mix('D',y,'W','singlet'),naive=3*(1-c)/20,
           actual=f,after=errors('after'),before=errors('before'),joint_S=mix('D',y,'before','W1_S'),issued_wrong=5*f/16)
    for k,v in o.items():
        if k!='law':assert agree(v,F(r[k])),(r,k,v)
    assert f==8*o['joint_S']==2*o['before']-F(3,40)
    o['prediction_minus_observed']=o['naive']-f
    o['transfer_pass']=int(agree(o['naive'],f))
    transfers.append(o)
assert len(transfers)==6
emit('graded_transfer',transfers)
print('Naive transfer failures:',[v['law'] for v in transfers if not v['transfer_pass']])
results=[]
for r in read('cohorts'):
    weights={k:F(r[k]) for k in 'ISD'}
    assert sum(weights.values())==1
    x,y,g=map(F,[r['x'],r['y'],r['keep']])
    c=cal(x); pooled=wrong=F(0)
    labels={a:F(0) for a in 'ISD'}
    for t,weight in weights.items():
        sub=y if t=='D' else x
        pooled+=weight*mix(t,sub,'W','singlet')
        for a in labels:
            m=weight*g*mix(t,sub,'none',a)
            labels[a]+=m
            if t!=a:wrong+=m
    T=sum(labels.values());H=labels['D']
    est=infer(c,pooled,T,H)
    o=dict(world=r['world'],control=c,W_pool=pooled,I_seen=labels['I'],S_seen=labels['S'],D_seen=H,
           abstain=1-T,wrong=wrong,identified=int(est is not None))
    for k,v in o.items():
        if k!='world':assert agree(v,F(r[k])),(k,r,v)
    d=weights['D']
    if est is not None:assert est==(d,d*y,g,wrong)
    o.update(zip(('inferred_d','inferred_z','inferred_keep','inferred_risk'),est or ['']*4))
    o.update(wrong_among_calls=wrong/T,issued_wrong=5*wrong/16,issued_correct=5*(T-wrong)/16,issued_decline=5*(1-T)/16,issued_reject=F(11,16))
    results.append(o)
assert len(results)==5
for k in ['I_seen','S_seen','D_seen','abstain']:assert len({r[k] for r in results[:4]})==1
emit('inference',results)
for k in (0,1,2,3):
    r=results[k]
    print(r['world'],'W',r['W_pool'],'risk',r['wrong'],'inferred',r['inferred_risk'] if r['identified'] else 'unidentified')
ledger=read('issued')
assert len(ledger)==48
for r in ledger:
    def total(fields):return sum(F(r[k]) for k in fields.split())
    assert agree(total('reject correct wrong decline no_label'),1)
    assert agree(total('reject returned lost'),1)
    assert total('waste unspent')==F(r['supplied'])==30
    if r['mode']=='undo':assert total('bit_cells four_cells lost')==0
assert len(read('stage'))==6
print('All six policy forecasts, five blind cohort tests and 48 resource balances passed.')
