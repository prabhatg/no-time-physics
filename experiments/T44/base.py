"""CSV records and reproducible plot for each study. The instrument and predictor are separate."""
from pathlib import Path
import sys,csv,json,math
ROOT=Path(__file__).resolve().parent
def read(name):
    with (ROOT/name).open() as f: return list(csv.DictReader(f))
def write(out,name,rows):
    with (Path(out)/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n'); w.writeheader()
        for row in rows:w.writerow({k: format(float(v),'.13g') if isinstance(v,(float,)) else v for k,v in row.items()})
def config():return json.loads((ROOT/'inputs.json').read_text())
def check(out,obs,extra):
    forecast=read('forecast.csv'); obs=list(obs)
    if len(obs)!=len(forecast): raise ValueError('Different number of observations')
    scores=[]
    for x,y in zip(obs,forecast):
        assert x['case']==y['case'] and x['observable']==y['observable']
        e=abs(float(x['value'])-float(y['value'])); t=2e-10
        scores.append(dict(case=x['case'],check=x['observable'],measured=e,criterion='<=',bound=t,passed=int(e<=t)))
    for name,x,op,t in extra:scores.append(dict(case='controls',check=name,measured=x,criterion=op,bound=t,passed=int(x<=t if op=='<=' else x>=t)))
    write(out,'observations.csv',obs);write(out,'checks.csv',scores)
    if not all(r['passed'] for r in scores):raise ValueError([r for r in scores if not r['passed']][:4])
def record(case,**data):
    return [dict(case=case,observable=k,value=float(v)) for k,v in data.items()]
def figure(out,title,units,entries):
    from xml.sax.saxutils import escape
    scale=185/max([abs(x) for _,x in entries]+[1e-9]); h=95+32*len(entries)
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 {h}"><title>{escape(title)}</title><rect width="100%" height="100%" fill="#f8faf9"/><g font-family="sans-serif" fill="#18373b"><text x="14" y="25" font-size="20">{escape(title)}</text><text x="14" y="51">{escape(units)}</text><path d="M448 67V{h-12}" stroke="#708282"/>']
    for i,(k,v) in enumerate(entries):
        y=72+32*i;s.append(f'<text x="15" y="{y+14}">{escape(k)}</text><rect x="{min(448,448+scale*v):.3f}" y="{y}" width="{max(.6,abs(v)*scale):.3f}" height="17" fill="#297c86"/><text x="663" y="{y+14}">{v:.6f}</text>')
    (Path(out)/'figure.svg').write_text(''.join(s)+'</g></svg>\n')
