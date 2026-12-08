"""Score previously locked event-native T16 routes, retaining both raw click matrices."""
import os
for variable in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[variable]="1"
from pathlib import Path
import argparse
import csv
import hashlib
import numpy as np
from receiver import Receiver,Evaluation,scored_density
from select_routes import csvtable,calibration,eligible, NAMES
from benchmark import time_benchmark


def render_plot(out, summary):
    # Hand-authored SVG uses the actual conditional moments computed above.
    colors=['#23538d','#ad4b26']
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="740" height="384" viewBox="0 0 740 384">',
           '<rect width="740" height="384" fill="white"/>',
           '<g font-family="sans-serif" fill="#182431">',
           '<text x="30" y="34" font-size="22" font-weight="bold">Far-click readings on two locked routes</text>']
    values=[(k,[row[k] for row in summary]) for k in ('Q_A','p_A','F','p0','Q_B','predicted_Q_B')]
    lo=min(0.,*(x for _,pair in values for x in pair)); hi=max(.5,*(x for _,pair in values for x in pair))
    lo=np.floor(lo*10)/10; hi=np.ceil(hi*10)/10
    y=lambda value: 291.-180*(value-lo)/(hi-lo)
    for tick in np.linspace(lo,hi,5):
        parts += [f'<path d="M 60 {y(tick):.2f} H 709" stroke="#d7dce1"/>',
                  f'<text x="53" y="{y(tick)+5:.2f}" text-anchor="end" font-size="12">{tick:.2f}</text>']
    for idx,(key,pair) in enumerate(values):
        center=111+idx*107
        for j,value in enumerate(pair):
            x=center+j*20-20
            parts.append(f'<rect x="{x}" y="{min(y(value),y(0)):.3f}" width="18" height="{abs(y(value)-y(0)):.3f}" fill="{colors[j]}"/>')
        title=['Q_A','p_A','far mass','A zero','Q_B','rest forecast'][idx]
        parts.append(f'<text x="{center}" y="316" font-size="13" text-anchor="middle">{title}</text>')
    for j in range(2):
        x=55+95*j
        parts.extend([f'<rect x="{x}" y="62" width="14" height="14" fill="{colors[j]}"/>',
                      f'<text x="{x+20}" y="75" font-size="15">Route {j+1}</text>'])
    parts.append('<text x="56" y="357" font-size="13">First click in chain cells 3–32. Phase and population readings are conditional on that click.</text></g></svg>')
    (out/'T16.svg').write_text('\n'.join(parts)+'\n')


