from common import *
from xml.sax.saxutils import escape
def tolerance(kind,name):
 if 'spring' in name or 'doublet' in name:return .01
 if kind=='G217':return 3e-4 if name in ('emitter_release','field_flux','receiver_heat','receiver_bond') else .0001
 if kind=='G216':return .00025
 if 'yield' in name or name in ('encounters','missed_visits','no_capture_launches','detector_store_spent','capture_kinetic_heat','work_closure'):return .002
 return .0005
def main():
 k=Path('experiment.txt').read_text().strip()
 obs={(x['layout'],x['obs']):x for x in read('instrument.csv') if x['fixture']=='on'}
 rows=[];summary={}
 for p in read('predictions.csv'):
  key=p['layout'],p['obs']
  if key not in obs:raise RuntimeError(f'no held measurement for forecast {key}')
  h=obs[key];actual=complex(float(h['real']),float(h['imag']));cal=complex(float(p['real']),float(p['imag']))
  e=abs(actual-cal);tol=tolerance(k,p['obs'])
  rows.append(dict(layout=key[0],obs=key[1],model=p['model'],forecast_re=cal.real,forecast_im=cal.imag,obs_re=actual.real,obs_im=actual.imag,error=e,tolerance=tol,passed=int(e<tol)))
  summary.setdefault(p['model'],[]).append((e,tol))
 write('observations.csv',rows)
 stats=[dict(model=m,rows=len(es),passes=sum(e<t for e,t in es),max_error_units=max(e/t for e,t in es)) for m,es in summary.items()]
 write('summary.csv',stats)
 w=590;h=62+30*len(stats)
 svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="100%" height="100%" fill="#fafaf3"/><g font-family="sans-serif" fill="#20382e"><text x="15" y="25" font-size="16">{k} · Held readings within the registered tolerance</text>']
 for i,s in enumerate(stats):
  y=45+i*30;k=s['passes']/s['rows']
  svg.append(f'<text x="15" y="{y+10}">{escape(s["model"])}</text><rect x="139" y="{y}" width="320" height="12" fill="#d9ded9"/><rect x="139" y="{y}" width="{320*k:.2f}" height="12" fill="#347963"/><text x="475" y="{y+11}">{s["passes"]}/{s["rows"]}</text>')
 Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
if __name__=='__main__':main()
