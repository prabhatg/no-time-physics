"""Apply frozen tolerances and preserve all results and divergences."""
import csv
from collections import defaultdict
from common import *
def rows(f):
    with open(f) as h:return list(csv.DictReader(h))
def value(row):
    return complex(float(row['real']),float(row['imag']))
def render(summary):
    from xml.sax.saxutils import escape
    bars=list(summary)[:32];h=74+19*len(bars)
    lines=[f'<svg xmlns="http://www.w3.org/2000/svg" width="750" height="{h}" viewBox="0 0 750 {h}">',
           '<rect width="100%" height="100%" fill="#fbfaf6"/>',
           '<g font-family="sans-serif" fill="#152c3f"><text x="15" y="23" font-size="17">Fraction of registered synthetic readings within tolerance</text>',
           '<text x="15" y="44" font-size="11">Source / measuring rule compared with frozen model</text>']
    for j,r in enumerate(bars):
        y=56+19*j; frac=r['passes']/r['rows']
        lines.append(f'<text x="15" y="{y+11}" font-size="11">{escape(r["world"]+" / "+r["model"])}</text>')
        lines.append(f'<rect x="264" y="{y}" width="360" height="12" fill="#e1e3df"/><rect x="264" y="{y}" width="{360*frac:.4f}" height="12" fill="#28647b"/>')
        lines.append(f'<text x="635" y="{y+11}" font-size="11">{r["passes"]}/{r["rows"]}</text>')
    Path('figure.svg').write_text('\n'.join(lines+['</g></svg>'])+'\n')

def main():
    kind=Path('experiment.txt').read_text().strip()
    pred=defaultdict(list)
    for r in rows('predictions.csv'):pred[r['key']].append(r)
    scored=[];group=defaultdict(list)
    for a in rows('instrument.csv'):
        for f in pred[a['key']]:
            e=abs(value(a)-value(f))
            tol=.01 if kind in ('T140','T141') and 'interval' not in a['obs'] else (.002 if kind=='T141' else .001)
            rec=dict(key=a['key'],world=a['world'],model=f['model'],obs=a['obs'],prediction_real=f['real'],prediction_imag=f['imag'],observed_real=a['real'],observed_imag=a['imag'],error=e,tolerance=tol,passed=int(e<tol))
            scored.append(rec);group[(a['world'],f['model'])].append(rec)
    write('observations.csv',scored)
    summary=[dict(world=w,model=m,rows=len(rec),passes=sum(r['passed'] for r in rec),max_error=max(r['error'] for r in rec)) for (w,m),rec in group.items()]
    write('summary.csv',summary);render(summary)
    if kind=='G205':
        target=json.loads(Path('star-observation.json').read_text())
        obs=target['gravitational_cz_km_s'];sd=target['reported_error_km_s']
        out=[]
        for m in rows('star-forecast.csv'):
            v=float(m['cz_km_s']);s=math.hypot(float(m['mr_sigma']),sd)
            out.append(dict(model=m['model'],predicted=v,observed=obs,prediction_minus_observation=v-obs,conditional_combined_sigma=s,sigma_residual=(v-obs)/s,passed=int(abs(v-obs)<2*s)))
        write('star-scores.csv',out)
if __name__=='__main__':main()
