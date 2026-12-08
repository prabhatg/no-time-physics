"""Frequency-domain local actions and an independently integrated passive scattering network."""
import csv
from itertools import product
from pathlib import Path

import numpy as np
from scipy.integrate import simpson, solve_ivp
from scipy.special import roots_hermitenorm
import sympy as sp

A = np.array([3.,3.,3.]); B = np.array([1.25,10.,10.])
PACKETS = {'reference':(0.,.18), 'held':(.35,.32)}
GAPS = (0.,.2,1.,2.,4.)
FLUXES = (0.,np.pi/2,-np.pi/2,np.pi)
SPIN = np.array([1.,-1.])


def save(name, rows):
    with open(Path(name+'.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader()
        for r in rows:
            w.writerow({k:format(float(v),'.11g') if isinstance(v,(float,np.floating)) else v for k,v in r.items()})


def route(E,widths):
    d = np.asarray(E)[...,None]
    return np.prod((d-1j*widths)/(d+1j*widths), axis=-1)


def spectral(mean,sigma,gap,mode='local',identical=False,n=64):
    z,weights = roots_hermitenorm(n)
    energy = mean + sigma*z
    weights /= np.sqrt(2*np.pi)
    arms = []
    for widths in (A,A if identical else B):
        if mode=='local':
            transfer = route(energy[:,None]-gap*SPIN/2,widths)
        else:
            transfer = route(energy,widths)[:,None]*np.exp(-1j*SPIN*gap*2/2)
        arms.append(transfer)
    return np.array(arms), weights


def readings(arms, integrate, loop, q):
    # psi[p,s] includes the balanced split, recombination and initial |+x>.
    result = []
    for port,sign in [('bright',1),('dark',-1)]:
        psi=(arms[0]+sign*np.exp(1j*q*loop)*arms[1])/(2*np.sqrt(2))
        for basis in ('z','x','y'):
            amp = psi
            if basis!='z':
                v = psi[:,1] * (1 if basis=='x' else -1j)
                amp = np.stack(((psi[:,0]+v)/np.sqrt(2),(psi[:,0]-v)/np.sqrt(2)),axis=1)
            for s in (0,1): result.append(float(integrate(abs(amp[:,s])**2)))
    return np.array(result).reshape(2,3,2)


def ode_scatter(mean,sigma,gap,tight=False):
    widths=np.stack((A,B))[:,None,:]
    couplers=np.sqrt(2*widths)
    detunings=gap*SPIN[None,:,None]/2
    def pulse(t): return (2*sigma**2/np.pi)**.25*np.exp(-sigma**2*t*t-1j*mean*t)
    def rhs(t,flat):
        modes=flat.reshape(2,2,3)
        drive=np.broadcast_to(pulse(t),(2,2)).copy()
        d=np.empty_like(modes)
        for j in range(3):
            d[:,:,j]=-(widths[:,:,j]+1j*detunings[:,:,0])*modes[:,:,j]+couplers[:,:,j]*drive
            drive=drive-couplers[:,:,j]*modes[:,:,j]
        return d.ravel()
    t0,t1=-7/sigma,9/sigma+12/min(B)
    # Fine quadrature for readings, independent of adaptive internal solver mesh.
    grid=np.linspace(t0,t1,int(np.ceil((t1-t0)/(.025 if tight else .05)))+1)
    sol=solve_ivp(rhs,(t0,t1),np.zeros(12,complex),method='DOP853',t_eval=grid,
                  rtol=2e-11 if tight else 2e-9,atol=2e-13 if tight else 2e-11)
    assert sol.success
    modes=sol.y.reshape(2,2,3,-1)
    # Output of the last mode follows after traversing every previous mode.
    output=pulse(grid)[None,None,:]-(couplers[...,None]*modes).sum(axis=2)
    return output.transpose(0,2,1), lambda v: simpson(v,x=grid)


def main():
    tables=[]; scores=[]; contrasts=[]; checks=[]
    for label,(mean,sigma) in PACKETS.items():
        for gap in GAPS:
            for mode in ('local','scalar'):
                a,w=spectral(mean,sigma,gap,mode)
                for arm,am in zip(('A','B'),a):
                    coherence=w@(am[:,0]*am[:,1].conj())
                    contrasts.append(dict(packet=label,gap=gap,model=mode,arm=arm,
                                           ramsey_real=coherence.real,ramsey_imag=coherence.imag,
                                           coherence_magnitude=abs(coherence)))
                for flux,q in product(FLUXES,(1,-1)):
                    P=readings(a,lambda v:w@v,flux,q)
                    assert np.max(abs(P.sum(axis=(0,2))-1))<1e-12
                    for p,b,s in product(range(2),range(3),range(2)):
                        tables.append(dict(packet=label,gap=gap,model=mode,flux_over_pi=flux/np.pi,
                                           charge=q,port=('bright','dark')[p],spin_basis='zxy'[b],
                                           spin='+-'[s],joint_probability=P[p,b,s]))
                    if flux==np.pi/2 and q==1:
                        W=2*(P[0,0,0]-P[0,0,1]);scores.append(dict(packet=label,gap=gap,model=mode,
                            bright_given_plus=2*P[0,0,0],bright_given_minus=2*P[0,0,1],witness=W))
                # Node phases for the three contacts on each arm, two endpoints shared.
                phases=[np.array([.3,-1.2,.7,2.1,-.4]),np.array([.3,.8,-2.2,1.7,-.4])]
                gauged=np.array([arm*np.prod(np.exp(1j*np.diff(node))) for arm,node in zip(a,phases)])
                e=max(np.max(abs(readings(a,lambda v:w@v,np.pi/2,1)-readings(gauged,lambda v:w@v,np.pi/2,1))),
                      np.max(abs(readings(a,lambda v:w@v,np.pi/2,1)-readings(a,lambda v:w@v,-np.pi/2,-1))))
                checks.append(dict(packet=label,gap=gap,test='gauge_and_charge_'+mode,residual=e,tolerance=1e-12))
            # Recompute the independent width quadrature and time matrix on held-out scores.
            a,w=spectral(mean,sigma,gap); b,v=spectral(mean,sigma,gap,n=120)
            e=max(np.max(abs(readings(a,lambda x:w@x,F,1)-readings(b,lambda x:v@x,F,1))) for F in FLUXES)
            checks.append(dict(packet=label,gap=gap,test='quadrature_refinement',residual=e,tolerance=2e-9))
            if gap in (0.,4.):
                o,oi=ode_scatter(mean,sigma,gap); f,fi=ode_scatter(mean,sigma,gap,tight=True)
                for name,err in [
                    ('clocked_ode_vs_local',max(np.max(abs(readings(a,lambda x:w@x,F,1)-readings(o,oi,F,1))) for F in FLUXES)),
                    ('ode_refinement',max(np.max(abs(readings(f,fi,F,1)-readings(o,oi,F,1))) for F in FLUXES)),
                    ('ode_output_norm',max(abs(oi(abs(o[i,:,j])**2)-1) for i,j in product(range(2),range(2))))]:
                    checks.append(dict(packet=label,gap=gap,test=name,residual=err,tolerance=2e-7))
        for gap in GAPS:
            a,w=spectral(mean,sigma,gap,identical=True)
            P=readings(a,lambda v:w@v,np.pi/2,1)
            checks.append(dict(packet=label,gap=gap,test='identical_arm_W',residual=abs(2*(P[0,0,0]-P[0,0,1])),tolerance=1e-12))
    exact_A=tuple(map(sp.Integer,(3,3,3)));exact_B=(sp.Rational(5,4),sp.Integer(10),sp.Integer(10))
    def transfer(xs,detuning):return sp.prod((detuning-sp.I*g)/(detuning+sp.I*g) for g in xs)
    # On resonance the two s sectors are conjugates. W=−Im[B_+ A_+*] for Φ=π/2.
    Z=sp.simplify(transfer(exact_B,-2)*sp.conjugate(transfer(exact_A,-2)))
    exact_w=-sp.im(Z)
    m=np.array([route(-2*SPIN,arms)[None,:] for arms in (A,B)])
    reference=readings(m,np.sum,np.pi/2,1)
    residual=abs(float(exact_w)-2*(reference[0,0,0]-reference[0,0,1]))
    checks.append(dict(packet='monochromatic',gap=4.,test='exact_rational_witness',residual=residual,tolerance=1e-12))
    grid={(x['packet'],x['gap'],x['model']):x['witness'] for x in scores}
    predictions=[dict(test='scalar_null',value=max(abs(x['witness']) for x in scores if x['model']=='scalar'),relation='<',threshold=1e-12),
                 dict(test='reference_weak',value=abs(grid['reference',.2,'local']),relation='<',threshold=.01)]
    for packet in PACKETS:predictions.append(dict(test=packet+'_strong',value=abs(grid[packet,4.,'local']),relation='>',threshold=.15))
    for row in predictions:row['passed']=(row['value']>row['threshold'] if row['relation']=='>' else row['value']<row['threshold'])
    save('joint',tables);save('scores',scores);save('single_arm',contrasts);save('checks',checks);save('predictions',predictions)
    Path('exact.txt').write_text(f'Monochromatic matched weak delay = {2*sum(1/g for g in exact_A)} = {2*sum(1/g for g in exact_B)}\nZ = {Z}\nW = {exact_w} = {float(exact_w):.11g}\n')
    assert all(r['residual']<r['tolerance'] for r in checks)
    print('Frozen predictions:',sum(r['passed'] for r in predictions),'of',len(predictions),'passed.')

if __name__=='__main__':main()
