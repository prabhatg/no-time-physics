from base import *
import numpy as np
from scipy.optimize import brentq
from fractions import Fraction
def run(out):
    cfg=config(); led=read('T52_emissions.csv'); bench=read('G101_calibration.csv')[0]; c,s=map(float,(bench['cos'],bench['sin']));mix=np.array([[c,-s],[s,c]]);obs=[];stamps=[];balances=[];misses=[];tails=[];bins=[]
    kr=float(Fraction(read('G113_wire.csv')[0]['K']))
    for mode,(m,_,hold) in cfg['devices'].items():
        K=1 if mode=='rest' else kr; speed=(K*K-1)/(K*K+1)
        for branch in sorted(set(r['branch'] for r in led)):
            src=[r for r in led if r['branch']==branch];weight=float(src[-1]['branch_weight']);P=m*speed/math.sqrt(1-speed**2);t0=0.;x0=cfg['initial_x'];mtau=0.;prev=None
            misses.append(dict(mode=mode,branch=branch,weight=weight,photons=sum(int(r['hit']) for r in src)))
            for r in src:
                if not int(r['hit']):continue
                e=float(r['emission_energy']);te=float(r['launch_t']);xe=float(r['launch_x']);E=math.hypot(m,P);vel=P/E
                meeting=brentq(lambda t:xe+(t-te)-(x0+vel*(t-t0)),max(t0,te),500)
                xm=x0+vel*(meeting-t0);mtau+=(meeting-t0)*m/E
                excited=math.sqrt((E+e)**2-(P+e)**2);t0=meeting+(E+e)/excited*hold;x0=xm+(P+e)/excited*hold
                f=brentq(lambda f:math.hypot(m,P+e+f)+f-E-e,0,2*e+1,xtol=1e-14)
                p0=P;P+=e+f;balances.append(abs(math.hypot(m,P)+f-E-e));arrival=t0+x0
                ray=np.array([1.,0.]);arms=mix@ray;arm=np.diag([1,np.exp(1j*f)])@arms
                q=abs((mix.T@arm)[0])**2;surv=1.;lat=0.
                for j in range(256):
                    prob=surv*q; latency=1+j*cfg['memory_period'];lat+=prob*latency;surv*=1-q
                    if branch=='AB_11' and j<12:bins.append(dict(mode=mode,stage=r['stage'],trial=j+1,delay=latency,click_probability=prob,remaining=surv))
                tails.append(surv);pure=np.array([1,np.exp(1j*f)])/math.sqrt(2)
                px=abs(np.vdot(np.array([1,1])/math.sqrt(2),pure))**2;py=abs(np.vdot(np.array([1,1j])/math.sqrt(2),pure))**2
                key=mode+':'+branch+':'+r['stage'];obs+=record(key,echo=arrival,returned_energy=f,mirror_recv=mtau,mirror_send=mtau+hold,mirror_p=P,latency=lat,click_mean=arrival+lat,xplus=px,yplus=py)
                stamps.append(dict(mode=mode,branch=branch,weight=weight,stage=r['stage'],line=r['line'],incident_E=e,return_E=f,emitter_t=te,emitter_x=xe,mirror_t=meeting,mirror_x=xm,mirror_proper_in=mtau,mirror_proper_out=mtau+hold,excited_mass=excited,mirror_p_before=p0,mirror_p_after=P,mirror_K_after=math.hypot(m,P)-m,return_t=arrival,mean_latency=lat,mean_click=arrival+lat,click_energy=f,mount_impulse=-f))
                if prev:obs+=record(key+':gap',source_proper=float(r['proper_t'])-prev[0],launch_null=te-xe-prev[1],return_gap=arrival-prev[2],click_gap=arrival+lat-prev[3])
                prev=float(r['proper_t']),te-xe,arrival,arrival+lat;mtau+=hold
    get=lambda mode,line:next(r for r in stamps if r['mode']==mode and r['branch']=='AB_11' and r['line']==line)
    aa,bb=get('coast','A'),get('coast','B')
    # Rival keeps the initial mirror momentum for both impacts, with B's actual incident energy.
    U=6*kr;V=6/kr;freshB=bb['incident_E']*V/(U+2*bb['incident_E'])
    polar=[]
    plus=np.outer([1.,1.],[1.,1.])/2
    marked=np.eye(2)/2
    for row in stamps:
        for name,rho in [('plus',plus),('marked',marked)]:
            # Independent polarization density and polarization-blind counter POVM.
            polar.append(dict(mode=row['mode'],branch=row['branch'],stage=row['stage'],polarization=name,
                              weighed_counter=float(row['weight']*np.trace(rho)),energy=float(row['return_E']*np.trace(rho)),
                              arrival=float(row['return_t']*np.trace(rho)),conditional_xplus=float(np.trace(plus@rho))))
    write(out,'polarization.csv',polar)
    check(out,obs,[('energy ledger',max(balances),'<=',2e-10),('missing filter tail',max(tails),'<=',1e-12),('finite mirror mass',abs(aa['return_E']-get('heavy','A')['return_E']),'>=',.02),('mirror reused',abs(freshB-bb['return_E']),'>=',.02),('single delay rival',abs(aa['mean_latency']-bb['mean_latency']),'>=',1e-4)])
    write(out,'stamps.csv',stamps);write(out,'branch_yields.csv',misses);write(out,'filter_bins.csv',bins)
    figure(out,'Source-paid packets after a finite mirror','Returned carrier energy (E0)',[(m+' '+l,get(m,l)['return_E']) for m in ('coast','heavy','rest') for l in 'AB'])
if __name__=='__main__':run(sys.argv[1])
