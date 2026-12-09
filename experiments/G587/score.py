import json,zlib,html
from pathlib import Path
import numpy as np
cfg=json.loads(Path('inputs.json').read_text());fs=json.loads(Path('forecasts.json').read_text());rows=[];lines=[];units=cfg['unit']
for c in cfg['cases']:
    p,adc=np.frombuffer(zlib.decompress(Path(c['name']+'.i16le.z').read_bytes()),dtype='<i2').reshape(-1,2).T;active=p!=2;n=len(p)
    obs=np.stack([(p==1),np.where(active,adc/1000,0)],axis=1)/.982
    v=obs.mean(0);cov=np.cov(obs.T)/n;row=dict(case=c['name'],issued=n,missing=n-int(sum(active)),covariance=cov.tolist(),values={})
    for i,k in enumerate(('port','meter')):
        s=np.sqrt(cov[i,i]);band=max(.003,4*s);cand,alt=[fs[c['name']][t][k] for t in ('candidate','rival')]
        row['values'][k]=dict(observed=v[i],se=s,candidate=cand,rival=alt,band=band,candidate_within=bool(abs(v[i]-cand)<=band),rival_within=bool(abs(v[i]-alt)<=band))
        lines.append('| %s | %s | %.6f | %.6f | %.6f | %.6f | %.6f |'%(c['name'],k,v[i],s,cand,alt,band))
    rows.append(row)
Path('scores.json').write_text(json.dumps(rows,indent=2)+'\n')
v=rows[0]['values']['meter'];finding=cfg['interpret']+' First meter %.6f ± %.6f %s, predicted %.6f vs rival %.6f.'%(v['observed'],v['se'],units,v['candidate'],v['rival'])
Path('summary.json').write_text(json.dumps(dict(id=cfg['id'],title=cfg['title'],kind='simulation',finding=finding,assumptions=cfg['limitations']),indent=2)+'\n')
Path('result.md').write_text('\n'.join(['# '+cfg['title'],'',finding,'','| Train | Record | Observed | SE | Candidate | Rival | Allowed |','|---|---|---:|---:|---:|---:|---:|',*lines,'',cfg['limitations'],'','See scores.json for per-issue covariance, missed detector windows and dispositions. All inputs are simulated.'])+'\n')
top=max(max(row['values']['meter'][k] for k in ['candidate','observed','rival']) for row in rows); pos=lambda x:230+460*x/max(.001,top)
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="805" height="%d"><rect width="100%%" height="100%%" fill="white"/><g font-family="sans-serif" font-size="13"><text x="10" y="18">Terminal meter (%s), blue observed ±4 SE, black candidate, red rival</text>'%(40+35*len(rows),html.escape(units))]
for i,row in enumerate(rows):
    v=row['values']['meter'];y=45+35*i;svg.append(f'<text x="10" y="{y}">{html.escape(row["case"])}</text><path d="M {pos(v["observed"]-4*v["se"])} {y} H {pos(v["observed"]+4*v["se"])}" stroke="blue" stroke-width="3"/><circle cx="{pos(v["candidate"])}" cy="{y-3}" r="3"/><circle cx="{pos(v["rival"])}" cy="{y+3}" r="2.5" fill="red"/>')
Path('figure.svg').write_text(''.join(svg)+'</g></svg>\n')
