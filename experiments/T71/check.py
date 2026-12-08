"""Score exactly the registered cases and render their comparison."""
import csv,html,json,math,sys
from pathlib import Path
from common import ROOT,write_rows
out=Path(sys.argv[1])
cfg=json.loads((ROOT/'inputs.json').read_text())
def read(name):
    with (out/name).open() as f:return list(csv.DictReader(f))
forecast,measured=read('forecast.csv'),read('observations.csv')
assert len(forecast)==len(measured)==len(cfg['cases'])
checks=[]
for case,p,m in zip(cfg['cases'],forecast,measured):
    assert all(p[k]==m[k]==str(v) for k,v in case.items())
    y,f,r=map(float,(m['measured'],p['predicted'],p['rival']))
    assert all(map(math.isfinite,(y,f,r)))
    checks.append(dict(**case,forecast_error=abs(y-f),rival_error=abs(y-r),passed=int(abs(y-f)<=cfg['abs_tol'])))
write_rows(out/'checks.csv',checks)
vals=[(float(a['predicted']),float(b['measured']),float(a['rival'])) for a,b in zip(forecast,measured)]
lo=min(v for row in vals for v in row);hi=max(v for row in vals for v in row)
def y(v):return 205-158*(v-lo)/(hi-lo or 1)
def x(i):return 80+470*i/(len(vals)-1)
def label(v):return html.escape(str(v))
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="620" height="285" viewBox="0 0 620 285"><rect width="620" height="285" fill="white"/><g font-family="sans-serif" fill="#142c3b">',
f'<text x="22" y="23" font-size="16">{cfg["id"]} · Held-out readings and controls</text>']
unit=(ROOT/'observable.txt').read_text().strip()
svg.append(f'<text x="80" y="40" font-size="11">{label(unit)}</text>')
for f in [0,.5,1]:
    v=lo+f*(hi-lo)
    svg.append(f'<path d="M75 {y(v):.2f} H560" stroke="#dedede"/><text x="68" y="{y(v)+4:.2f}" text-anchor="end" font-size="11">{v:.4g}</text>')
for j,row in enumerate(vals):
    a,b,c=row;t=x(j)
    svg.append(f'<circle cx="{t:.2f}" cy="{y(a):.2f}" r="4" stroke="#215f98" fill="none"/><circle cx="{t:.2f}" cy="{y(b):.2f}" r="2" fill="#122531"/><path d="M{t-3:.2f} {y(c)-3:.2f} l6 6 m0 -6 l-6 6" stroke="#b1461e"/>')
for j in [0,len(vals)//2,len(vals)-1]:
    svg.append(f'<text x="{x(j):.2f}" y="225" font-size="11">{j+1}</text>')
svg.append('<text x="80" y="247" font-size="12">Case in frozen input order</text><text x="80" y="270" font-size="12">○ Forecast     • Instrument     × Competing rule</text></g></svg>')
(out/'figure.svg').write_text('\n'.join(svg)+'\n')
if not all(r['passed'] for r in checks) or max(r['rival_error'] for r in checks)<=cfg['min_rival_error']:
    raise SystemExit('Registered criterion failed; inspect checks.csv')
