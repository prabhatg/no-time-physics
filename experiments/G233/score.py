from collections import defaultdict
from pathlib import Path
import math
import numpy as np
from common import load,read,write,expid,length
def main():
 exp=expid();o=read('observations.csv');p=read('predictions.csv');d=load('design.json');cal=load('calibration.json');rows=[];intervals=[];grp=defaultdict(set)
 for r in p:grp[r['case']].add(r['model'])
 def append(c,w,res,model,tag,fr,ob,error,lim,unit):
  rows.append(dict(case=c,world=w,resolution=res,model=model,observable=tag,forecast=fr,observed=ob,error=error,threshold=lim,unit=unit,passed=int(error<lim)))
 if exp=='T171':
  for c in d['cases']:
   name=c['name'];rest=np.array(d['rest_rates'])*length(c);pred={}
   for m in sorted(grp[name]):
    pred[m]=np.array([float(next(r['forecast'] for r in p if (r['case'],r['model'],r['observable'])==(name,m,'angle'+str(j)))) for j in range(2)])
   v=(pred['shared']-rest)/cal['chi']
   for world in ('shared','material_shift'):
    for sig,res in zip(d['joint_sigma'],('fine','coarse')):
     obs=np.array([float(next(r['value'] for r in o if (r['case'],r['world'],r['resolution'],r['observable'])==(name,world,res,'angle'+str(j)))) for j in range(2)])
     S=sig**2*np.array([[1.,d['joint_corr']],[d['joint_corr'],1.]])
     h=np.linalg.solve(S,v);var=1/(v@h);n=(obs-rest)@h*var
     # Fieller inversion for independent normal numerator and calibration denominator.
     z=1.95996398454;C=cal['chi'];s=cal['sigma']
     a=C*C-z*z*s*s;b=-2*n*C;cc=n*n-z*z*var
     assert a>0 and b*b-4*a*cc>=0
     lo=(-b-np.sqrt(b*b-4*a*cc))/(2*a);hi=(-b+np.sqrt(b*b-4*a*cc))/(2*a)
     intervals.append(dict(case=name,world=world,resolution=res,scale_hat=n/C,calibrated_strength_hat=n,strength_variance=var,low95=lo,high95=hi,width=hi-lo,
                           contains_shared=int(lo<=1<=hi),contains_shifted=int(lo<=1.12<=hi)))
     for m,mu in pred.items():
      r=1.12 if m=='material_shift' else 1.;D=S+(r*s)**2*np.outer(v,v);diff=obs-mu;x=diff@np.linalg.solve(D,diff)
      append(name,world,res,m,'joint_phase_pair',0.,x,x,5.99146455,'chi-square 2 df')
  write('intervals.csv',intervals)
 else:
  for rr in o:
   name=rr['case'];world=rr['world'];k=rr['observable'];y=float(rr['value'])
   for m in sorted(grp[name]):
    b=next(r for r in p if (r['case'],r['model'],r['observable'])==(name,m,k))
    f=float(b['forecast']);lim=.01;unit='registered units'
    if exp=='G235':lim=2*np.hypot(float(rr['sigma_device']),float(b['sigma_cal']));unit='m/s²'
    append(name,world,'exact',m,k,f,y,abs(y-f),lim,unit)
  if exp=='T170':
   for c in d['cases']:
    for w in ('shared','material_shift'):
     for m in sorted(grp[c['name']]):
      rr=[r for r in rows if (r['case'],r['world'],r['model'])==(c['name'],w,m) and r['observable'] in ('fringe_x','fringe_y')]
      err=np.hypot(*[r['error'] for r in rr]);append(c['name'],w,'exact',m,'complex_reunion_modulus',0.,err,err,.01,'complex modulus')
 write('scores.csv',rows);sums=[]
 for w,m in sorted({(r['world'],r['model']) for r in rows}):
  ss=[r for r in rows if r['world']==w and r['model']==m];peak=max(ss,key=lambda r:r['error']/r['threshold'])
  sums.append(dict(world=w,model=m,passed=sum(r['passed'] for r in ss),total=len(ss),largest_ratio=peak['error']/peak['threshold'],peak_case=peak['case'],peak_observable=peak['observable']))
 write('summary.csv',sums);h=100+len(sums)*36
 svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="642" height="{h}"><title>{exp} comparison outcomes</title><rect width="100%" height="100%" fill="#f7f7f0"/><g font-family="sans-serif" fill="#163943"><text x="20" y="34" font-size="20">{exp} · Held comparisons</text><text x="20" y="58" font-size="12">Device / forecast</text>']
 for j,r in enumerate(sums):
  y=72+j*36;svg.append(f'<text x="20" y="{y+14}" font-size="13">{r["world"]} / {r["model"]}</text><rect x="232" y="{y}" width="278" height="18" fill="#e0e3d9"/><rect x="232" y="{y}" width="{278*r["passed"]/r["total"]:.2f}" height="18" fill="#247e73"/><text x="537" y="{y+14}" font-size="13">{r["passed"]} / {r["total"]}</text>')
 Path('figure.svg').write_text(''.join(svg)+'</g></svg>\n')
if __name__=='__main__':main()
