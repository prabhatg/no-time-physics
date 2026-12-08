import csv,json
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
ROOT=Path(__file__).resolve().parent
def emit(path,rows):
    with (ROOT/path).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
        for row in rows:w.writerow({k:f'{v:.10g}' if isinstance(v,float) else v for k,v in row.items()})
def abundance():
    inp=json.loads((ROOT/'inputs.json').read_text())
    wb,sw=inp['omega_b'],inp['sigma_omega_b']; target=np.array([inp['D_in_1e_minus5'],inp['Y4']]);err=np.array([inp['sigma_D'],inp['sigma_Y4']])
    with (ROOT/'grid.csv').open() as f:src=list(csv.DictReader(f))
    rows=[]; tests=[]
    for year in ('2021','2024'):
        model={}
        for dn in (0,1):
            group=sorted((r for r in src if r['release']==year and float(r['delta_N'])==dn),key=lambda r:float(r['omega_b']))
            grid=np.array([float(r['omega_b']) for r in group])
            values=np.array([[float(r[key])*factor for key,factor in [('D_H',1e5),('Y4',1),('sigma_D_H',1e5),('sigma_Y4',1)]] for r in group])
            interp=PchipInterpolator(grid,values,axis=0,extrapolate=False)
            assert np.max(np.abs(interp(grid)-values))<1e-12
            model[dn]=interp
            # A second, piecewise-linear interpolation quantifies tabulation sensitivity.
            tests.append(dict(release=year,extra_species=dn,D_pchip_minus_linear=float(interp(wb)[0]-np.interp(wb,grid,values[:,0])),Y_pchip_minus_linear=float(interp(wb)[1]-np.interp(wb,grid,values[:,1]))))
        baseline=model[0](wb)[0]
        match=brentq(lambda w:model[1](w)[0]-baseline,.021,.026,xtol=1e-14)
        for kind,dn,w in [('fixed_standard',0,wb),('fixed_plus_one',1,wb),('matched_theory_D',1,match)]:
            # For matched-D, w follows the baseline density under the equality constraint.
            # Its parametric derivative is distinct from using an independent CMB prior at w.
            dw=1. if kind!='matched_theory_D' else model[0].derivative()(wb)[0]/model[1].derivative()(w)[0]
            v=model[dn](w); deriv=model[dn].derivative()(w)[:2]*dw
            r=v[:2]-target; sig=np.sqrt(err**2+v[2:]**2+(sw*deriv)**2)
            cov=np.diag(err**2+v[2:]**2)+np.outer(sw*deriv,sw*deriv)
            rho_bounds=[]
            for rho in np.linspace(-1.,1.,401):
                test=cov.copy();test[0,1]+=rho*v[2]*v[3];test[1,0]=test[0,1]
                rho_bounds.append(float(r@np.linalg.solve(test,r)))
            rows.append(dict(release=year,case=kind,delta_N=dn,omega_b=float(w),omega_shift_in_base_sigmas=float((w-wb)/sw),D_times_1e5=float(v[0]),Y4=float(v[1]),D_sigma_total=float(sig[0]),Y_sigma_total=float(sig[1]),D_pull=float(r[0]/sig[0]),Y_pull=float(r[1]/sig[1]),chisq_conditional=float(r@np.linalg.solve(cov,r)),chisq_min_sampled_rho=min(rho_bounds),chisq_max_sampled_rho=max(rho_bounds)))
    emit('abundances.csv',rows);emit('interpolation.csv',tests)
def rate_clocks():
    # Species abundances per baryon, plus elapsed reference seconds in arbitrary normalization.
    def solve(speed,material):
        def rhs(x,y):
            n,p,d,he,t=y;temp=np.exp(-x);H=speed*np.exp(-2*x)
            weak=material*(1.5*temp**5*(n-np.exp(-1/temp)*p)+.02*n)
            bind=material*(3*temp**1.5*n*p-15*temp**4*d)
            fuse=material*4*temp**2*d*d
            return np.array([-weak-bind,weak-bind,bind-2*fuse,fuse,1.])/H
        q=solve_ivp(rhs,(0.,2.),[.18,.82,0.,0.,0.],method='DOP853',rtol=1e-12,atol=1e-14)
        assert q.success and np.max(np.abs(np.array([1,1,2,4])@q.y[:4]-1))<2e-12
        assert np.min(q.y[:4])>=-1e-12
        return q.y[:,-1]
    rows=[];base=solve(1,1)
    for speed,mat in [(1,1),(3,3),(3,1),(1,3)]:
        y=solve(speed,mat)
        rows.append(dict(expansion_scale=speed,reaction_scale=mat,n=float(y[0]),p=float(y[1]),d=float(y[2]),he4=float(y[3]),elapsed_reference_units=float(y[4]),max_abundance_shift=float(max(abs(y[:4]-base[:4])))))
    assert rows[1]['max_abundance_shift']<1e-11 and abs(3*rows[1]['elapsed_reference_units']-rows[0]['elapsed_reference_units'])<1e-10
    assert min(r['max_abundance_shift'] for r in rows[2:])>.01
    emit('rate-symmetry.csv',rows)
if __name__=='__main__':abundance();rate_clocks()
