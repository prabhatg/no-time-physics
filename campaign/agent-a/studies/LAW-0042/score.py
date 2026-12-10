"""Exact checks of saved tables, including expectation denominators."""
from fractions import Fraction as Q
import csv

def read(path):
    with open(path) as f:return list(csv.DictReader(f))

def compare(expected,actual,fields,count):
    exp=read(expected)
    obs=read(actual)
    assert len(exp)==len(obs)==count
    def key(x):return tuple(x[k] for k in fields)
    table={key(x):x for x in obs}
    assert len(table)==count
    for e in exp:
        row=table.pop(key(e))
        for k in e:
            if k not in fields:assert Q(e[k])==Q(row[k]),(row,k,e[k])
    assert not table
    return obs

def invert(w,v,ordered=False):
    i=1-4*w
    s=2-8*v if ordered else 1-4*v
    return (i,s,1-i-s)

ports=compare('ports.csv','control.csv',['fault','n','mask'],96)
diag=compare('forecast.csv','diagnostics.csv',['fault','policy'],18)
for r in ports:
    assert sum(Q(r[x]) for x in ('A_only','B_only','neither','no_port_hit','hit'))==1
    assert Q(r['hit'])+Q(r['miss'])==1
    assert Q(r['supplied'])==Q(r['heat'])+Q(r['unused'])
stage=read('marks.csv')
assert len(stage)==288
for r in stage:assert (int(r['reading'])>=51)==(r['mask']=='1111')
costs=read('resources.csv')
assert len(costs)==36
for x in costs:
    assert Q(x['test_pass'])+Q(x['test_fail'])+Q(x['B_rejected'])==1
    assert Q(x['supplied'])==Q(x['heat'])+Q(x['unused'])
    assert Q(x['tape_blanks_used'])==Q(x['result_bits_kept'])
    if x['mode']=='reverse':
        assert Q(x['result_bits_kept'])==0 and Q(x['test_fail'])==0
print('All 96 ports, 288 offsets, 18 diagnostics and 36 resource rows agree.')
rows=[]
for a,b,c in [(1,0,0),(0,1,0),(0,0,1),(1,2,5)]:
    weights=tuple(Q(t,a+b+c) for t in (a,b,c))
    law=dict(zip(['intact','slip','damage'],weights))
    def mean(policy,field):
        return sum(law[r['fault']]*Q(r[field]) for r in diag if r['policy']==policy)
    w=mean('W','first')
    v=mean('V','first')
    seq=mean('WV','second')
    assert mean('WD','second')==v
    assert invert(w,v)==invert(w,seq,True)==weights
    naive=invert(w,seq)
    assert naive==(weights[0],weights[1]/2,weights[2]+weights[1]/2)
    issued=w*Q(5,16)*Q(1,8)
    if a==0:assert issued==Q(5,512)
    rows.append([*weights,w,v,seq,issued,*naive,*invert(w,seq,True)])
    print('W, fresh V, V after W:',str(w),str(v),str(seq),'uncorrected slip fraction:',str(naive[1]))
with open('inference.csv','w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('intact slip damage W V V_after_W issued_W_even naive_i naive_s naive_d corrected_i corrected_s corrected_d'.split())
    out.writerows(rows)
