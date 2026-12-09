import json,csv,html
from pathlib import Path
import numpy as np
from scipy.stats import chi2
import apparatus as F
def write(name,obj):Path(name).write_text(json.dumps(obj,indent=2,sort_keys=True,allow_nan=False)+'\n')
def main():
 d=json.loads(Path('design.json').read_text());f=json.loads(Path('forecasts.json').read_text());cal=json.loads(Path('calibration.json').read_text());j=F.LABEL.index(d['primary']);rs=[];ledger={};joint=[];critical=chi2.ppf(.95,8);band=np.sqrt(critical)
 for c in d['cases']:
  case=c['label'];v,records=F.acquire(d['id'],c,cal);ledger[case]=records
  fc=f[case];can=np.array(fc['candidate']);riv=np.array(fc['rival']);obs=np.array(v);cov=np.array(fc['cov']);sigma=np.sqrt(np.diag(cov))
  D=lambda q:float((q-obs)@np.linalg.solve(cov,q-obs))
  joint.append(dict(case=case,candidate_chi2=D(can),rival_chi2=D(riv),df=8,cutoff=critical))
  for i,key in enumerate(F.LABEL):
   row=dict(case=case,channel=key,candidate=can[i],rival=riv[i],observed=obs[i],signed_candidate=can[i]-obs[i],signed_rival=riv[i]-obs[i],sigma=sigma[i],corrected95_low=obs[i]-band*sigma[i],corrected95_high=obs[i]+band*sigma[i],candidate_in=abs(can[i]-obs[i])<=band*sigma[i],rival_in=abs(riv[i]-obs[i])<=band*sigma[i]);rs.append(row)
 with open('scores.csv','w',newline='') as z:
  w=csv.DictWriter(z,fieldnames=rs[0]);w.writeheader();w.writerows(rs)
 write('records.json',ledger);write('joint.json',joint)
 p=next(r for r in rs if r['case']==d['witness'] and r['channel']==d['primary'])
 s=dict(id=d['id'],witness=d['witness'],primary=d['primary'],observed=float(p['observed']),candidate=float(p['candidate']),rival=float(p['rival']),sigma=float(p['sigma']),joint95width=float(p['corrected95_high']-p['corrected95_low']),candidate_in=bool(p['candidate_in']),rival_in=bool(p['rival_in']),candidate_joint_pass=int(sum(t['candidate_chi2']<=critical for t in joint)),rival_joint_pass=int(sum(t['rival_chi2']<=critical for t in joint)),preparations=len(joint),phase_issued=2*F.N*len(joint),pulse_opportunities=2*F.N*len(joint))
 write('summary.json',s)
 Path('result.md').write_text(f"# {d['id']} · {d['title']}\n\nAt {s['witness']}, the registered {s['primary']} instrument read **{s['observed']:.8f}**. The forecast was {s['candidate']:.8f} and the competing forecast {s['rival']:.8f}. The predicted standard uncertainty is {s['sigma']:.7f}. The eight-channel simultaneous 95% interval is [{p['corrected95_low']:.8f}, {p['corrected95_high']:.8f}]. Candidate in interval: {s['candidate_in']}; rival in interval: {s['rival_in']}. The joint Mahalanobis test admitted the candidate in {s['candidate_joint_pass']}/{s['preparations']} preparations and the rival in {s['rival_joint_pass']}/{s['preparations']}. These are finite simulated acquisitions. One session is drawn per preparation.\n\nThe 95% bands project a single eight-dimensional ellipsoid per preparation and are intentionally wider than an individual marginal interval. The tables retain all observed outcomes and signed errors, including any simultaneous or joint miss. The per-issued and per-returned phase components share outcomes and covariances.\n\n{d['assumptions']}\n\n[All eight readings](scores.csv) · [Full branch denominators](records.json) · [Residual covariance test](joint.json) · [Frozen protocol](protocol.md)\n\n![Primary simultaneous intervals and both forecasts](figure.svg)\n")
 rows=[x for x in rs if x['channel']==d['primary']];vv=[r[k] for r in rows for k in ('corrected95_low','corrected95_high','candidate','rival')];lo=min(vv);hi=max(vv);Y=lambda x:145-110*(x-lo)/(hi-lo)
 out=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="200"><rect width="720" height="200" fill="white"/>',f'<text x="12" y="18">{d["id"]} · {d["primary"]} · simultaneous 95% intervals</text>']
 for i,r in enumerate(rows):
  x=32+i*650/(len(rows)-1);out.append(f'<path d="M{x:.1f} {Y(r["corrected95_low"]):.1f} V{Y(r["corrected95_high"]):.1f}" stroke="#256384" stroke-width="3"/><circle cx="{x:.1f}" cy="{Y(r["candidate"]):.1f}" r="3"/><circle cx="{x:.1f}" cy="{Y(r["rival"]):.1f}" r="3" fill="#c85418"/><text x="{x-6:.1f}" y="163" font-size="10">{i+1}</text>')
 out+=['<text x="22" y="185" font-size="11">Preparations in scores.csv order · Black candidate · Orange rival · Blue interval</text></svg>'];Path('figure.svg').write_text('\n'.join(out)+'\n')
if __name__=='__main__':main()
