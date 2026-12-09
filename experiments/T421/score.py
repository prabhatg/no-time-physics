import json,csv,math,html
from pathlib import Path
from apparatus import reading
def main():
 c=json.loads(Path('design.json').read_text()); forecasts={r['trial']:r for r in csv.DictReader(open('forecasts.csv'))};raw={};rows=[]
 for trial in c['cases']:
  name=trial['label'];fg=forecasts[name];z=dict(trial=name,role=trial['role'],status='',candidate=fg['candidate'],rival=fg['rival'],measured='',signed_error='',rival_error='')
  val,_,trace=reading(c['id'],trial,True);raw[name]=trace
  if trial['route']>trial['deadline']:status='missed relay'
  elif trial['capacity']<trial['slots']:status='exhausted register'
  elif trace.get('local_return',True)==False:status='missed physical rendezvous'
  elif trace.get('coherent',True)==False:status='unresolved phase'
  else:status='returned'
  z['status']=status
  if status=='returned': z.update(measured=format(val,'.12g'),signed_error=format(float(z['candidate'])-val,'.12g'),rival_error=format(float(z['rival'])-val,'.12g'))
  rows.append(z)
 with open('scores.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 ok=[z for z in rows if z['status']=='returned' and z['role']=='holdout']; tol=c['tolerance']
 n=lambda k:sum(abs(float(z[k]))<=tol for z in ok)
 peak=max(ok,key=lambda z:abs(float(z['rival_error'])))
 summary=dict(id=c['id'],title=c['title'],unit=c['units'],issued=len(rows),counts={s:sum(z['status']==s for z in rows) for s in sorted(set(z['status'] for z in rows))},heldout=len(ok),candidate_pass=n('signed_error'),rival_pass=n('rival_error'),candidate_max=max(abs(float(z['signed_error'])) for z in ok),rival_max=abs(float(peak['rival_error'])),witness=peak,tolerance=tol)
 out=lambda f,v:Path(f).write_text(json.dumps(v,indent=2,sort_keys=True,allow_nan=False)+'\n')
 out('summary.json',summary);out('raw.json',raw)
 Path('result.md').write_text(f"# {c['id']} · {c['title']}\n\n{c['query']}\n\nThe registered candidate passed {summary['candidate_pass']}/{len(ok)} returned holdouts; the rival passed {summary['rival_pass']}/{len(ok)}. Maximum candidate error was {summary['candidate_max']:.7g} {c['units']}. At {peak['trial']} the instrument read {peak['measured']} against candidate {peak['candidate']} and rival {peak['rival']}. The signed rival error was {peak['rival_error']}. The tolerance was {tol:g}.\n\nThe {len(rows)} issued cases comprise "+', '.join(f'{v} {k}' for k,v in summary['counts'].items())+". One returned row is the calibration control.\n\n"+c['assumptions']+"\n\n[All signed readings](scores.csv) · [Instrument records](raw.json) · [Frozen numerical forecasts](forecasts.csv) · [Protocol](protocol.md)\n\n![Quantitative held-out comparison](figure.svg)\n")
 data=[z for z in rows if z['status']=='returned']; vals=[float(r[k]) for r in data for k in ('measured','candidate','rival')];lo=min(vals);hi=max(vals);pad=max(.03*(hi-lo),1e-12); lo-=pad;hi+=pad
 yy=lambda z:145-105*(float(z)-lo)/(hi-lo)
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="207" viewBox="0 0 720 207">','<rect width="720" height="207" fill="white"/>',f'<title>{html.escape(c["title"])}</title><text x="12" y="18">{c["id"]} · {html.escape(c["units"])}</text>']
 for i in range(4):
  v=lo+(hi-lo)*i/3;y=yy(v);svg.append(f'<path d="M 74 {y:.2f} H 695" stroke="#ddd"/><text x="4" y="{y:.2f}" font-size="10">{v:.5g}</text>')
 for i,z in enumerate(data):
  x=85+i*600/max(1,len(data)-1)
  svg.append(f'<circle cx="{x:.2f}" cy="{yy(z["measured"]):.2f}" r="5" fill="none" stroke="#20648B"/><circle cx="{x:.2f}" cy="{yy(z["candidate"]):.2f}" r="2" fill="black"/><rect x="{x-2.5:.2f}" y="{yy(z["rival"])-2.5:.2f}" width="5" height="5" fill="#BB5512"/><text x="{x-7:.2f}" y="166" font-size="9">{z["trial"]}</text>')
 svg+=['<text x="74" y="188" font-size="12">Blue ring: reading · Black dot: candidate · Orange square: rival</text></svg>'];Path('figure.svg').write_text('\n'.join(svg)+'\n')
if __name__=='__main__':main()
