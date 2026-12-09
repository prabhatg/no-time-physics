from pathlib import Path
import csv,json,sys,math
from xml.sax.saxutils import escape
from model import read
c=json.loads(Path('design.json').read_text())
def save(f,rows):
    with open(f,'w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
if sys.argv[1]=='freeze':
    out=[]
    for t in c['cases']:
        out.append(dict(case=t["label"],candidate=read(c['key'],t,'analytic',0)[0],rival=read(c['key'],t,'rival',0)[0]))
    save('forecasts.csv',out)
elif sys.argv[1]=='score':
    out=[]; key=c['key']
    for f,t in zip(csv.DictReader(open('forecasts.csv')),c['cases'],strict=True):
        assert f['case']==t['label']
        status='exhausted' if t.get('capacity',1)==0 else ('missed' if t.get('return_link',2)<2 else 'returned')
        obs=coarse=None;detail={}
        if status=='returned':
            obs,detail=read(key,t,'measured',c['panels'])
            if obs is None:status='missed'
            else:coarse=read(key,t,'measured',c['panels']//2)[0]
        out.append(dict(f,status=status,measured=obs,signed_candidate=float(f['candidate'])-obs if obs is not None else '',signed_rival=float(f['rival'])-obs if obs is not None else '',refinement=obs-coarse if obs is not None else '',evaluator_record=json.dumps(detail,sort_keys=True)))
    save('scores.csv',out)
    ok=[r for r in out if r['status']=='returned'];tol=c['tolerance'];peak=max(ok,key=lambda r:abs(r['signed_rival']))
    summary=dict(issued=len(out),returned=len(ok),missed=sum(r['status']=='missed' for r in out),exhausted=sum(r['status']=='exhausted' for r in out),candidate_pass=sum(abs(s['signed_candidate'])<=tol for s in ok),rival_pass=sum(abs(s['signed_rival'])<=tol for s in ok),witness=peak['case'],observed=peak['measured'],rival=float(peak['rival']),signed_rival=peak['signed_rival'],candidate_error=max(abs(r['signed_candidate']) for r in ok),refinement=max(abs(r['refinement']) for r in ok))
    Path('summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    maxe=max(tol,max(abs(r['signed_rival']) for r in ok),max(abs(r['signed_candidate']) for r in ok))
    txt=[f'<svg xmlns="http://www.w3.org/2000/svg" width="740" height="{90+len(ok)*25}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="12">',f'<text x="15" y="22">Prediction minus observation ({escape(c["units"])}). Blue candidate; red rival.</text><text x="190" y="45">−{maxe:.3g}</text><text x="433" y="45">0</text><text x="650" y="45">+{maxe:.3g}</text>']
    for i,r in enumerate(ok):
        y=74+25*i;txt.append(f'<text x="12" y="{y}">{escape(r["case"])}</text><line x1="198" y1="{y}" x2="678" y2="{y}" stroke="#ddd"/>')
        for k,col,plus in [('signed_candidate','#067eb1',-3),('signed_rival','#bc3928',3)]:
            txt.append(f'<circle cx="{438+235*r[k]/maxe:.5f}" cy="{y+plus}" r="3" fill="{col}"/>')
    Path('figure.svg').write_text("".join(txt)+'</g></svg>\n')
else:raise ValueError(sys.argv[1])
