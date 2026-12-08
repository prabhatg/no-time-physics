from common import *
from xml.sax.saxutils import escape
def tolerance(typ,key):
 if key.endswith(('/spring','/doublet','/coherence')):return .01
 if typ=='T163':return .0015
 if typ=='T164':return .0004 if '/within_cell/' in key else .0015
 if typ=='G226':return .00025
 return .00006
def main():
 typ=Path('experiment.txt').read_text().strip();pred=read('predictions.csv')
 data={(x['layout'],x['world'],x['obs']):x for x in read('instrument.csv')}
 rows=[];summary={}
 for r in pred:
  for world in ('spread','alias'):
   x=data[r['layout'],world,r['obs']]
   p=complex(float(r['real']),float(r['imag']));z=complex(float(x['real']),float(x['imag']));err=abs(p-z);tol=tolerance(typ,r['obs'])
   rows.append(dict(layout=r['layout'],world=world,model=r['model'],obs=r['obs'],pred_re=p.real,pred_im=p.imag,obs_re=z.real,obs_im=z.imag,error=err,tolerance=tol,passed=int(err<tol)))
   summary.setdefault((world,r['model']),[]).append((err,tol))
 write('observations.csv',rows)
 stats=[dict(world=w,model=m,rows=len(v),passes=sum(e<t for e,t in v),max_error_units=max(e/t for e,t in v)) for (w,m),v in summary.items()]
 write('summary.csv',stats)
 h=62+22*len(stats)
 svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="660" height="{h}"><rect width="100%" height="100%" fill="#faf9f4"/><g font-family="sans-serif" fill="#1f3241"><text x="16" y="26" font-size="17">{typ} · Held readings within tolerance</text>']
 for j,v in enumerate(stats):
  y=43+22*j; frac=v['passes']/v['rows']
  svg.append(f'<text x="16" y="{y+10}" font-size="13">{escape(v["world"]+" / "+v["model"])}</text><rect x="195" y="{y}" width="330" height="11" fill="#dce1da"/><rect x="195" y="{y}" width="{330*frac:.3f}" height="11" fill="#3a7079"/><text x="540" y="{y+10}">{v["passes"]}/{v["rows"]}</text>')
 Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
if __name__=='__main__':main()
