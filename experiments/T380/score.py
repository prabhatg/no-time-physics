"""Score the frozen trial design and reproduce its report and figure."""
import csv, json, html, math
from pathlib import Path
from apparatus import reading
def fmt(x):
    return format(float(x),'.12g')
def main():
    cfg=json.loads(Path('design.json').read_text())
    forecasts={r['trial']:r for r in csv.DictReader(open('forecasts.csv'))}
    rows=[]
    for c in cfg['cases']:
        trial=c['label']; f=forecasts[trial]
        status='read'
        if c['return_route']>c['deadline']: status='missed return'
        elif c['records']<c['required_records']: status='exhausted record'
        row=dict(trial=trial,role=c['role'],status=status,forecast=f['candidate'],rival=f['rival'],reading='',signed_error='',rival_signed_error='')
        if status=='read':
            val=float(reading(cfg['id'],c,True)[0])
            row.update(reading=fmt(val),signed_error=fmt(float(f['candidate'])-val),rival_signed_error=fmt(float(f['rival'])-val))
        rows.append(row)
    with open('measurements.csv','w',newline='') as out:
        w=csv.DictWriter(out,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
    ok=[r for r in rows if r['role']=='held out' and r['status']=='read']
    read=[r for r in rows if r['status']=='read']
    worst=lambda key:max(ok,key=lambda r:abs(float(r[key])))
    peak=worst('signed_error'); rival=worst('rival_signed_error'); threshold=cfg['tol']
    n_pass=lambda key:sum(abs(float(r[key]))<=threshold for r in ok)
    ca,rb=n_pass('signed_error'),n_pass('rival_signed_error')
    best=abs(float(peak['signed_error'])); gap=abs(float(rival['rival_signed_error']))
    cal=rows[0]
    sup=dict(id=cfg['id'],title=cfg['title'],unit=cfg['unit'],issued=len(rows),read=len(read),heldout=len(ok),candidate_pass=ca,rival_pass=rb,max_candidate_error=best,max_rival_error=gap,witness=rival['trial'],candidate=rival['forecast'],rival=rival['rival'],observed=rival['reading'],tolerance=threshold,missed=sum(r['status']=='missed return' for r in rows),exhausted=sum(r['status']=='exhausted record' for r in rows))
    Path('summary.json').write_text(json.dumps(sup,indent=2)+'\n')
    lines=[f"# {cfg['id']} · {cfg['title']}",'',cfg['question'],'',f"{ca}/{len(ok)} readable held-out predictions and {rb}/{len(ok)} rival predictions met the registered absolute tolerance {threshold:g} {cfg['unit']}. {len(rows)} preparations were issued, {len(read)} read, {sup['missed']} missed their return and {sup['exhausted']} exhausted their record. One of the readings was a calibration control. The unobserved trials have no imputed reading.",'',f"The greatest absolute candidate error was {best:.6g}. At {rival['trial']} the apparatus read {rival['reading']}, the candidate forecast {rival['forecast']} and the rival {rival['rival']}, in {cfg['unit']}. The signed rival residual there was {rival['rival_signed_error']} (forecast minus reading).",'',f"The calibration control read {cal['reading']} against predictions {cal['forecast']} and {cal['rival']}.", '',cfg['survives'] if ca==len(ok) else 'At least one held-out case falsified the registered transfer at its stated threshold.', '', 'The result concerns this constructed apparatus. '+cfg['assumptions'],'','![Observed and predicted values by issued readable trial](figure.svg)','','[All issued trials and signed residuals](measurements.csv) · [Frozen forecasts](forecasts.csv) · [Protocol and access rules](protocol.md)']
    Path('result.md').write_text('\n'.join(lines)+'\n')
    allv=[float(r[k]) for r in read for k in ('forecast','rival','reading')]
    lo=min(allv); hi=max(allv); pad=max((hi-lo)*.12,.01);lo-=pad;hi+=pad
    def y(v):return 150-110*(float(v)-lo)/(hi-lo)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="210" viewBox="0 0 720 210">','<rect width="720" height="210" fill="white"/>',f'<title>{html.escape(cfg["title"])}</title>',f'<text x="14" y="19" font-family="sans-serif" font-size="13">{cfg["id"]} · {html.escape(cfg["unit"])}</text>']
    for i in range(4):
        v=lo+(hi-lo)*i/3; yy=y(v)
        svg += [f'<line x1="77" y1="{yy:.2f}" x2="687" y2="{yy:.2f}" stroke="#ddd"/>',f'<text x="4" y="{yy:.2f}" font-size="11">{v:.4g}</text>']
    for i,r in enumerate(read):
        x=110+i*108
        svg += [f'<circle cx="{x}" cy="{y(r["reading"]):.2f}" r="6" fill="none" stroke="#24597d" stroke-width="2"/>',f'<circle cx="{x}" cy="{y(r["forecast"]):.2f}" r="2.5" fill="#131818"/>',f'<rect x="{x-3}" y="{y(r["rival"])-3:.2f}" width="6" height="6" fill="#cb5909"/>',f'<text x="{x-20}" y="171" font-size="11">{r["trial"]}</text>']
    svg+=['<text x="85" y="198" font-size="12">Blue ring: reading · Black dot: forecast · Orange square: rival · Two unread trials in measurements.csv</text>','</svg>']
    Path('figure.svg').write_text('\n'.join(svg)+'\n')
if __name__=='__main__': main()
