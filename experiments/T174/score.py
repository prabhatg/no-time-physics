from common import *
from xml.sax.saxutils import escape
def main():
 kind=Path('id.txt').read_text().strip();meas={(r['layout'],r['world'],r['obs']):r for r in read('instrument.csv')};rows=[];sums={}
 for f in read('predictions.csv'):
  for world in WORLDS:
   if world!=f['world'] and f['model']!='matched':continue
   o=meas[(f['layout'],world,f['obs'])];p=complex(float(f['real']),float(f['imag']));z=complex(float(o['real']),float(o['imag']))
   tol=.01 if kind.startswith('T') else (.00012 if kind=='G236' else 1e-8)
   error=abs(z-p);key=(world,('own' if world==f['world'] else 'other_transport') if f['model']=='matched' else f['model'])
   rows.append(dict(layout=f['layout'],observed_world=world,forecast_world=f['world'],model=f['model'],obs=f['obs'],forecast_real=p.real,forecast_imag=p.imag,observed_real=z.real,observed_imag=z.imag,error=error,tolerance=tol,passed=int(error<tol)))
   sums.setdefault(key,[]).append((error,tol))
 write('observations.csv',rows)
 summary=[dict(world=w,model=m,rows=len(z),passes=sum(e<t for e,t in z),max_error=max(e for e,t in z)) for (w,m),z in sums.items()]
 write('summary.csv',summary)
 h=60+22*len(summary);svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="625" height="{h}"><rect width="100%" height="100%" fill="#faf9f4"/><g font-family="sans-serif" fill="#22383e"><text x="14" y="25" font-size="16">{kind} · Pre-launch forecasts within tolerance</text>']
 for i,r in enumerate(summary):
  y=45+i*22;label=r['world']+' / '+r['model'];frac=r['passes']/r['rows']
  svg.append(f'<text x="14" y="{y+10}" font-size="12">{escape(label)}</text><rect x="209" y="{y}" width="285" height="12" fill="#dce0de"/><rect x="209" y="{y}" width="{285*frac:.3f}" height="12" fill="#316e81"/><text x="502" y="{y+10}">{r["passes"]}/{r["rows"]}</text>')
 Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
if __name__=='__main__':main()
