"""Compare frozen calls to physical records. No apparatus imports."""
import csv
from collections import Counter
from infer import compatible,transfer

def read(path):
    with open(path+'.csv') as f:
        return list(csv.DictReader(f))
def write(path,rows):
    with open(path+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

cat=read('catalog')
trained={t['hypothesis'] for t in cat}
cases=read('cases')
observed=read('records')
pred=read('forecast')
assert len(cases)==len(observed)==len(pred)==168
assert len({r['id'] for r in cases})==168
checks=[]
out=[]
for case,rec,pre in zip(cases,observed,pred):
    i=case['id']
    assert rec['id']==pre['id']==i
    r={k:int(v) if v else '' for k,v in rec.items() if k!='id'}
    yhat=transfer(*(r[x] for x in ('mx','fx','mh','fh','mk','fk')))
    row={'id':i,**r}
    for v in ('endpoint','clocks','full'):
        row[v]=compatible(r,cat,case['boundary'],v)
        if case['kind'] in trained:assert case['kind'] in row[v].split('|')
    actual=r['fy']-r['my'] if yhat is not None else ''
    row.update(error=actual-yhat if actual!='' else '',predict_dy=yhat if yhat is not None else '',
               blind_dy=3000 if actual!='' else '',blind_error=actual-3000 if actual!='' else '')
    assert set(pre)==set(row)
    for k,x in row.items():
        if k=='id':continue
        checks.append(dict(id=i,field=k,registered=pre[k],observed=x,
                           status='match' if str(x)==pre[k] else 'mismatch'))
    kind=case['kind']
    report=dict(id=i,kind=kind,boundary=case['boundary'],zero=case['zero'],lost=case['lost'],
                listed=int(kind in trained),actual_dy=actual)
    for k in ('predict_dy','error','blind_error','endpoint','clocks','full'):report[k]=row[k]
    def label(name):
        x=row[name]
        if x=='NONE':return 'no fit'
        if '|' in x:return 'multiple'
        return 'unique correct' if x==kind else 'unique wrong'
    for k in ('endpoint','clocks','full'):report[k+'_call']=label(k)
    out.append(report)
write('scores',checks)
write('results',out)
print('Field consistency including blank decisions',Counter(r['status'] for r in checks))
for k in ('error','blind_error','endpoint_call','clocks_call','full_call'):
    print(k,Counter(str(r[k]) for r in out))
for flag in (0,1):
    for boundary in ('material','inclusive'):
        rows=[r for r in out if r['listed']==flag and r['boundary']==boundary and r['lost']=='0']
        print('listed',flag,boundary,'complete',len(rows),Counter(r['full_call'] for r in rows))
assert all(r['status']=='match' for r in checks)
assert sum(x['error']==0 for x in out)==75 and sum(x['blind_error']==0 for x in out)==36
assert sum(x['error']==15 for x in out)==9 and sum(x['error']=='' for x in out)==84
