"""Merge independent cases and score the protocol without fitting parameters."""
import csv
from pathlib import Path
import numpy as np
from g87_audit import write_audit
from run import CACHE, STATE_DIR, csv_write

def read(path):
    with open(path,newline='') as f:
        return list(csv.DictReader(f))

def main():
    flat = []
    for name in ('records','checks'):
        files = sorted(CACHE.glob(f'{name}_*.csv'))
        if len(files)!=8: raise ValueError(f'{name} has {len(files)} cases, expected eight')
        rows = [row for f in files for row in read(f)]
        csv_write(f'{name}.csv',rows)
        if name=='records': flat = rows
    by_case={(r['packet'],float(r['mirror']),float(r['original']),r['model'],float(r['gate']),r['port']):r for r in flat}
    get=lambda p,v,o,m,t,port,k: float(by_case[p,v,o,m,t,port][k])
    tests=[]
    def emit(test,packet,value,relation,threshold):
        ok=value<threshold if relation=='<' else value>threshold
        tests.append(dict(test=test,packet=packet,value=value,relation=relation,threshold=threshold,passed=ok))
    for p in ('reference','held'):
        emit('parity_returned_ack',p,get(p,8,0,'parity',216,'reflected','ack'),'<',1e-10)
        emit('parity_open_positive',p,get(p,0,0,'parity',216,'transmitted','ack'),'>',.5)
        emit('finite_returned_ack',p,get(p,8,0,'finite',216,'reflected','ack'),'>',.02)
        emit('upstream_false_commit',p,get(p,0,8,'parity',180,'reflected','commit'),'>',.5)
        emit('upstream_ack_null',p,get(p,0,8,'parity',180,'reflected','ack'),'<',1e-10)
    csv_write('predictions.csv',tests)
    g86=read('G86_records.csv')
    old=[r for r in g86 if r['token_sites']=='14' and float(r['barrier'])==8 and
         r['armed']=='True' and r['writer']=='True' and float(r['gate'])==180 and r['port']=='reflected']
    controls=[dict(packet=r['packet'],prior_commit=r['commit'],
                   replayed_commit=get(r['packet'],0,8,'parity',180,'reflected','commit'),
                   error=get(r['packet'],0,8,'parity',180,'reflected','commit')-float(r['commit'])) for r in old]
    assert len(controls)==2 and all(abs(r['error'])<1e-9 for r in controls)
    csv_write('prior_control.csv',controls)
    late=read('late_gates.csv')
    difference=0.
    for r in late:
        if float(r['gate'])==216:
            for k in ('probability','commit','ack','capture','ack_and_commit','all_ack','all_downstream','all_capture'):
                difference=max(difference,abs(float(r[k])-get(r['packet'],8,0,'finite',216,r['port'],k)))
    assert difference<1e-8
    csv_write('domain_check.csv',[dict(quantity='max_overlap_or_population_difference',residual=difference)])
    cases=[]
    for model in ('disabled','parity','finite'):
        with np.load(STATE_DIR/f'{model}.npz',allow_pickle=False) as s:
            cases.append({key: s[key].item() if s[key].ndim==0 else s[key] for key in s})
    write_audit(cases)
    print(f'{sum(x["passed"] for x in tests)}/{len(tests)} frozen packet-level comparisons passed')
    print(f'Enlarged-rail change at primary gate: {difference:.3g}')
if __name__=='__main__':
    main()
