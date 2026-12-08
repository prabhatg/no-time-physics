"""Tabular I/O, numerical assertions and the report plot."""
import csv,sys,os,json,math
from html import escape
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def rows(path):
    with Path(path).open() as f: return list(csv.DictReader(f))
def save(dst,name,records):
    records=list(records)
    with (Path(dst)/name).open('w',newline='') as f:
        w=csv.DictWriter(f,list(records[0]),lineterminator='\n');w.writeheader()
        for row in records:w.writerow({k:(format(v,'.14g') if isinstance(v,float) else v) for k,v in row.items()})
def casefile():return json.loads((ROOT/'inputs.json').read_text())
def check(dst,tests):
    rs=[dict(test=s,observed=float(v),relation=op,threshold=float(th),passed=int(v<=th if op=='<=' else v>=th)) for s,v,op,th in tests]
    save(dst,'checks.csv',rs)
    if not all(q['passed'] for q in rs):raise ValueError([q for q in rs if not q['passed']][:8])
def plot(dst,title,units,items):
    items=list(items); h=93+31*len(items); scale=160/max(max(abs(v) for k,v in items),1e-8)
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 810 {h}"><title>{escape(title)}</title><rect width="100%" height="100%" fill="#fafafa"/><g font-family="sans-serif" fill="#182c3d"><text x="20" y="29" font-size="19">{escape(title)}</text><text x="20" y="56">{escape(units)}</text><line x1="490" y1="68" x2="490" y2="{h-8}" stroke="#88979d"/>']
    for i,(key,v) in enumerate(items):
        y=73+i*31;s.append(f'<text x="20" y="{y+13}">{escape(key)}</text><rect x="{min(490,490+scale*v):.3f}" y="{y}" width="{max(0.7,abs(v)*scale):.3f}" height="16" fill="#127c83"/><text x="680" y="{y+13}">{v:+.6f}</text>')
    (Path(dst)/'figure.svg').write_text(''.join(s)+'</g></svg>\n')
def comparisons(forecast,observed,keys,metrics,tol=1e-9):
    index={tuple(str(r[k]) for k in keys):r for r in forecast}; tests=[]
    for r in observed:
        k=tuple(str(r[t]) for t in keys); p=index.pop(k)
        for m in metrics:
            tests.append(('/'.join(k)+' '+m,abs(float(p[m])-float(r[m])),'<=',tol))
    assert not index
    return tests
