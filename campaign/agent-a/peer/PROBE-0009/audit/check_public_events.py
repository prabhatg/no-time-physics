"""Recount all commissioning events and test a joint pure-state response calibration."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import numpy as np
from calibration_check import ALL_CELLS, POINTERS, STATES, TRITS, solve, spin_factor


def read_commissioning(filename, cal):
    raw=gzip.decompress(filename.read_bytes())
    digest=hashlib.sha256(raw).hexdigest()
    if digest!='1ad1f088b7677be87a348fc8c537198b0c1cbe1f2d9087f8f88193e1cdac1bd5':
        raise ValueError('unexpected commissioning stream')
    cols={}
    for line in raw.decode('ascii').splitlines():
        name,*payload=line.split('\t')
        if name in cols:
            raise ValueError('duplicate cohort')
        cols[name]=payload
    expected={f'pure/{state}' for state in STATES} | {f'source_{p}_only' for p in POINTERS}
    spin_keys=['analyzer_coil_off_x_no_pointers','analyzer_coil_off_x_with_pointers']
    assert set(cols)==expected|{'source_linked',*spin_keys}
    def recount(data, row, labels):
        assert len(data)==row['issued']
        assert {k:data.count(symbol) for k,symbol in labels.items()}=={k:row[k] for k in labels}
    trit=dict(zip(TRITS,'EL?'))
    for key in spin_keys:
        (col,)=cols[key]
        recount(col,cal[key],{'plus':'+','minus':'-','missing':'?'})
    for p in POINTERS:
        name=f'source_{p}_only'
        (col,)=cols[name]
        recount(col,cal[name],trit)
    def counts(group):
        assert len(group)==3 and len(set(map(len,group)))==1
        counted=Counter(zip(*group))
        return np.array([counted[tuple(trit[v] for v in cell)] for cell in ALL_CELLS])
    n=counts(cols['source_linked'])
    assert n.tolist()==[cal['source_linked']['cells']['_'.join(k)] for k in ALL_CELLS]
    direct=[]
    for state in STATES:
        data=cols['pure/'+state]
        for col,p in zip(data,POINTERS):
            recount(col,cal['pointer_calibration'][p][state],trit)
        # Half a pseudocount in each pure joint cell for the sensitivity fit.
        row=counts(data)+.5
        direct.append(row/row.sum())
    M=np.array(direct).T
    w=np.repeat(1/6,6)
    for _ in range(300):
        u=w*(M.T@(n/(M@w)))/n.sum()
        if np.max(abs(u-w))<1e-14:
            w=u
            break
        w=u
    checks=solve(cal)
    ids=[ALL_CELLS.index(tuple(x.split('_'))) for x in checks['cells']]
    p=(M@w)[ids]
    s=(M@(w*np.array([spin_factor(z,1) for z in STATES])*checks['shared_coil_off']))[ids]
    return dict(commissioning_raw_sha256=digest,cohorts=len(cols),issued=sum(len(row[0]) for row in cols.values()),
                every_commissioning_count_reproduced=True,alternative_response='Per ordered state, direct joint trit frequencies from the pure event stream with Jeffreys half-count in each cell.',
                alternative_weights=w.tolist(), max_abs_frequency_change=float(max(abs(p-checks['attainable_freq']))),
                max_abs_signed_per_issue_change=float(max(abs(s-checks['signed_per_issue']))))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('calibration',type=Path)
    p.add_argument('raw_gz',type=Path)
    a=p.parse_args()
    print(json.dumps(read_commissioning(a.raw_gz,json.loads(a.calibration.read_bytes())),indent=2))
