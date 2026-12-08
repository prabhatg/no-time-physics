"""Post-primary protocol. Propagate both finite three-level clocks including the double excitation."""
import csv,sys
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from turn import frame,k_for,walk
from common import write_rows
def run(v,f,choice,aligned):
    H=10*f;L=round(v*H);ms=[.2/f,.65/f];ks=[k_for(m,v) for m in ms]
    prep=[np.r_[1.,frame(m,k,False)[:,0]]/np.sqrt(2) for m,k in zip(ms,ks)]
    rho=np.outer(np.kron(*prep),np.kron(*prep).conj())
    if not aligned:
        # Independent phases remove each hand's vacuum–occupied coherence.
        labels=np.array([(a!=0,b!=0) for a in range(3) for b in range(3)])
        rho*=np.all(labels[:,None,:]==labels[None,:,:],axis=-1)
    for direction in [1,-1]:
        if direction==-1 and choice=='steered':
            us=[block_diag(1,frame(m,-k,False)@frame(m,k,False).conj().T) for m,k in zip(ms,ks)]
            u=np.kron(*us);rho=u@rho@u.conj().T
        for h in range(1,H+1):
            dx=direction*((h*L)//H-((h-1)*L)//H)
            us=[block_diag(1,np.exp(1j*direction*k*dx)*walk(m,direction*k)) for m,k in zip(ms,ks)]
            u=np.kron(*us);rho=u@rho@u.conj().T
    analyzer=np.kron(*[block_diag(1,frame(m,-k,False).conj().T) for m,k in zip(ms,ks)])
    rho=analyzer@rho@analyzer.conj().T
    one=[3,6,1,2];two=[4,5,7,8]
    sectors=[rho[0,0].real,np.trace(rho[np.ix_(one,one)]).real,np.trace(rho[np.ix_(two,two)]).real]
    raw=2*(rho[3,1]+rho[6,2]);assert abs(sum(sectors)-1)<1e-10
    return dict(v=v,f=f,turn=choice,preparation='aligned' if aligned else 'independent_random_phases',
                vacuum=sectors[0],accepted_one=sectors[1],both_excited=sectors[2],
                exchange_x=raw.real,exchange_y=raw.imag,conditional_x=raw.real/sectors[1],conditional_y=raw.imag/sectors[1])
if __name__=='__main__':
    out=[run(v,f,t,a) for v in (0.,.6) for f in (1,8) for t in ('sudden','steered') for a in (True,False)]
    reference=list(csv.DictReader((Path(__file__).resolve().parents[1]/'observations.csv').open()))
    for row in out:
        ref=next(r for r in reference if float(r['v'])==row['v'] and int(r['f'])==row['f'] and r['turn']==row['turn'])
        assert all(abs(row[k]-y)<1e-10 for k,y in [('vacuum',.25),('accepted_one',.5),('both_excited',.25)])
        for key in ['x','y']:
            pred=float(ref[key]) if row['preparation']=='aligned' else 0.
            assert abs(row['conditional_'+key]-pred)<1e-10
    write_rows(sys.argv[1],out)
