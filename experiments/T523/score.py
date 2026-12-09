import json,zlib,html
from pathlib import Path
import numpy as np
cfg=json.loads(Path('inputs.json').read_text()); fs=json.loads(Path('forecasts.json').read_text()); rows=[]; first=''
for c in cfg['cases']:
    p,adc=np.frombuffer(zlib.decompress(Path(c['name']+'.i16le.z').read_bytes()),dtype='<i2').reshape(-1,2).T
    top=(adc>32*(2*c['j']-.5)).astype(float);negative=(p==1).astype(float);both=negative*top
    mat=np.stack([negative,top,both],axis=1)/.98; mu=mat.mean(0);cov=np.cov(mat.T)/len(p);grad=np.array([-mu[1],-mu[0],1])
    obs=list(mu)+[mu[2]-mu[0]*mu[1]];ses=list(np.sqrt(np.diag(cov)))+[np.sqrt(grad@cov@grad)]
    r=dict(case=c['name'],issued=len(p),missed=int(sum(p==2)),joint_estimator_covariance=cov.tolist(),values={})
    for k,v,se in zip(('port','top','both','cov'),obs,ses):
        cand,alt=[fs[c['name']][t][k] for t in ('candidate','rival')];b=max(.003,4*se)
        r['values'][k]=dict(observed=v,se=se,candidate=cand,rival=alt,band=b,candidate_within=bool(abs(v-cand)<=b),rival_within=bool(abs(v-alt)<=b))
    rows.append(r)
Path('scores.json').write_text(json.dumps(rows,indent=2)+'\n')
first=rows[0]['values']['port'];finding=cfg['interpret']+' First terminal port %.6f ± %.6f, candidate %.6f, rival %.6f.'%(first['observed'],first['se'],first['candidate'],first['rival'])
lines=['# '+cfg['title'],'',finding,'','| Train | Readout | Seen | SE | Candidate | Rival | Allowed error |','|---|---|---:|---:|---:|---:|---:|'];svg=['<svg xmlns="http://www.w3.org/2000/svg" width="780" height="%s"><rect width="100%%" height="100%%" fill="white"/><g font-family="sans-serif" font-size="14"><text x="10" y="18">Terminal port probability, blue observed with ±4 SE, circle candidate, square rival</text>'%(40+35*len(rows))]
for i,row in enumerate(rows):
    for k,a in row['values'].items():lines.append('| %s | %s | %.6f | %.6f | %.6f | %.6f | %.6f |'%(row['case'],k,a['observed'],a['se'],a['candidate'],a['rival'],a['band']))
    a=row['values']['port']; y=45+i*35; pos=lambda x:255+450*x
    svg.append(f'<text x="10" y="{y}">{html.escape(row["case"])}</text><path d="M {pos(a["observed"]-4*a["se"])} {y} H {pos(a["observed"]+4*a["se"])}" stroke="blue" stroke-width="4"/><circle cx="{pos(a["candidate"])}" cy="{y-3}" r="3"/><rect x="{pos(a["rival"])-2}" y="{y+3}" width="5" height="5" fill="red"/>')
Path('figure.svg').write_text(''.join(svg)+'</g></svg>\n')
lines+=['',cfg['limitations'],'','See scores.json for each missing-return count and joint covariance. Forces deflecting the final reader were calibrated at 32 ADC counts per level; bounded centroid noise at ±3 counts cannot cross the level boundary. All acquisitions are simulations.']
Path('result.md').write_text('\n'.join(lines)+'\n')
Path('summary.json').write_text(json.dumps(dict(id=cfg['id'],kind='simulation',title=cfg['title'],finding=finding,assumptions=cfg['limitations']),indent=2)+'\n')
