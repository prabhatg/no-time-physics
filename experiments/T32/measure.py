from pathlib import Path
import sys,json
import numpy as np
from scipy.linalg import expm,solve_continuous_lyapunov
from numpy.polynomial.legendre import leggauss
from io_study import ROOT,read,write,checking

def model(g,k,chi,start):
    h=np.zeros((3,3));h[0,1]=h[1,0]=h[1,2]=h[2,1]=g/np.sqrt(2)
    contact=np.zeros((6,6));contact[4,4]=chi/2;contact[5,5]=-chi/2
    hopping=np.kron(h,np.eye(2));generator=-1j*(hopping+contact)-k*np.eye(6)/2
    v=np.zeros(6);v[2*start:2*start+2]=1/np.sqrt(2)
    cov=solve_continuous_lyapunov(generator,-np.outer(v,v))
    blocks=np.array([k*cov[2*j:2*j+2,2*j:2*j+2] for j in range(3)])
    return generator,v,cov,blocks,hopping,contact

def main(out):
    cfg=json.loads((ROOT/'inputs.json').read_text());checks=[];ledger=[];outcomes=[];energies=[];meas=[]
    fit=float(read(out/'calibration.csv')[0]['fit_gain'])
    pred={(r['case'],int(r['site'])):r for r in read(out/'forecast.csv')}
    for r in read(out/'calibration.csv'):checking(checks,'calibration '+r['dial'],float(r['fit_error']),1e-10)
    pa=np.array([[1,1],[1,-1],[1,1j],[1,-1j]])/np.sqrt(2)
    for case,g,k,start in cfg['cases']:
        slopes=[];f0=pred[case,9];err=0
        for requested in [0]+cfg['gates']:
            dial=requested/fit; chi=dial*cfg['spin_material_gain']
            K,v,cov,blocks,H,T=model(g,k,chi,start)
            dec=np.outer(v,v);rho=blocks.sum(axis=0);probs=np.einsum('ai,ij,aj->a',pa,rho,pa.conj()).real
            # For F=2 rho[+,−], |plus+i minus|^2 gives Im F rather than −Im F.
            X=probs[0]-probs[1];Y=probs[3]-probs[2]
            outcomes.append(dict(case=case,chi=requested,dial=dial,X_plus=probs[0],X_minus=probs[1],
                                 Y_plus=probs[3],Y_minus=probs[2],X=X,Y=Y,Y_per_chi=Y/requested if requested else ''))
            checking(checks,case+f' complete at {requested}',abs(rho.trace().real-1),1e-9)
            if requested:slopes.append(Y/requested)
            else:
                checking(checks,case+' disabled phase',abs(Y),1e-9)
                for j,site in enumerate(cfg['source_sites']):
                    mass=float(blocks[j].trace().real);E0=2.*int(j==start);E1=2*mass
                    ledger.append(dict(case=case,site=site,energy_before=E0,energy_after=E1,delta_energy=E1-E0,energy_unit='model_E',source='captured_ensemble'))
                    checking(checks,case+f' mass site {site}',abs(mass-float(pred[case,site]['record_mass'])),1e-9)
                    checking(checks,case+f' delta site {site}',abs(E1-E0-float(pred[case,site]['energy_change'])),1e-9)
            if requested in (0,.125):
                for time in (0,1,3,'final'):
                    if time=='final':active=np.zeros((6,6),complex);integrated=cov
                    else:
                        u=expm(K*time);active=u@dec@u.conj().T;integrated=cov-u@cov@u.conj().T
                    bare=2*active.trace().real;stable=2*k*integrated.trace().real
                    h12=2*np.trace(H[:2,2:4]@active[2:4,:2]).real
                    h23=2*np.trace(H[2:4,4:6]@active[4:6,2:4]).real
                    tag=np.trace(T@active).real
                    energies.append(dict(case=case,chi=requested,time=time,active_bare=bare,shelved_bare=stable,bond_36=h12,bond_69=h23,spin_contact=tag,unoccupied_reference=0,total=bare+stable+h12+h23+tag))
                    checking(checks,case+f' ledger {requested} {time}',max(abs(bare+stable-2),abs(bare+stable+h12+h23+tag-2)),1e-9)
            if case=='normal' and requested==.125:
                nodes,weights=leggauss(96);integrated=np.zeros((6,6),complex)
                for t,w in zip((nodes+1)*24,weights*24):
                    y=expm(K*t)@v;integrated+=w*np.outer(y,y.conj())
                checking(checks,'clocked time quadrature to 48',np.max(abs(integrated-cov)),1e-10)
        weak=(4*slopes[-1]-slopes[-2])/3
        meas.append(dict(case=case,measured_weak=weak,forecast=float(f0['clock_weak']),waiting_rival=float(f0['waiting_rival']),
                         weak_error=weak-float(f0['clock_weak']),waiting_error=weak-float(f0['waiting_rival'])))
        checking(checks,case+' weak response',abs(weak-float(f0['clock_weak'])),1e-6)
        if case=='normal':
            checking(checks,'positive local response',weak,.05,'>')
            checking(checks,'frozen-source rival miss',max(abs(r['delta_energy']) for r in ledger if r['case']==case),.2,'>')
        if case=='cut':checking(checks,'wait-only rival miss',abs(weak-float(f0['waiting_rival'])),.5,'>')
    for name,r in [('measurements',meas),('source_ledger',ledger),('ramsey_counts',outcomes),('energy_budget',energies),('checks',checks)]:
        write(out,name+'.csv',r)
    print(f'{sum(r["pass"] for r in checks)}/{len(checks)} passed')
if __name__=='__main__':main(Path(sys.argv[1]))
