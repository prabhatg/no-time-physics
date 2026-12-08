from collections import defaultdict
from pathlib import Path
import math
from html import escape
from io45 import read,table,load,save

def val(r):return complex(float(r['real']),float(r['imag']))
def calc():
    actual={(x['case'],x['world'],x['observable']):val(x) for x in read('observations.csv')}
    by=defaultdict(dict)
    for r in read('predictions.csv'):
        by[r['case'],r['world'],r['model']][r['observable']]=val(r)
    scores=[]
    for (case,world,model),fore in by.items():
        obs={k:v for (a,b,k),v in actual.items() if a==case and b==world}
        def score(tag,p,o,unit='native'):
            e=abs(o-p) if p is not None else 2.
            scores.append(dict(case=case,world=world,model=model,observable=tag,unit=unit,observed_real=o.real,observed_imag=o.imag,
                               predicted_real=p.real if p is not None else '',predicted_imag=p.imag if p is not None else '',error=e,passed=int(e<.01)))
        if 'timeout' not in fore:
            for key in obs:score(key,fore[key],obs[key])
            continue
        n=sum(k.startswith('home@') for k in obs)
        score('timeout',fore['timeout'],obs['timeout'],'per launch')
        keys=['rotor_mass','spin_mass','exchange_mass']
        for i in range(1,n+1):
            key='@'+str(i);hp=fore['home'+key];ha=obs['home'+key]
            score('home'+key,hp,ha,'per launch')
            if ha.real<1e-6:continue
            for k in keys:score(k+key,fore[k+key]/hp if hp.real>0 else None,obs[k+key]/ha,'conditional quadrature')
        hp=sum(fore['home@'+str(i)] for i in range(1,n+1));ha=sum(obs['home@'+str(i)] for i in range(1,n+1))
        for k in keys:
            score(k+'_pooled',sum(fore[k+'@'+str(i)] for i in range(1,n+1))/hp if hp.real>0 else None,
                  sum(obs[k+'@'+str(i)] for i in range(1,n+1))/ha,'conditional quadrature')
    table('scores.csv',scores)
    summed=[]
    for model in sorted({r['model'] for r in scores}):
        chosen=[r for r in scores if r['model']==model]
        peak=max(chosen,key=lambda r:r['error'])
        summed.append(dict(model=model,passed=sum(r['passed'] for r in chosen),total=len(chosen),maximum_error=peak['error'],
                           peak_case=peak['case'],peak_world=peak['world'],peak_observable=peak['observable']))
    table('summary.csv',summed)
    return summed

def figure(rows):
    # A compact fixed-layout plot shows pass fraction. Numeric errors are in scores.csv.
    exp=Path('id.txt').read_text().strip()
    wid=650;h=130+len(rows)*47
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{wid}" height="{h}" viewBox="0 0 {wid} {h}" role="img"><title>{exp} held readings within 0.01</title>',
         '<rect width="100%" height="100%" fill="#f4f5f0"/>',
         f'<g font-family="sans-serif" fill="#18363d"><text x="24" y="34" font-size="20" font-weight="bold">{exp} · Held readings within tolerance</text>',
         '<text x="24" y="60" font-size="13">Fraction with absolute error below 0.01 in the registered units</text>']
    for j,r in enumerate(rows):
        y=85+j*47
        svg.append(f'<text x="24" y="{y+15}" font-size="14">{escape(r["model"].replace("_"," "))}</text><rect x="199" y="{y}" width="322" height="20" fill="#d6dfe0"/>')
        svg.append(f'<rect x="199" y="{y}" width="{322*r["passed"]/r["total"]:.2f}" height="20" fill="#2f837b"/><text x="535" y="{y+15}" font-size="14">{r["passed"]} / {r["total"]}</text>')
    Path('figure.svg').write_text(''.join(svg)+'</g></svg>\n')
if __name__=='__main__':figure(calc())
