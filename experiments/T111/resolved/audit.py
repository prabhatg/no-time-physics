"""Apply T103's post-primary every-eligible-bin rule to the T111 records."""
import argparse
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
from scipy.special import gammaln
from irregular import H,schedule
from meter import reference,gaps,cfg,p,cdf
from output import save_table
parser=argparse.ArgumentParser()
parser.add_argument('--output-dir',type=Path,required=True,help='Destination for freshly computed half-bin tables.')
ROOT=parser.parse_args().output_dir
ROOT.mkdir(parents=True,exist_ok=True)
edges=np.linspace(0.,40.,81)
targets=np.array([cdf(t) for t in edges[1:]])
eligibility=1e-6

def fine(dist,omega,nodes):
    # A cumulative convolution avoids repeatedly integrating from zero for every bin.
    x,w=np.polynomial.legendre.leggauss(nodes)
    t=edges[:-1,None]+.25*(x+1)
    f=np.zeros_like(t)
    for k,weight in dist.items():
        f+=weight*np.exp((k-1)*np.log(t)-t-gammaln(k))
    F=np.array([cdf(v) for v in t.ravel()]).reshape(t.shape)
    def stop(z):
        partial=np.cumsum(.25*((z*f)@w),axis=0)
        inside=np.cumsum(.25*((z*f*F)@w),axis=0)
        return np.diff(np.r_[0,targets*partial-inside])
    return stop(np.exp(1j*omega*t)),stop(t)

rows=[];summary=[]
for prep,seed,d,g in schedule():
    dist=g.lengths()[H]
    mass,mom=fine(dist,0.,20)
    mass=mass.real
    reference_mass=reference(g,0.,half_bins=True)[:,0].real
    for kind,gap in gaps.items():
        omega=(1-cfg['lambda_travel'])*gap
        ref=reference(g,omega,half_bins=True)[:,0]
        forecast=fine(dist,omega,20)[0]
        refined=fine(dist,omega,28)[0]
        assert max(abs(forecast-refined))<1e-12
        subset=[]
        for j,(rm,cm) in enumerate(zip(reference_mass,mass)):
            eligible=p*rm>=eligibility
            if eligible:
                z=ref[j]/rm
                e=2. if cm<=0 else abs(z-forecast[j]/cm)
                er=2. if cm<=0 else abs(z-np.exp(1j*omega*mom[j]/cm))
            else:e=er=None
            row=dict(preparation=prep,seed=seed,depth=d,material=kind,bin_lo=edges[j],bin_hi=edges[j+1],
                     physical_home=p*rm,predicted_home=p*cm,eligible=eligible,missing=eligible and cm<=0,
                     complex_error=e if e is not None else '',mean_rival_error=er if er is not None else '')
            rows.append(row)
            if eligible:subset.append(row)
        w=np.array([r['physical_home'] for r in subset])
        err=np.array([r['complex_error'] for r in subset]);rival=np.array([r['mean_rival_error'] for r in subset])
        summary.append(dict(preparation=prep,seed=seed,depth=d,material=kind,eligible_bins=len(w),
                            missing=sum(r['missing'] for r in subset),failures_001=sum(err>=.01),
                            minimum=min(err),maximum=max(err),weighted_mean=np.average(err,weights=w),
                            rival_failures_001=sum(rival>=.01),rival_min=min(rival),rival_max=max(rival)))
save_table(ROOT/'scores.csv',summary);save_table(ROOT/'bins.csv',rows)
