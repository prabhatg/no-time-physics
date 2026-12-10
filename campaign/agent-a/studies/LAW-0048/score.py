"""Isolate the reader; evaluate both public-port and first-contact versions."""
import csv,io,subprocess,sys
from collections import defaultdict,Counter
from fractions import Fraction as F
from pathlib import Path

def load(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def save(name,fields,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields)
        w.writerows(rows)
def C(x):return (x+1/x)/2
def compare(x,b,i):
    if b['gate']!='compatible':return 'withhold'
    return 'in' if F(b[i+'_lo'])<=x<=F(b[i+'_hi']) else 'out'
def response(rows):
    return tuple((a['source'],a['target'],a['id'],a['emit'],a['reported']) for a in rows)

data=defaultdict(list)
for row in load('counts'): data[row['case'],row['offset']].append(row)
keys=list(data)
fields='source target id emit'.split()
for mode in ['reported','first']:
    stream=io.StringIO()
    w=csv.writer(stream,lineterminator='\n')
    w.writerow(['batch',*fields,'reported'])
    for i,key in enumerate(keys):
        for row in data[key]:w.writerow([i,*[row[k] for k in fields],row[mode]])
    # Both runs use the same unmodified code. No label, design, energy or phase input.
    Path(mode+'_bands.csv').write_text(subprocess.check_output(
        [sys.executable,'reader.py'],input=stream.getvalue(),text=True))
bands=load('reported_bands')
taps=load('first_bands')
assert len(bands)==len(keys)==len(taps)==36
# Reveal independent targets only after both predictions exist.
rail={(r['case'],r['offset']):r for r in load('rail')}
mat={r['case']:r for r in load('material')}
rays=defaultdict(list)
for r in load('pulses'):rays[r['case']].append(r)
results=[]
for i,(case,off) in enumerate(keys):
    b=bands[i]
    assert int(b['batch'])==i==int(taps[i]['batch'])
    alias=int(response(data[case,off])==response(data['large',off]))
    miss=sum(r['reported']=='NA' for r in data[case,off])
    m=mat[case]
    l=rail[case,off]
    x=10*(F(l['sample'])-F(l['zero']))/(F(l['reference'])-F(l['zero']))
    slope={}
    for r in rays[case]:
        link=r['source']+r['target']
        if r['reported']!='NA':
            h=F(r['reported'])/int(r['emit'])
            assert slope.setdefault(link,h)==h
        if link=='PB':e=F(r['energy'])
    R='NA'
    if b['rlo']!='NA':
        R=(C(slope['PB'])+C(slope['MB']))/2-C(slope['OP'])*C(slope['OB'])
        assert F(b['rlo'])<=R<=F(b['rhi'])
    s,lost,v,q=map(F,[m[k] for k in ('survival','export','visibility','double')])
    calls=[compare(t,b,k) for t,k in zip([x,e,s,v,q],['span','recoil','survival','visibility','double'])]
    results.append([i,case,off,b['gate'],miss,alias,int(taps[i]['gate'] not in ['missing','asymmetric']),*calls,
                    int(s==v),x,e,s,lost,v,q,R])
reg={r['case']:r for r in load('forecast')}
header=list(next(iter(reg.values())))
save('results',['batch','case','offset',*header[1:]],results)
scores=[]
for r in load('results'):
    for k in header[1:]:
        y=reg[r['case']][k]
        scores.append([r['batch'],r['case'],r['offset'],k,y,r[k],'pass' if y==r[k] else 'miss'])
save('scores','batch case offset metric predicted actual status'.split(),scores)
assert len(scores)==612
print('Registered comparisons',Counter(r[-1] for r in scores))
print('Distinct cases, offset zero',Counter(r[3] for r in results if r[2]=='0'))
for bad in [r for r in scores if r[-1]!='pass'][:12]:print('Preserved mismatch',*bad)
