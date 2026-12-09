import json,zlib,html
from pathlib import Path
import numpy as np

def read(name):return json.loads(Path(name).read_text())
def raw(name):return np.frombuffer(zlib.decompress(Path(name).read_bytes()),dtype='<i2')
def classify(x):return np.where(x==-999,3,np.where(x< -16,0,np.where(x>16,2,1)))
def calc(rawCounts,pc,rc):
    # Each corrected negative/one-quantum indicator has zero weight for a missed read.
    pw=np.r_[np.linalg.solve(pc[:,:2]/pc.sum(1)[:,None],[0,1]),0]
    rw=np.r_[np.linalg.solve(rc[:,:3]/rc.sum(1)[:,None],[0,0,1]),0]
    obs=rawCounts/rawCounts.sum()
    p=pw@obs.sum(1);r=obs.sum(0)@rw;joint=pw@obs@rw
    return np.array([p,r,joint,joint-p*r])
def score():
    cfg=read('inputs.json'); fore=read('forecasts.json');cal=read('calibration.json')
    pcal=np.array(cal['port_counts']); ncal=cal['trials_per_load'];rcal=np.array([np.bincount(classify(row),minlength=4) for row in raw('pointer-calibration.i16le.z').reshape(3,ncal)])
    names=['port','loss','both','cov']; allrows=[];rng=np.random.default_rng(49120)
    # The same sampled detector calibrations are shared by every held-out case in each draw.
    def drawrows(counts):return np.array([rng.multinomial(sum(row),row/sum(row)) for row in counts])
    calibrations=[(drawrows(pcal),drawrows(rcal)) for _ in range(600)]
    reps=[];detail={}
    for c in cfg['cases']:
        trials=raw(c['name']+'.i16le.z').reshape(c.get('depth',1),c['n'],3)[-1]
        channel=classify(trials[:,2]); port=trials[:,1];counts=np.bincount(port*4+channel,minlength=12).reshape(3,4)
        v=calc(counts,pcal,rcal); draw=np.array([calc(rng.multinomial(c['n'],counts.ravel()/c['n']).reshape(3,4),pc,rc) for pc,rc in calibrations])
        reps.append(draw); se=draw.std(0,ddof=1)
        matched=counts[:2,:3];matched_loss=np.sum(matched[:,2]); matched_port=np.sum(matched[1])
        detail[c['name']]=dict(n=c['n'],paired_detected=int(matched.sum()),missed_port=int(counts[2].sum()),missed_pointer=int(counts[:,3].sum()),missed_both=int(counts[2,3]),raw_joint=counts.tolist(),corrected_loss_port_ratio=(float(v[1]/v[0]) if abs(v[0])>.005 else None),raw_matched_loss_port_ratio=(matched_loss/matched_port if matched_port else None),stat_covariance_of_estimates=np.cov(draw.T).tolist(),units='per issued train, terminal contact',switch=[int(np.sum(trials[:,0]==t)) for t in (0,1)])
        for i,k in enumerate(names):
            pred=fore[c['name']]['candidate'][k]; alt=fore[c['name']]['rival'][k]; bound=max(.003,4*se[i])
            allrows.append(dict(case=c['name'],observable=k,observed=v[i],se=se[i],candidate=pred,rival=alt,tolerance=bound,candidate_within=bool(abs(v[i]-pred)<=bound),rival_within=bool(abs(v[i]-alt)<=bound)))
    Path('scores.json').write_text(json.dumps(allrows,indent=2)+'\n')
    Path('ledger.json').write_text(json.dumps(dict(by_case=detail,cross_case_covariance=np.cov(np.hstack(reps).T).tolist(),column_order='case in inputs order, within case port loss both cov'),indent=2)+'\n')
    c=cfg['cases'][0]['name'];ps=allrows[:4]; precision=all(r['se']<.008 for r in ps[:2])
    first=', '.join('%s %.6f ± %.6f'%(r['observable'],r['observed'],r['se']) for r in ps)
    finding=cfg['interpret']+' '+c+' gave '+first+'.'
    lines=['# '+cfg['title'],'',finding,'','The ± values are one bootstrap standard error, including independent finite detector calibration. The terminal contact of each issued train contributes once. The mechanical and port readings share those trials. Calibration repeats are reused across cases.','', '| Case | Reading | Observed | SE | Candidate | Rival | Bound | Candidate / rival within |','|---|---|---:|---:|---:|---:|---:|---|']
    for x in allrows: lines.append('| {case} | {observable} | {observed:.6f} | {se:.6f} | {candidate:.6f} | {rival:.6f} | {tolerance:.6f} | {candidate_within} / {rival_within} |'.format(**x))
    lines+=['','The underlying scattering and marked probes were simulated; no laboratory trials were acquired. The port reads interferometric phase compatibility. Source levels, input axes, sector-phase law, reader calibration, force and length marks are supplied. The apparatus contains no flight interval. Angular-momentum units and reference phase are supplied, so these readings do not fix an absolute action or duration.','',cfg['limitations']]
    Path('result.md').write_text('\n'.join(lines)+'\n')
    Path('summary.json').write_text(json.dumps(dict(id=cfg['id'],title=cfg['title'],kind='simulation',finding=finding,assumptions=cfg['limitations'],precision_met=precision),indent=2)+'\n')
    h=50+30*len(allrows)
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="850" height="{h}" viewBox="0 0 850 {h}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" font-size="13"><text x="12" y="20">Terminal joint readings per issue | blue observation ± 4 SE | black candidate | red rival</text>']
    for i,x in enumerate(allrows):
        y=48+i*30;loc=lambda z:365+420*z
        svg.extend([f'<text x="12" y="{y}">{html.escape(x["case"]+" / "+x["observable"])}</text>',f'<path d="M {loc(x["observed"]-4*x["se"])} {y} H {loc(x["observed"]+4*x["se"])}" stroke="steelblue" stroke-width="3"/><circle cx="{loc(x["observed"])}" cy="{y}" r="3" fill="steelblue"/><circle cx="{loc(x["candidate"])}" cy="{y-4}" r="2.5"/><circle cx="{loc(x["rival"])}" cy="{y+4}" r="2.5" fill="firebrick"/>'])
    Path('figure.svg').write_text(''.join(svg)+'</g></svg>\n')
if __name__=='__main__':score()
