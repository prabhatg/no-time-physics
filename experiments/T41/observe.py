"""Apply explicit control, two memory writes and conditional pointer rotations, then read joint projectors."""
from common import inputs,read,table,bars,checked
import numpy as np, math, sys,itertools
from collections import defaultdict
Z=np.diag([1.,-1.]); X=np.array([[0.,1.],[1.,0.]])
def setup(p,angle):
    # Source becomes A. B starts blank and is tagged by a controlled NOT. E starts blank.
    q=np.zeros((2,2,2)); q[0,0,0]=math.sqrt(p); q[1,0,0]=math.sqrt(1-p)
    q[1]=q[1,::-1,:].copy()
    rot=np.array([[math.cos(angle),-math.sin(angle)],[math.sin(angle),math.cos(angle)]])
    q[1]=q[1]@rot.T
    return q

def run(out):
    rows=read('T32_source_ledger.csv')
    populations={}
    for case in dict.fromkeys(x['case'] for x in rows):
        group=sorted([x for x in rows if x['case']==case],key=lambda x:-float(x['energy_before']))
        energies=np.array([float(x['energy_after']) for x in group])
        populations[case]=energies[0]/np.sum(energies)
    delta=math.atan(2*math.sqrt(populations['normal']*(1-populations['normal'])))
    theta=math.atan2(*[float(next(x[k] for x in read('T28_calibration.csv') if x['material']=='B')) for k in ('sin','cos')])
    angles={'coherent':0.,'partial':2*theta,'marked':math.pi/2}
    predictions={(r['case'],r['tag'],int(r['a']),int(r['b']),int(r['s']),int(r['t'])):float(r['pair']) for r in read('forecast.csv')}
    observations=[]; scores=[]; chsh={}; margin={}
    for case,p in populations.items():
        for tag in inputs()['tags']:
            state=setup(p,angles[tag]); signed=0.
            for a,op_a in enumerate([Z,X]):
                av,avec=np.linalg.eigh(op_a)
                for b,d in enumerate([delta,-delta]):
                    bv,bvec=np.linalg.eigh(Z*math.cos(d)+X*math.sin(d))
                    amplitudes=np.einsum('ai,bj,abk->ijk',avec.conj(),bvec.conj(),state)
                    joint=(np.abs(amplitudes)**2).sum(axis=2)
                    scores.append((f'{case} {tag} {a}{b} probability conservation',abs(joint.sum()-1),'<=',2e-11))
                    if a==b==0: margin[case,tag]=joint[1,:].sum()
                    for i,s in enumerate([-1,1]):
                        for j,t in enumerate([-1,1]):
                            prob=joint[i,j]; key=(case,tag,a,b,s,t)
                            observations.append(dict(case=case,tag=tag,a=a,b=b,s=s,t=t,pair=format(prob,'.14g')))
                            scores.append(('pair '+' '.join(map(str,key)),abs(prob-predictions.pop(key)),'<=',2e-11))
                            signed+=(-1 if a==b==1 else 1)*s*t*prob
            chsh[case,tag]=signed
            scores.append((f'{case} {tag} local Z energy fraction',abs(margin[case,tag]-p),'<=',2e-11))
    assert not predictions
    scores.extend([('normal coherent CHSH',chsh['normal','coherent'],'>=',2.5),('normal full mark CHSH',chsh['normal','marked'],'<=',2),
                   ('cut product CHSH',max(chsh['cut',k] for k in angles),'<=',2+1e-9),
                   ('partial vs full',chsh['normal','partial']-chsh['normal','marked'],'>=',1e-6),
                   ('coherent vs partial',chsh['normal','coherent']-chsh['normal','partial'],'>=',1e-6),
                   ('reverse source',max(abs(chsh['normal',k]-chsh['reverse',k]) for k in angles),'<=',2e-11)])
    table(out,'observations.csv',observations); table(out,'chsh.csv',[dict(case=c,tag=t,S=format(v,'.14g'),p_donor=format(margin[c,t],'.14g')) for (c,t),v in chsh.items()])
    bars(out,'Bell parameter for identical local energy distributions','CHSH parameter S (local classical bound 2)',[(f'{c} / {t}',v) for (c,t),v in chsh.items() if c in ('normal','cut')])
    checked(out,scores)
if __name__=='__main__': run(sys.argv[1])
