import csv
import html
import json
import math
from pathlib import Path
p=json.loads(Path('protocol.json').read_text())
a=json.loads(Path('forecasts.json').read_text())
b=json.loads(Path('measurements.json').read_text())
rows=[]
for x,y in zip(a,b,strict=True):
    assert x['case']==y['case']
    assert abs(y['returned_mass']+y['exhausted_mass']+y['missed_mass']-y['issued_mass'])<1e-9
    rows.append({**x,**y,'signed_candidate_error':x['candidate']-y['measured'],'signed_rival_error':x['rival']-y['measured']})
with open('scores.csv','w') as f:
    writer=csv.DictWriter(f,list(rows[0]))
    writer.writeheader();writer.writerows(rows)
cs=max(abs(r['signed_candidate_error']) for r in rows)
rs=max(abs(r['signed_rival_error']) for r in rows)
best=max(rows,key=lambda r:abs(r['signed_rival_error']))
def n(v): return f'{v:.9g}'
controls=[c['name'] for c in p['cases'] if c.get('control')]
testrows=[r for r in rows if r['case'] not in controls]
summ={'max_candidate_error':cs,'max_rival_error':rs,'issued_cases':len(rows),'heldout_cases':len(testrows),
      'eligible_rival_misses':sum(abs(r['signed_rival_error'])>p['separation'] for r in testrows),
      'candidate_misses':sum(abs(r['signed_candidate_error'])>p['tolerance'] for r in rows),'most_separated':best,
      'largest_logger_exhaustion':max(r['exhausted_mass'] for r in rows)}
Path('summary.json').write_text(json.dumps(summ,indent=2)+'\n')
lines=['# '+p['id']+' · '+p['title'],'',p['question'],'',
       f"The largest signed separation occurred for **{best['case']}**. The instrument gave **{n(best['measured'])} {p['units']}**. The frozen candidate gave {n(best['candidate'])} and the rival gave {n(best['rival'])}. The rival signed residual was {n(best['signed_rival_error'])} {p['units']}.",
       '',f"The candidate missed its {p['tolerance']:g} numerical tolerance in {summ['candidate_misses']} of {len(rows)} issued preparations. The rival exceeded the separate {p['separation']:g} {p['units']} discrimination threshold in {summ['eligible_rival_misses']} of {len(testrows)} held-out preparations.",
       '', '| Preparation | Candidate | Measurement | Signed error | Rival error | Logger exhausted |','|---|---:|---:|---:|---:|---:|']
for r in rows:lines.append('| '+' | '.join([r['case']]+[n(r[k]) for k in ['candidate','measured','signed_candidate_error','signed_rival_error','exhausted_mass']])+' |')
lines+=['','All sums use issued probability mass one for each preparation. Terminal physical readings are accessible through a dedicated channel. The finite contact ledger reports its own exhaustion probability, including all exhausted histories. The table contains exact synthetic ensemble means and numerical roundoff. There is no sampling error estimate or comparison with measured matter.',
        '',p['limit'],'','[Frozen protocol](protocol.md) · [Numeric forecasts](forecasts.json) · [Measured path totals](measurements.json) · [Signed errors](scores.csv) · [Figure](figure.svg)']
Path('result.md').write_text('\n'.join(lines)+'\n')
h=85+34*len(rows)+65
left,right=170,600
m=max(rs,cs,1e-12)*1.05
def position(z):return (left+right)/2+z*((right-left)/2)/m
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{h}" viewBox="0 0 640 {h}" role="img"><title>{p["id"]} signed residuals in {html.escape(p["units"])}</title><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="13" fill="#15263b">',
       f'<text x="16" y="26">{p["id"]}   Forecast minus measurement ({html.escape(p["units"])})</text>',
       '<text x="16" y="48">Blue circles: candidate. Orange squares: rival.</text>',
       f'<line x1="{position(0)}" x2="{position(0)}" y1="65" y2="{h-47}" stroke="#888"/>']
for j,r in enumerate(rows):
    y=80+j*34
    parts +=[f'<text x="16" y="{y+4}">{html.escape(r["case"])}</text>',f'<rect x="{position(r["signed_rival_error"])-3}" y="{y-3}" width="6" height="6" fill="#c86b21"/>',f'<circle cx="{position(r["signed_candidate_error"])}" cy="{y}" r="3.4" fill="#2563ac"/>']
for val in (-m,0,m):parts.append(f'<text x="{position(val)}" y="{h-24}" text-anchor="middle">{val:.3g}</text>')
parts.append('</g></svg>')
Path('figure.svg').write_text('\n'.join(parts)+'\n')
