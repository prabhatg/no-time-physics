from base import *
import numpy as np
def run(out):
    cfg=config(); bench=read('T52_A_bench.csv')[0];emit=float(bench['emitted']); cs=math.sqrt(1-emit);sn=-float(bench['relative_y'])/(2*cs)
    event=next(r for r in read('T52_emissions.csv') if r['branch']=='AB_11');ground=next(r for r in read('T52_emissions.csv') if r['branch']=='AB_00')
    mass=float(event['source_rest']);mass0=float(ground['source_rest']);momentum=float(event['source_momentum']);k0=math.hypot(mass,momentum)-mass
    e=abs(momentum);rows=[];raw=[];bins=[];balance=[];traces=[];survivals={}
    for r in cfg['returns']:
        for j,phase in enumerate(cfg['phases']):
            for state in cfg['states']:
                nmax=max(cfg['contacts']);size=2+nmax;rho=np.zeros((size,size),complex);rho[0,0]=1.
                contact=np.eye(size,dtype=complex)
                contact[:2,:2]=[[cs,-1j*sn],[-1j*sn,cs]];freshrates=np.array([1.])
                for n in range(1,nmax+1):
                    idx=1+n;t=math.sqrt(1-r*r); step=np.eye(size,dtype=complex)
                    step[1,1]=r;step[idx,idx]=r;step[1,idx]=-t;step[idx,1]=t
                    phasegate=np.eye(size,dtype=complex);phasegate[1,1]=np.exp(1j*phase)
                    U=phasegate@step@contact;rho=U@rho@U.conj().T
                    if state=='scrambled':
                        randomgate=np.eye(size);randomgate[1,1]=-1
                        rho=(rho+randomgate@rho@randomgate)/2
                    probs=np.real(np.diag(rho));traces.append(abs(sum(probs)-1))
                    src,mem=probs[:2];esc=sum(probs[2:]);last=probs[idx]
                    # Escape number diagonal is 0 or 1 in this number-conserving single-excitation basis.
                    ns=np.r_[[0,0],np.ones(nmax)]
                    double=float(probs@(ns*(ns-1))/2)
                    freshrates=np.convolve(freshrates,[1-emit*t*t,emit*t*t])
                    fresh=sum(freshrates[2:]);photon=(mem+esc)*e;kin=(mem+esc)*k0
                    balance.append(abs(photon+kin-(1-src)*(mass0-mass)))
                    if n in cfg['contacts']:
                        key=f'{r}/{j}/{state}/{n}'
                        rows+=record(key,source=src,stored=mem,total_escape=esc,last_bin=last,double_count=double,fresh_multiple=fresh,photon_energy=photon,kinetic_deposit=kin)
                        raw.append(dict(return_amplitude=r,phase=phase,coherence=state,contacts=n,source=src,stored=mem,escaped=esc,
                                        source_field_coherence_real=rho[0,1].real,source_field_coherence_imag=rho[0,1].imag,energy_in_packet=photon,
                                        source_kinetic=kin,internal_rest_release=(1-src)*(mass0-mass),double_clicks=double,
                                        fresh_multiple=fresh,fresh_prepared_sources=n))
                        bins.extend(dict(mode=key,bin=i+1,probability=probs[2+i]) for i in range(n))
                        survivals[r,j,state,n]=src
    S=survivals
    check(out,rows,[('trace',max(traces),'<=',1e-12),('energy balance imported rounded source masses',max(balance),'<=',2e-10),
                    ('two-contact phase sensitivity',abs(S[1,0,'coherent',2]-S[1,2,'coherent',2]),'>=',.9),
                    ('scrambling removes phase',abs(S[1,0,'scrambled',2]-S[1,2,'scrambled',2]),'<=',1e-12),
                    ('fully fresh two-contact multiple count',next(q['fresh_multiple'] for q in raw if q['return_amplitude']==0 and q['contacts']==2),'>=',.12)])
    write(out,'memory.csv',raw);write(out,'escape_bins.csv',bins)
    figure(out,'Two contacts with a single source and a fully returned packet','Residual source excitation probability',[(label+' '+s,S[1,j,s,2]) for j,label in [(0,'phase 0'),(1,'phase pi/2'),(2,'phase pi')] for s in cfg['states']])
if __name__=='__main__':run(sys.argv[1])