def main(root,out):
    out.mkdir(parents=True,exist_ok=True)
    if hashlib.sha256((root/'locked.csv').read_bytes()).hexdigest() != (root/'lock.sha256').read_text().split()[0]:
        raise ValueError('Route lock hash failed.')
    rows=list(csv.DictReader((root/'locked.csv').open()))
    qa_rates=calibration(out)
    checks=[]; matrices=[]; readings=[]; marginals=[]; analyzers=[]; windows=[]; dark=[]; coords=[]
    def check(test,value,limit,kind='<='):
        ok=bool(value<=limit if kind=='<=' else value>limit)
        checks.append(dict(test=test,value=value,relation=kind,limit=limit,passed=int(ok)))
    for idx,row in enumerate(rows):
        route,upper,lower=row['route'],row['upper'],row['lower']
        x=[float(row[k]) for k in 'abc']
        ev=Evaluation(Receiver(upper,lower),x)
        near=scored_density(ev.cov,8,10)
        far=scored_density(ev.cov,10,40)
        f=far.trace().real
        rho=far/f
        series=time_benchmark(upper,lower,x)
        for t,(timednear,timedfar),surv in series:
            windows.append(dict(route=route,t=t,near=timednear.trace().real,far=timedfar.trace().real,
                                survival=surv,normalization_error=abs(timednear.trace()+timedfar.trace()+surv-1)))
        timed=series[-1][1]
        surv=series[-1][2]
        dark.append(dict(route=route,dark_dimension=ev.n_dark,dark_launch_mass=ev.dark,
                         slowest_bright_decay_rate=-ev.abscissa,survival_at_65536=surv))
        check(route+'_tail',abs(surv-ev.dark),1e-7)
        check(route+'_time_norm',max(w['normalization_error'] for w in windows if w['route']==route),1e-8)
        check(route+'_total_mass',abs(near.trace()+far.trace()+ev.dark-1),1e-9)
        for ch,(d,tmat) in enumerate(zip((near,far),timed)):
            label=('near','far')[ch]
            check(route+'_'+label+'_timed_entry',np.max(abs(d-tmat)),1e-7)
            check(route+'_'+label+'_hermitian',np.max(abs(d-d.conj().T)),1e-9)
            check(route+'_'+label+'_positivity',max(0,-np.linalg.eigvalsh(d).min()),1e-9)
            for i in range(3):
                for j in range(3):
                    matrices.append(dict(route=route,channel=label,row='SAB'[i],col='SAB'[j],real=d[i,j].real,
                                         imag=d[i,j].imag,timed_real=tmat[i,j].real,timed_imag=tmat[i,j].imag))
        r=dict(route=route,upper=upper,lower=lower,near=near.trace().real,F=f,survival=ev.dark,p_S=rho[0,0].real)
        for j,probe in ((1,'A'),(2,'B')):
            q=-2*rho[j,0].imag
            xq=2*rho[j,0].real
            r.update({f'Q_{probe}':q,f'X_{probe}':xq,f'p_{probe}':rho[j,j].real})
            check(route+'_'+probe+'_orthogonal',abs(xq),1e-9)
            pzero=rho[3-j,3-j].real
            for name,value in [('Q',q),('X',xq)]:
                # Direct projectors against the density, using basis S,A,B.
                bra=np.zeros(3,complex); bra[0]=1/np.sqrt(2)
                bra[j]=(1j if name=='Q' else 1)/np.sqrt(2)
                plus=(bra@rho@bra.conj()).real
                bra[j]*=-1
                minus=(bra@rho@bra.conj()).real
                analyzers.append(dict(route=route,probe=probe,axis=name,p_plus=plus,p_zero=pzero,p_minus=minus))
                check(f'{route}_{probe}_{name}_prob',max(abs(plus+minus+pzero-1),abs(plus-minus-value)),1e-9)
        r['p0']=r['p_B']
        r['predicted_Q_B']=float(row['predicted_Q_B'])
        r['prediction_error']=r['Q_B']-r['predicted_Q_B']
        r['raw_Q_B']=f*r['Q_B']
        readings.append(r)
        coord=np.array([r[k] for k in NAMES])
        coords.append(coord)
        check(route+'_lock_coords',max(abs(coord-[float(row[k]) for k in NAMES])),1e-9)
        pred=np.sin(qa_rates[1]/qa_rates[0]*np.arcsin(r['Q_A']))
        check(route+'_rest_forecast',abs(r['predicted_Q_B']-pred),1e-9)
        marginal=np.zeros((3,3),complex);marginal[0,0]=r['p0'];marginal[1:,1:]=rho[:2,:2]
        marginals.append(marginal)
    r1,r2=readings; co=np.r_[tuple(float(rows[0][k]) for k in 'abc'),tuple(float(rows[1][k]) for k in 'abc')]
    diff=max(abs(coords[0]-coords[1])); gap=r2['Q_B']-r1['Q_B']
    primary=[dict(max_coordinate_diff=diff,each_cut=int(eligible(co,*coords)),signed_gap_R2_minus_R1=gap,
                  abs_gap=abs(gap),threshold=.02,primary_pass=int(eligible(co,*coords) and abs(gap)>.02),
                  raw_B_gap=r2['raw_Q_B']-r1['raw_Q_B'],conditional_marginal_trace_distance=
                  np.linalg.norm(marginals[1]-marginals[0],ord='nuc')/2,raw_marginal_trace_distance=
                  np.linalg.norm(r2['F']*marginals[1]-r1['F']*marginals[0],ord='nuc')/2)]
    m_rows=[]
    for r,m in zip(readings,marginals):
        for i in range(3):
            for j in range(3):
                m_rows.append(dict(route=r['route'],row=('vac','S','A')[i],col=('vac','S','A')[j],
                                   real=m[i,j].real,imag=m[i,j].imag,raw_real=r['F']*m[i,j].real,
                                   raw_imag=r['F']*m[i,j].imag))
    x0=[float(rows[0][k]) for k in 'abc']
    blank=Evaluation(Receiver('...','...'),x0)
    bd=scored_density(blank.cov,10,40); bf=bd.trace().real
    check('blank_far',bf,.01,'>');check('blank_material_excitation',np.max(abs(bd[1:,:]))/bf,1e-9)
    detached=Evaluation(Receiver(rows[0]['upper'],rows[0]['lower'],connected=False),x0)
    check('detached_click',abs(detached.near)+abs(detached.raw[2]),1e-9)
    check('detached_survival',abs(detached.dark-1),1e-9)
    with (out/'calibration.csv').open() as fh:
        for row in csv.DictReader(fh):
            check(row['probe']+'_restfit_'+row['u'],abs(float(row['Q_measured'])-float(row['Q_pred'])),1e-9)
            if float(row['u'])>0:
                check(row['probe']+'_positive_'+row['u'],float(row['Q_measured']),0.,'>')
    for name,data in [('primary',primary),('readings',readings),('checks',checks),('density',matrices),
                      ('marginals',m_rows),('analyzers',analyzers),('windows',windows),('dark',dark)]:
        csvtable(out/(name+'.csv'),data)
    render_plot(out,readings)
    print(primary)
    print(f'{sum(c["passed"] for c in checks)}/{len(checks)} validation checks passed')
    if not all(c['passed'] for c in checks):
        print([c for c in checks if not c['passed']])
        raise SystemExit(1)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--lock-dir',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    main(args.lock_dir,args.out)
