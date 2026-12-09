"""Registered finite-record predictions and full-history numerical audit."""
import csv
import json
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape
from material import forecasts, benchmark
from sector import readings

STUDY=json.loads(Path('study.json').read_text())
# width, motion tokens, initial pattern, pulse angle, separate recorder tokens
CASES=[(3,10,1,.51,10),(3,14,1,.89,8),(4,14,0,.51,10),(4,14,1,.89,7),
       (5,14,2,.51,10),(5,16,0,.89,9),(5,16,1,.51,12),(5,16,2,.89,12)]
READERS=('base','count','order')
CAPACITY=10
@lru_cache(None)
def value(h,w,mode):
    return float(readings(h,w,mode)[STUDY['channel']])
def record(h,reader,budget,arrived):
    n=len(h); swaps=sum(e[5] for e in h); occ=sum(e[3] for e in h)
    base=f'{n}.{swaps}.{h[-1][4]}'
    if reader=='base': writes=0;key=base
    elif reader=='count': writes=occ;key=f'{base}.{occ}'
    else:
        writes=min(n,CAPACITY)
        key=base+'.'+''.join(str(2*e[3]+e[5]) for e in h[:CAPACITY])
    funded=int(arrived and writes+1<=budget)
    return key,funded,min(writes,budget)
def read(name):
    with open(name) as f:return list(csv.DictReader(f))
def write(name,cols,rows):
    with open(name,'w',newline='') as f:
        out=csv.writer(f,lineterminator='\n');out.writerow(cols)
        for row in rows:out.writerow([format(v,'.13g') if isinstance(v,float) else v for v in row])
def predict():
    intervals=[];pop=[]
    for idx,(w,m,pat,a,b) in enumerate(CASES):
        bins=defaultdict(list);fund=defaultdict(float);sig=defaultdict(float)
        for h,p,hit,_ in forecasts((w,m,pat,a)):
            for reader in READERS:
                k,ok,_=record(h,reader,b,hit)
                if ok:
                    v=value(h,w,0);bins[reader,k].append(v)
                    fund[reader]+=p;sig[reader]+=p*v
        for (reader,k),v in sorted(bins.items()):intervals.append((idx,reader,k,min(v),max(v)))
        for reader in READERS:pop.append((idx,reader,fund[reader],sig[reader]))
    write('intervals.csv',['case','reader','record','low','high'],intervals)
    write('forecast.csv',['case','reader','funded','issued_signal'],pop)
def score():
    bands={(int(x['case']),x['reader'],x['record']):(float(x['low']),float(x['high'])) for x in read('intervals.csv')}
    pred={(int(x['case']),x['reader']):x for x in read('forecast.csv')}
    paths=[];stat=[]
    for idx,(w,m,pat,a,b) in enumerate(CASES):
        sums={d:[0.]*6 for d in READERS};total=0.
        for h,p,hit,_ in benchmark((w,m,pat,a)):
            total+=p
            base=[idx,''.join(str(e[5]) for e in h),p,hit]
            answer=value(h,w,1) if hit else None
            # The adjudicator sees a latent return even if an instrument lacks readout fuel.
            base.append(answer if hit else '')
            for d in READERS:
                k,ok,writes=record(h,d,b,hit)
                base.extend((k if ok else '',ok,writes))
                if not ok:continue
                low,high=bands[idx,d,k];rad=(high-low)/2
                assert low-1e-8<=answer<=high+1e-8,(idx,k,answer,low,high)
                s=sums[d];s[0]+=p;s[1]+=p*answer;s[2]+=p*(rad<=.01+1e-12)
                s[3]=max(s[3],abs(answer-(low+high)/2));s[4]=max(s[4],abs(answer-value(h,w,0)))
                s[5]+=p*writes
            paths.append(base)
        assert abs(total-1)<1e-10
        for d,s in sums.items():
            old=pred[idx,d];err=abs(s[1]-float(old['issued_signal']))
            assert err<1e-8 and abs(s[0]-float(old['funded']))<1e-9 and s[4]<1e-8
            stat.append((idx,w,m,pat,a,b,d,*s,err))
    write('paths.csv',['case','swap_word','prob','home','latent_return']+[d+'_'+f for d in READERS for f in ('record','funded','writes')],paths)
    write('scores.csv',['case','width','motion','pattern','pulse','budget','reader','funded','issued_signal','guaranteed','worst_midpoint','solver_error','funded_writes_per_launch','forecast_error'],stat)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="680" height="320" viewBox="0 0 680 320"><rect width="680" height="320" fill="white"/>',
         '<g font-family="sans-serif" fill="#182830"><text x="20" y="25">'+escape(STUDY['id']+' · '+STUDY['title'])+'</text>',
         '<text x="20" y="53">Probability per launch of a funded reading guaranteed within 0.01</text>',
         '<path d="M40 80V250H610" fill="none" stroke="#303030"/><text x="6" y="84">1.0</text><text x="15" y="251">0</text>']
    for row in stat:
        case=row[0];j=READERS.index(row[6]);height=170*row[9];x=53+case*68+j*15
        svg.append(f'<rect x="{x}" y="{250-height:.3f}" width="14" height="{height:.3f}" fill="{("#a9b4b8","#107264","#99582a")[j]}"/>')
        if j==1:svg.append(f'<text x="{x}" y="269">{case}</text>')
    svg.append('<text x="30" y="300">Case 0–7 · grey baseline · green occupied count · copper ordered prefix</text></g></svg>')
    Path('figure.svg').write_text('\n'.join(svg)+'\n')
if __name__=='__main__':{'forecast':predict,'score':score}[sys.argv[1]]()
