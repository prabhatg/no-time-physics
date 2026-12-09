import csv,json,math,sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape
from material import benchmark,forecasts,settings
from witness import FNS

SPEC=json.loads(Path('study.json').read_text())
batch=SPEC['batch']-98;channel=SPEC['channel']
SC=['width','bank','pattern','theta'];KY=['steps','swaps','carrier_out']
@lru_cache(None)
def reading(h,w,mode):
    return float(FNS[batch](h,w,mode)[channel])
def key(h):return len(h),sum(e[5] for e in h),h[-1][4]
def dump(name,cols,rows):
    with open(name,'w',newline='') as f:
        z=csv.writer(f,lineterminator='\n');z.writerow(cols)
        for r in rows:z.writerow([format(v,'.13g') if isinstance(v,float) else v for v in r])
def forecast():
    rows=[];intervals=[]
    for cfg in settings():
        for reset in (False,True):
            vals=defaultdict(list);expected=funded=mass=0.
            for h,p,_,read in forecasts(cfg,reset):
                mass+=p
                if not read:continue
                v=reading(h,cfg[0],False);expected+=p*v;funded+=p
                if not reset:vals[key(h)].append(v)
            assert abs(mass-1)<1e-10
            rows.append((*cfg,int(reset),funded,expected))
            for k,v in sorted(vals.items()):intervals.append((*cfg,*k,min(v),max(v)))
    dump('forecast.csv',SC+['renew','funded','signal_per_launch'],rows)
    dump('intervals.csv',SC+KY+['low','high'],intervals)
def key_from(r):
    return int(r['width']),int(r['bank']),int(r['pattern']),float(r['theta'])
def readcsv(name):
    with open(name) as f:return list(csv.DictReader(f))
def score():
    pred={(key_from(r),int(r['renew'])):float(r['signal_per_launch']) for r in readcsv('forecast.csv')}
    bands={(key_from(r),*(int(r[k]) for k in KY)):(float(r['low']),float(r['high'])) for r in readcsv('intervals.csv')}
    raw=[];scores=[]
    for cfg in settings():
        total=funded=signal=covered=largest=home=worstsolver=0.;span=[]
        for h,p,hit,read in benchmark(cfg):
            total+=p;home+=p*hit;funded+=p*read
            k=key(h);rod=max(max(e[:2]) for e in h);vals=['']*5
            if read:
                observed=reading(h,cfg[0],True);low,high=bands[(cfg,*k)]
                direct=reading(h,cfg[0],False);worstsolver=max(worstsolver,abs(direct-observed))
                assert low-1e-9<=observed<=high+1e-9
                radius=(high-low)/2;error=abs((high+low)/2-observed)
                covered+=p*(radius<=.01);largest=max(largest,error)
                signal+=p*observed;span.append(observed)
                vals=[observed,low,high,radius,error]
            raw.append((*cfg,''.join(str(e[5]) for e in h),p,hit,read,*k,rod,h[-1][7],cfg[1]-len(h)-read,*vals))
        a,b=pred[cfg,0],pred[cfg,1]
        assert abs(total-1)<1e-10 and abs(a-signal)<1e-8 and worstsolver<1e-8
        scores.append((*cfg,home,funded,signal,a,b,abs(a-signal),abs(b-signal),int(abs(b-signal)<=.01),covered,largest,worstsolver,min(span),max(span)))
    dump('paths.csv',SC+['exchange_word','mass','home','funded']+KY+['rod','final_material_mask','fuel_after_read','truth','low','high','radius','midpoint_error'],raw)
    dump('scores.csv',SC+['home','funded','observed_per_launch','finite_prediction','renewed_prediction','finite_error','renewed_error','renewed_pass','guaranteed_per_launch','worst_funded_count_error','full_word_error','min_funded_truth','max_funded_truth'],scores)
    highest=max(max(row[9],row[10]) for row in scores)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="670" height="355" viewBox="0 0 670 355"><rect width="670" height="355" fill="white"/><g font-family="sans-serif" fill="#17343a">',f'<text x="20" y="26" font-size="16">{escape(SPEC["id"]+" · "+SPEC["title"])}</text>',
         '<text x="20" y="54" font-size="13">Absolute error of the renewed-material prediction, per issued launch</text>']
    extent=max(highest,.01)*1.08
    for i,row in enumerate(scores):
        v=row[10];height=180*v/extent
        svg.append(f'<rect x="{38+i*38}" y="{266-height:.3f}" width="23" height="{height:.3f}" fill="#086955"/><text x="{40+i*38}" y="287" font-size="11">{i+1}</text>')
    yl=266-180*.01/extent
    svg.extend([f'<path d="M30 {yl} H645" stroke="#943d30" stroke-dasharray="5 3"/>','<text x="20" y="320" font-size="13">Cases 1–16 in scores.csv. Dashed line: registered 0.01 threshold.</text></g></svg>'])
    Path('figure.svg').write_text('\n'.join(svg)+'\n')
if __name__=='__main__':{'forecast':forecast,'score':score}[sys.argv[1]]()
