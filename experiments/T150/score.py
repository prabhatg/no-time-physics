import math
from common import *
from xml.sax.saxutils import escape

def main():
    kind=Path('experiment.txt').read_text().strip()
    measured={(r['layout'],r['obs']):r for r in read('instrument.csv')}
    scored=[];groups={}
    for p in read('predictions.csv'):
        key=(p['layout'],p['obs'])
        if key not in measured:continue   # fitted masses are outputs of the calibration
        o=measured[key]
        dz=complex(float(p['real'])-float(o['real']),float(p['imag'])-float(o['imag']))
        if kind=='G215':
            intrinsic=(p['obs']=='pbdot_1e12')
            sigma=float(o['scale_hi'] if dz.real>0 else o['scale_lo'])
            if intrinsic:sigma=math.hypot(sigma,.00005)
            tolerance=2*sigma
        elif kind=='T150' and 'interval' not in p['obs']:tolerance=.01
        else:tolerance=1e-4
        row=dict(layout=p['layout'],model=p['model'],obs=p['obs'],forecast_real=p['real'],forecast_imag=p['imag'],observed_real=o['real'],observed_imag=o['imag'],error_real=dz.real,error_imag=dz.imag,error=abs(dz),tolerance=tolerance,passed=int(abs(dz)<tolerance))
        scored.append(row);groups.setdefault(p['model'],[]).append(row)
    write('observations.csv',scored)
    stats=[dict(model=k,rows=len(g),passed=sum(x['passed'] for x in g),max_error_units=max(x['error']/x['tolerance'] for x in g)) for k,g in groups.items()]
    write('summary.csv',stats)
    w=570;h=68+30*len(stats)
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="#fffcf7"/><g font-family="sans-serif" fill="#182f3a"><text x="12" y="24" font-size="16">{kind} · Readings within the registered tolerance</text>']
    for i,s in enumerate(stats):
        y=49+30*i; k=s['passed']/s['rows']
        svg.append(f'<text x="12" y="{y+9}">{escape(s["model"])}</text><rect x="135" y="{y}" width="315" height="12" fill="#d6d9d9"/><rect x="135" y="{y}" width="{315*k:.3f}" height="12" fill="#277781"/><text x="463" y="{y+11}">{s["passed"]}/{s["rows"]}</text>')
    Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
if __name__=='__main__':main()
