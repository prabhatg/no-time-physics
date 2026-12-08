"""Schrödinger propagation in excitation and two finite recoil registers, with explicit source labels."""
from base import *
from itertools import product
import numpy as np
from scipy.linalg import expm
def measure(out):
    c=config(); E=c['epsilon'];Ks=c['Ks'];Kr=c['Kr']
    states=list(product(range(3),range(2),range(2)));N=len(states)
    position=np.array([s for s,a,b in states]); sk=np.array([a*Ks for s,a,b in states]); rk=np.array([b*Kr for s,a,b in states])
    internal=np.choose(position,[E,E-Ks,E-Ks-Kr]); recoil=np.array([-a+b+int(s==1) for s,a,b in states])
    bare=np.diag(internal+sk+rk);V=np.zeros((N,N))
    for i,(s,a,b) in enumerate(states):
        if s==0 and a==0:
            j=states.index((1,1,b));V[i,j]=V[j,i]=c['g']
        if s==1 and b==0:
            j=states.index((2,a,1));V[i,j]=V[j,i]=c['h']
    rows=[r for r in read('T32_source_ledger.csv') if r['case']=='normal'];p=float(rows[0]['energy_after'])/sum(float(r['energy_after']) for r in rows)
    q=np.eye(N)[states.index((0,0,0))]
    obs=[];channel=[];diags={};ledger=[]
    for cut in c['cuts_pi']:
        orb=expm(-1j*(bare+V)*(math.pi*cut))@q
        for name in c['phases']:
            spin=np.zeros((2,2),complex);spin[0,0]=math.sqrt(p);spin[1,int(name=='marked')]=math.sqrt(1-p)*({'minus':-1,'quadrature':1j}.get(name,1))
            psi=np.einsum('i,ab->iab',orb,spin)
            probs=(abs(psi)**2).sum(axis=(1,2)); loc=[float(probs[position==s].sum()) for s in range(3)]
            rec=psi[position==2];dm=np.einsum('iar,ibr->ab',rec,rec.conj());plus=np.array([1,1])/math.sqrt(2)
            v=float(np.vdot(orb,V@orb).real)
            val=dict(S=loc[0],M=loc[1],R=loc[2],R0=dm[0,0].real,R1=dm[1,1].real,Re01=dm[0,1].real,Rplus=(plus@dm@plus).real,
                source_kin=probs@sk,receiver_kin=probs@rk,internal_S=probs@(internal*(position==0)),internal_M=probs@(internal*(position==1)),internal_R=probs@(internal*(position==2)),momentum=probs@recoil,interaction=v,total=probs@(internal+sk+rk)+v)
            obs+=record(f'{cut:g}_{name}',**val)
            channel.append(dict(cut_pi=cut,source=name,received=loc[2],p0=float(dm[0,0].real),p1=float(dm[1,1].real),Re01=float(dm[0,1].real),Im01=float(dm[0,1].imag),bright=float(val['Rplus'])))
            diags[cut,name]=val
            mean_source=float(probs@np.array([-a for _,a,_ in states]));mean_receiver=float(probs@np.array([b for _,_,b in states]))
            ledger.append(dict(cut_pi=cut,source=name,p_source=mean_source,p_mediator=loc[1],p_receiver=mean_receiver,
                kinetic_source=val['source_kin'],kinetic_receiver=val['receiver_kin'],internal_source=val['internal_S'],internal_mediator=val['internal_M'],internal_receiver=val['internal_R'],interaction=v,total=val['total']))
    def invert(initial):
        t=math.pi/2
        forward=expm(-1j*(bare+V)*t)@initial
        w1=np.vdot(forward,-2*V@forward).real
        back=expm(-1j*(bare-V)*t)@forward
        return abs(np.vdot(initial,back))**2,w1,np.vdot(back,2*V@back).real
    ret,w1,w2=invert(q);obs+=record('return',source_probability=ret,work_first=w1,work_last=w2)
    trial=(q+np.eye(N)[states.index((1,1,0))])/math.sqrt(2);ret1,w1,w2=invert(trial)
    obs+=record('real_SM',interaction=np.vdot(trial,V@trial).real,total=np.vdot(trial,(V+bare)@trial).real,work_first=w1,work_last=w2,return_fidelity=ret1)
    write(out,'channel.csv',channel);write(out,'ledger.csv',ledger)
    check(out,obs,[('transfer',diags[1,'plus']['R'],'>=',.9),('mobile mediator',diags[.5,'plus']['M'],'>=',.6),('receiver coherent distinction',diags[1,'plus']['Rplus']-diags[1,'marked']['Rplus'],'>=',.3),('return',abs(ret-1),'<=',1e-11)])
    figure(out,'Finite excitation transfer and receiver coherence','All-launch probabilities at a half-cycle',[(k,float(diags[1,k]['Rplus'])) for k in c['phases']])
if __name__=='__main__': measure(sys.argv[1])
