"""Linear contrasts of the published DESI DR1 transverse and radial BAO likelihood."""
import argparse
import csv
from pathlib import Path
import numpy as np

def table(path,rows):
    with path.open('w') as stream:
        w=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k:f'{v:.12g}' if isinstance(v,(float,np.floating)) else v for k,v in row.items()})

def weights(zz,rule):
    """Return integration weights for each interval and three sampled Hubble distances."""
    w=np.zeros((2,3))
    for i,(lo,hi) in enumerate(zip(zz,zz[1:])):
        if rule=='linear':
            w[i,i:i+2]=(hi-lo)/2
        else:
            for j in range(3):
                other=np.delete(zz,j)
                basis=np.poly1d(np.poly(other)/np.prod(zz[j]-other))
                prim=np.polyint(basis)
                w[i,j]=prim(hi)-prim(lo)
        # Both rules must integrate the constant and linear functions exactly.
        assert np.allclose(w[i].sum(),hi-lo) and np.allclose(w[i]@zz,(hi**2-lo**2)/2)
    return w

def main(src,out):
    with src.open() as f:rows=list(csv.DictReader(f))
    zz=np.array([float(r['z']) for r in rows])
    assert np.array_equal(zz,np.array([.510,.706,.930]))
    dm=np.array([float(r['DM_over_rd']) for r in rows])
    dh=np.array([float(r['DH_over_rd']) for r in rows])
    cov=np.zeros((6,6))
    for i,r in enumerate(rows):
        v,c,s=(float(r[k]) for k in ('var_DM','cov_DM_DH','var_DH'))
        cov[2*i:2*i+2,2*i:2*i+2]=[[v,c],[c,s]]
    assert np.min(np.linalg.eigvalsh(cov))>0
    readings=np.column_stack((dm,dh)).ravel()
    byinterval=[];joint=[]
    for rule in ('linear','quadratic'):
        w=weights(zz,rule)
        design=np.zeros((2,6))
        design[:,0::2]=[[-1,1,0],[0,-1,1]]
        design[:,1::2]=-w
        residual=design@readings
        error=design@cov@design.T
        sigma=np.sqrt(np.diag(error))
        chi2=float(residual@np.linalg.solve(error,residual))
        for i,d in enumerate(residual):
            # A smooth-in-interval bump with value zero at each measured Hubble distance endpoint.
            # Its peak required to absorb d follows from integral of 4u(1-u)=2/3.
            byinterval.append(dict(rule=rule,from_z=zz[i],to_z=zz[i+1],
                    measured_transverse_increment=dm[i+1]-dm[i],
                    integrated_radial=w[i]@dh,residual=d,sigma=sigma[i],marginal_z=d/sigma[i],
                    endpoint_preserving_peak_shift=1.5*d/(zz[i+1]-zz[i])))
        joint.append(dict(rule=rule,var_1=error[0,0],cov_12=error[1,0],var_2=error[1,1],
                    correlation=error[1,0]/np.prod(sigma),chi2=chi2,dof=2,gaussian_tail=np.exp(-chi2/2)))
    out.mkdir(exist_ok=True,parents=True)
    table(out/'intervals.csv',byinterval);table(out/'joint.csv',joint)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out',type=Path)
    args=p.parse_args();main(Path(__file__).with_name('dr1-input.csv'),args.out)
