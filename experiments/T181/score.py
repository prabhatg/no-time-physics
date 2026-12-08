import numpy as np
from base import expid,load,read,write
from pathlib import Path
def run():
 o=read('observations.csv');p=read('predictions.csv');e=expid();rows=[]
 for v in p:
  r=next(x for x in o if all(x[k]==v[k] for k in ('case','boundary','observable')));a=float(r['value']);f=float(v['prediction']);sig=float(r['sigma']);s=float(v['sigma_cal'])
  # Also allow full adverse correlation between calibration and held value.
  tol=2*(sig+s) if e=='G245' else .01
  rows.append(dict(case=r['case'],boundary=r['boundary'],model=v['model'],observable=r['observable'],forecast=f,observed=a,error=abs(f-a),tolerance=tol,passed=int(abs(f-a)<tol)))
 if e in ('T180','T181'):
  for keys in sorted({(r['case'],r['boundary'],r['model']) for r in rows}):
   for tag,k,l in ([('mechanical','mechanical_x','mechanical_y'),('spin','spin_x','spin_y')] if e=='T180' else [(str(j),'real'+str(j),'imag'+str(j)) for j in (-1,0,1)]):
    v=[r['error'] for r in rows if (r['case'],r['boundary'],r['model'])==keys and r['observable'] in (k,l)];err=np.hypot(*v)
    rows.append(dict(case=keys[0],boundary=keys[1],model=keys[2],observable='complex_'+tag,forecast=0.,observed=err,error=err,tolerance=.01,passed=int(err<.01)))
 write('scores.csv',rows);summary=[]
 for m in sorted({r['model'] for r in rows}):
  s=[r for r in rows if r['model']==m];w=max(s,key=lambda x:x['error']/x['tolerance'])
  summary.append(dict(model=m,passed=sum(r['passed'] for r in s),total=len(s),largest_ratio=w['error']/w['tolerance'],peak_case=w['case'],peak_boundary=w['boundary'],peak_observable=w['observable']))
 write('summary.csv',summary)
 if e=='G245':
  a=load('cal-input.json');n=load('published.json');reference=a['cs_recoil']*a['ArCs']/a['Arn'];h=n['neutron_h_over_m']/reference
  hrel=sum([a['cs_recoil_sd']/a['cs_recoil'],a['s_ArCs']/a['ArCs'],a['s_Arn']/a['Arn'],n['sigma_neutron_h_over_m']/n['neutron_h_over_m']])
  mg=n['neutron_effective_g']/a['local_g']*np.sqrt(h);mgrel=n['sigma_neutron_effective_g']/n['neutron_effective_g']+a['local_g_sd']/a['local_g']+.5*hrel
  write('ratio-bounds.csv',[dict(quantity=k,estimate=x,adverse_sigma=sd,low_95=x-1.96*sd,high_95=x+1.96*sd) for k,x,sd in [('h_neutron_over_h_Cs',h,h*hrel),('passive_over_inertial',mg,mg*mgrel)]])
 h=98+36*len(summary)
 svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="590" height="{h}"><title>{e} held comparisons</title><rect width="100%" height="100%" fill="#faf8ef"/><g font-family="sans-serif" fill="#183c43"><text x="20" y="32" font-size="20">{e} · Held comparisons within tolerance</text><text x="20" y="55" font-size="12">Fraction of registered readings</text>']
 for j,r in enumerate(summary):
  y=72+j*36;svg.append(f'<text x="20" y="{y+15}" font-size="14">{r["model"].replace("_"," ")}</text><rect x="162" y="{y}" width="290" height="19" fill="#dce4dd"/><rect x="162" y="{y}" width="{290*r["passed"]/r["total"]:.2f}" height="19" fill="#257669"/><text x="482" y="{y+15}">{r["passed"]} / {r["total"]}</text>')
 Path('figure.svg').write_text(''.join(svg)+'</g></svg>\n')
if __name__=='__main__':run()
