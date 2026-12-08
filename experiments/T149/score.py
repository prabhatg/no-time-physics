from collections import defaultdict
from pathlib import Path
from tables import read,table
def z(r):return complex(float(r['real']),float(r['imag']))
def go():
    obs={(r['case'],r['world'],r['observable']):z(r) for r in read('observations.csv')}
    pred=defaultdict(dict)
    for r in read('predictions.csv'):pred[r['model']][r['case'],r['world'],r['observable']]=z(r)
    rows=[];summary=[]
    for model,pp in pred.items():
        rr=[]
        for (c,w,k),v in obs.items():
            if '@' in k and not k.startswith('capture@') and obs[c,w,'capture@'+k.split('@')[1]].real<1e-6:continue
            t=pp.get((c,w,k));e=abs(t-v) if t is not None else 2.
            rr.append(dict(case=c,world=w,model=model,observable=k,predicted_re=t.real if t is not None else '',predicted_im=t.imag if t is not None else '',
                           observed_re=v.real,observed_im=v.imag,error=e,passed=int(e<.01)))
        rows+=rr;peak=max(rr,key=lambda a:a['error'])
        summary.append(dict(model=model,passed=sum(x['passed'] for x in rr),total=len(rr),maximum_error=peak['error'],peak_case=peak['case'],peak_world=peak['world'],peak_observable=peak['observable']))
    table('scores.csv',rows);table('summary.csv',summary)
    idn=Path('id.txt').read_text().strip();h=105+len(summary)*45
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="610" height="{h}"><title>{idn} held forecasts</title><rect width="100%" height="100%" fill="#f7f5ed"/><g font-family="sans-serif" fill="#15333d"><text x="20" y="32" font-size="21">{idn} · Held instrument comparisons</text><text x="20" y="56" font-size="13">Absolute threshold 0.01 · fraction of registered scores passing</text>']
    for j,r in enumerate(summary):
        y=73+45*j;svg+=[f'<text x="20" y="{y+16}">{r["model"]}</text><rect x="135" y="{y}" width="330" height="21" fill="#dee3da"/><rect x="135" y="{y}" width="{330*r["passed"]/r["total"]:.3f}" height="21" fill="#15736a"/><text x="485" y="{y+16}">{r["passed"]} / {r["total"]}</text>']
    Path('figure.svg').write_text(''.join(svg)+'</g></svg>\n')
if __name__=='__main__':go()
