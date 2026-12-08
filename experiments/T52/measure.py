from base import *
import numpy as np,itertools
from scipy.linalg import expm
from scipy.optimize import brentq

def run(out):
    z=read('G108_bound_calibration.csv'); en={r['material']:float(r['E']) for r in z};d={k:en['free']-en[k] for k in 'AB'};cfg=config()
    b=read('A_bench.csv')[0];a=.5*np.arctan2(-float(b['relative_y']),float(b['remaining'])-float(b['emitted']));gate=expm(-1j*a*np.array([[0,1],[1,0]]))
    obs=[];channels=[];deviations=[];Pplus=np.array([1,1])/np.sqrt(2);Pquad=np.array([1,1j])/np.sqrt(2)
    for mode in cfg['cases']:
        order=mode.split('_')[0]
        for bits in itertools.product([0,1],repeat=len(order)):
            mass=cfg['ground_mass']+d['A']+d['B'];p=0.;t=x=0.;amp=1+0j;w=1;key=order+'_'+''.join(map(str,bits))
            for n,(s,hit) in enumerate(zip(order,bits)):
                energy=math.hypot(mass,p)
                if n:t+=cfg['wait']*energy/mass;x+=cfg['wait']*p/mass
                k0=energy-mass;mnew=mass-d[s]*hit
                e=brentq(lambda k:math.hypot(mnew,p-k)+k-energy,0,2*d[s],xtol=1e-14) if hit else 0.
                p0=p;p-=e;final=math.hypot(p,mnew);k1=final-mnew
                amp*=gate[hit,0];w=abs(amp)**2
                channels.append(dict(branch=key,stage=n,line=s,hit=hit,branch_weight=w,emission_energy=e,source_momentum=p,source_kinetic=k1,source_rest=mnew,launch_t=t,launch_x=x,proper_t=n*cfg['wait'],energy_residual=final+e-energy,momentum_residual=p+e-p0))
                obs+=record(key+f':{n}',emitted=e,source_p=p,rest_mass=mnew,source_kinetic=k1,kinetic_increment=k1-k0,debit=mass-mnew,t=t,x=x,weight=w)
                deviations.extend([abs(final+e-energy),abs(p+e-p0)]);mass=mnew
            for tag,phase in cfg['phases'].items():
                psi=np.array([1,np.exp(1j*phase)])/np.sqrt(2);rho=np.outer(psi,psi.conj())
                if tag=='marked':rho=np.diag(np.diag(rho))
                obs+=record(key+':'+tag,xplus=float(np.vdot(Pplus,rho@Pplus).real)*w*sum(bits),yplus=float(np.vdot(Pquad,rho@Pquad).real)*w*sum(bits))
    get=lambda branch,n:next(r for r in channels if r['branch']==branch and r['stage']==n)
    both=get('AB_11',1);miss=get('AB_01',1)
    analyzer=lambda tag:next(r['value'] for r in obs if r['case']=='AB_11:'+tag and r['observable']=='xplus')/(2*both['branch_weight'])
    check(out,obs,[('energy and momentum closure',max(deviations),'<=',2e-10),('two photons on one launch',both['branch_weight'],'>=',.1),('first emission changes B energy',abs(both['emission_energy']-miss['emission_energy']),'>=',.05),('plus vs marked conditional contrast',abs(analyzer('plus')-analyzer('marked')),'>=',.4)])
    write(out,'emissions.csv',channels)
    figure(out,'Two photons powered by one source','Energy per emitted packet (E0)',[(r['branch']+' / '+r['line'],r['emission_energy']) for r in channels if r['hit'] and r['branch'] in ('AB_11','BA_11','AB_01')])
if __name__=='__main__':run(sys.argv[1])
