"""Two ensembles have equal single-cell distributions and distinct multi-cell coherences."""
import argparse
import cmath
import itertools
import json
import math
from pathlib import Path
from residence import field,direct_laser,write

def history(g,bits):
    intervals=[];phases=[]
    for j,high in enumerate(bits):
        # Before the middle pulse a later interval has the higher triangle weighting.
        late=bool(high) if j<4 else not high
        a=8*j+(4-8/1024 if late else 8/1024)
        b=a+4;intervals.append((a,b));phases.append(direct_laser(a,b,g))
    return intervals,sum(phases)
def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    fit=json.loads(a.source.read_text())['fit']
    cases=[('low',fit['kappa_bounds'][0],fit['trap_bounds'][1]),('nominal',fit['kappa'],fit['trap_fraction']),('high',fit['kappa_bounds'][1],fit['trap_bounds'][0])]
    rows=[]
    for q in (2,4):
        for gain,k,f in cases:
            g=field(k,f,q)
            ensembles=[(history(g,[1]*8),history(g,[0]*8)),
                       (history(g,[1]*4+[0]*4),history(g,[0]*4+[1]*4))]
            def signed_log(ensemble):
                log={}
                for intervals,p in ensemble:
                    for l,r in intervals:
                        for t,s in ((l,1),(r,-1)):
                            log[t,s]=log.get((t,s),0)+.5*q
                return log
            assert signed_log(ensembles[0])==signed_log(ensembles[1])
            for j in range(8):
                assert sorted(x[0][j] for x in ensembles[0])==sorted(x[0][j] for x in ensembles[1])
            means=[sum(p for _,p in e)/2 for e in ensembles]
            z=[sum(cmath.exp(1j*p) for _,p in e)/2 for e in ensembles]
            assert abs(means[0]-means[1])<1e-10
            sep=abs(z[1]-z[0])
            rows.append(dict(quanta=q,conversion=gain,launches_per_ensemble=2,gross_crossed=16*q,net_crossed=0,
                             cumulative_exterior_exposure_T=g,mean_phase=means[0],locked_visibility=abs(z[0]),
                             mixed_visibility=abs(z[1]),fringe_separation=sep,symmetric_floor=sep/2,
                             floor_above_001=int(sep/2>.01)))
    write(a.output,rows)
if __name__=='__main__':main()
