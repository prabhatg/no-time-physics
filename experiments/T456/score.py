import csv,json,html,math
from pathlib import Path
def read(p):
    with open(p,newline='') as f:return list(csv.DictReader(f))
P=json.loads(Path('protocol.json').read_text())
rows=[]
for a,b in zip(read('forecast.csv'),read('readings.csv'),strict=True):
    assert a['case']==b['case']
    u={k:float(v) for k,v in {**a,**b}.items() if k!='case'}
    assert abs(sum(u[k] for k in ('returned','missed','exhausted'))-1.)<1e-10
    rows.append({'case':a['case'],**u,'candidate_error':u['candidate']-u['observed'],'rival_error':u['rival']-u['observed']})
with open('scores.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
held=[r for r,c in zip(rows,P['cases']) if not c['control']]
worst=max(held,key=lambda r:abs(r['rival_error']))
m=sum(abs(r['rival_error'])>P['sep'] for r in held)
passcnt=sum(abs(r['candidate_error'])<=P['tol'] for r in rows)
summary={'worst_held':worst,'candidate_max_error':max(abs(r['candidate_error']) for r in rows),'rival_held_separations':m,'held':len(held),'candidate_passes':passcnt,'issued':len(rows)}
Path('summary.json').write_text(json.dumps(summary,indent=2)+'\n')
parts=['# '+P['id']+' · '+P['title'],'',P['question'],'',
       f"On **{worst['case']}** the independent reading was **{worst['observed']:.9g} {P['unit']}** and the rival predicted {worst['rival']:.9g}. The signed rival error was {worst['rival_error']:+.9g}. The candidate passed {passcnt}/{len(rows)} issued configurations within {P['tol']:g}. The rival exceeded the discrimination threshold in {m}/{len(held)} held-out configurations.",'',
       '| Issued preparation | Observed | Candidate − observed | Rival − observed | Returned mass | Missed mass | Exhausted mass |','|---|---:|---:|---:|---:|---:|---:|']
for r in rows:parts.append('| '+' | '.join([r['case']]+[f'{r[k]:.8g}' for k in ('observed','candidate_error','rival_error','returned','missed','exhausted')])+' |')
parts+=['',P['meaning'],'','All entries are model expectations per issued preparation. Each case contributes probability mass one. The absorbing probabilities describe all trajectories in that issue. The simulated counts are reproducible finite-population calculations; there are no laboratory events.','','[Protocol](protocol.md) · [Signed scores](scores.csv) · [Figure](figure.svg)']
Path('result.md').write_text('\n'.join(parts)+'\n')
scale=1.1*max(1e-14,max(max(abs(r['candidate_error']),abs(r['rival_error'])) for r in rows))
height=110+len(rows)*28
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="670" height="{height}" viewBox="0 0 670 {height}"><title>{P["id"]} signed residuals</title><rect width="100%" height="100%" fill="white"/><g fill="#152937" font-family="sans-serif" font-size="13">',
       f'<text x="18" y="22">{P["id"]} forecast minus measurement ({html.escape(P["unit"])})</text><text x="18" y="46">Blue dot: candidate. Orange square: rival.</text>',
       f'<path d="M402 55V{height-33}" stroke="#82909a"/>']
for i,r in enumerate(rows):
    y=70+28*i
    parts.append(f'<text x="18" y="{y+4}">{r["case"]}</text><rect x="{399+210*r["rival_error"]/scale}" y="{y-3}" width="6" height="6" fill="#c56814"/><circle cx="{402+210*r["candidate_error"]/scale}" cy="{y}" r="3.4" fill="#146d9a"/>')
for v in (-1,0,1):parts.append(f'<text x="{402+210*v}" y="{height-12}" text-anchor="middle">{v*scale:.4g}</text>')
Path('figure.svg').write_text('\n'.join(parts)+'</g></svg>\n')
