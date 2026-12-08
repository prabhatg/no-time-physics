"""Full signal-reference density matrix and number-conserving measurement circuit."""
from base import *
import numpy as np
def score(out):
    c=config();rr=[r for r in read('T32_source_ledger.csv') if r['case']=='normal']; donor=float(rr[0]['energy_after'])/sum(float(r['energy_after']) for r in rr)
    obs=[];extra=[];results={};contr=[]
    for N in c['sizes']:
        n=N+1;dim=2*n;energies=np.array([int(i>=n)+i%n for i in range(dim)])
        sn=np.arange(dim)//n;rn=np.arange(dim)%n
        U=np.eye(dim)
        for k in range(1,n):
            idx=[k,n+k-1]
            U[np.ix_(idx,idx)]=np.array([[1,1],[1,-1]])/math.sqrt(2)
        extra.append((f'commutes with total energy N{N}',float(np.max(np.abs((energies[:,None]-energies[None,:])*U))),'<=',1e-11))
        opt=np.linalg.eigvalsh((np.eye(n,k=1)+np.eye(n,k=-1))/2)[-1]
        extra.append((f'largest adjacent contrast N{N}',abs(opt-math.cos(math.pi/(n+1))),'<=',1e-11))
        for ref in c['refs']:
            amps=np.sin(math.pi*(np.arange(n)+1)/(N+2)) if ref=='sine' else np.ones(n)
            amps/=np.linalg.norm(amps);ref_dm=np.outer(amps,amps)
            if ref=='mixed':ref_dm=np.diag(np.diag(ref_dm))
            for case,p in zip(c['p_cases'],[.5,donor]):
                for ph in c['phases']:
                    ket=np.array([math.sqrt(p),np.exp(1j*ph*math.pi)*math.sqrt(1-p)])
                    dm=np.kron(np.outer(ket,ket.conj()),ref_dm)
                    twirl=dm*(energies[:,None]==energies[None,:])
                    fin=U@twirl@U.T; raw=(U@dm@U.T).diagonal().real; probs=fin.diagonal().real
                    extra.append((f'total twirl N{N} {ref} {case} {ph}',float(max(abs(raw-probs))),'<=',1e-11))
                    before=twirl.diagonal().real
                    supported=1-probs[0]-probs[-1];bright=probs[1:n].sum()+.5*(probs[0]+probs[-1]);val=probs@energies-before@energies
                    obs+=record(f'{N}_{ref}_{case}_{ph:g}',bright=bright,supported=supported,signal_before=before@sn,signal_after=probs@sn,reference_before=before@rn,reference_after=probs@rn,total_drift=val)
                    results[N,ref,case,ph]=bright
                delta=results[N,ref,case,0]-results[N,ref,case,1];contr.append(dict(N=N,reference=ref,signal=case,contrast=float(delta),universal_reference_bound=float(opt)))
    val=lambda k:results[4,k,'balanced',0.]-results[4,k,'balanced',1.]
    extra.extend([('sine beats threshold',val('sine'),'>=',.85),('uniform threshold',val('uniform'),'<=',.81),('energy-diagonal reference null',abs(val('mixed')),'<=',1e-11)])
    check(out,obs,extra);write(out,'visibility.csv',contr)
    figure(out,'Finite energy reference and interference visibility','All-launch phase contrast, balanced signal',[(f"N={r['N']}, {r['reference']}",r['contrast']) for r in contr if r['signal']=='balanced' and r['N'] in [1,4,8]])
if __name__=='__main__':score(sys.argv[1])
