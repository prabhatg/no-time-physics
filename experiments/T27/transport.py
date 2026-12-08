"""Right-to-left transfer recurrence and operational two-detector statistics."""
import numpy as np
from common import quad,mask
from lattice import fields


def backward(c,k,offset=0.):
    n=len(c.potential); z=np.exp(1j*k); energy=-2*np.cos(k)
    nxt=z.copy();present=np.ones(len(k),complex)
    amplitudes=np.empty((len(k),n),complex)
    potentials=np.array(c.potential)+offset*mask(c)
    for j in reversed(range(n)):
        amplitudes[:,j]=present
        previous=(potentials[j]-energy)*present-nxt
        nxt,present=present,previous
    # nxt is now ψ at first physical site and present at its left lead neighbor.
    incident=(z*nxt-present)/(z-1/z)
    return nxt/incident-1,1/incident,amplitudes/incident[:,None]


def rates(c,n,s,gamma,eta,baseline):
    k,w=quad(c,n);v=2*np.sin(k)
    spin_dial=s/gamma;cap_dial=s/eta
    gs=(2/3)*spin_dial;gc=(5/4)*cap_dial
    offsets=[0.,gs/2,-gs/2,-1j*gc/2]
    solutions=[];worst=0.
    for offset in offsets:
        sol=backward(c,k,offset);check=fields(c,k,offset)
        worst=max(worst,*[np.max(abs(x-y)) for x,y in zip(sol,check)])
        solutions.append(sol)
    base,plus,minus,cap=solutions
    out=dict(spin_dial=spin_dial,capture_dial=cap_dial)
    for port,pos in [('T',1),('R',0)]:
        p,m=plus[pos],minus[pos]
        N=w@(p*m.conj());P=w@((abs(p)**2+abs(m)**2)/2)
        P0=w@(abs(base[pos])**2); Pc=w@(abs(cap[pos])**2)
        hspin=-N.imag/s;hcap=(P0-Pc)/s
        out.update({f'P0_{port}':P0,f'Pspin_{port}':P,f'N_{port}_re':N.real,f'N_{port}_im':N.imag,
                    f'Pcap_{port}':Pc,f'spin_raw_{port}':hspin,f'loss_raw_{port}':hcap,
                    f'spin_shift_{port}':P-P0,f'loss_{port}':P0-Pc,
                    f'spin_cond_{port}':hspin/P if float(baseline['P'+port])>1e-6 else '',
                    f'loss_cond_{port}':hcap/P0 if float(baseline['P'+port])>1e-6 else ''})
    capture=gc*(w@(np.sum(abs(cap[2])**2*mask(c),axis=1)/v))
    out.update(capture=capture,spin_pooled=out['spin_raw_T']+out['spin_raw_R'],jump_pooled=capture/s,
               norm_spin=abs(out['Pspin_T']+out['Pspin_R']-1),
               norm_capture=abs(out['Pcap_T']+out['Pcap_R']+capture-1),
               signed_loss_identity=abs(out['loss_T']+out['loss_R']-capture),max_solver_error=worst)
    return out
