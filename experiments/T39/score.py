"""Controlled circuit and Hamming-count projectors on the full clock and six-bit tape."""
from scipy.linalg import expm
from util import *
def main():
    a=args();ref=load(a.forecast/'forecast.csv');sref=load(a.forecast/'forecast_summary.csv')
    checks=[];obs=[];summ=[];discrimination=[]
    U=expm(-1j*math.atan2(3,4)*np.array([[0.,1.],[1.,0.]]))
    spin=np.kron(U,np.eye(64));turn=[]
    ix=np.arange(128)
    for j in range(6):
        # CNOT before and after the rotation writes XOR(pre,post) to a fresh bit.
        perm=np.where(ix>=64,ix^(1<<j),ix)
        cnot=np.eye(128)[perm]
        turn.append(cnot@spin@cnot)
    for tape in ('clear','random'):
        diag=np.zeros(128);diag[:64]=1/64 if tape=='random' else 0
        if tape=='clear':diag[0]=1
        rho0=np.diag(diag)
        for n,stage in [(k,'forward') for k in (0,2,4,6)]+[(6,'clock_only'),(6,'full_echo')]:
            circuit=np.eye(128,dtype=complex)
            for g in turn[:n]:circuit=g@circuit
            op=circuit
            if stage=='clock_only':op=np.linalg.matrix_power(spin.conj().T,n)@circuit
            if stage=='full_echo':op=circuit.conj().T@circuit
            rho=op@rho0@op.conj().T
            p=np.zeros((2,7))
            for i,prob in enumerate(rho.diagonal().real):
                p[i//64,(i%64).bit_count()]+=prob
            sc=f'{tape}/{stage}/{n}'
            error=0.
            for i in (0,1):
                for k in range(7):
                    f=next(r for r in ref if (r['tape'],r['stage'],int(r['n']),int(r['K']),int(r['spin']))==(tape,stage,n,k,i))
                    error=max(error,abs(p[i,k]-float(f['prob'])))
                    obs.append(dict(tape=tape,n=n,stage=stage,spin=i,K=k,prob=p[i,k]))
            counts=p.sum(axis=0);spins=p.sum(axis=1)
            row=dict(tape=tape,n=n,stage=stage,P_clock0=spins[0],P_empty=counts[0],
                     P_joint0=p[0,0],mean_K=np.dot(counts,np.arange(7)),H_count=entropy(counts),
                     H_clock_bit=entropy(spins),H_joint_readout=entropy(p))
            summ.append(row);f=next(r for r in sref if (r['tape'],r['stage'],int(r['n']))==(tape,stage,n))
            check(checks,sc,'joint_distribution_forecast',error,'<',1e-10)
            check(checks,sc,'summary_forecast',max(abs(v-float(f[k])) for k,v in row.items() if k not in ('tape','n','stage')),'<',1e-10)
            check(checks,sc,'normalization',abs(p.sum()-1),'<',1e-10)
            if tape=='clear' and stage=='forward':
                pcal=float(load(ROOT/'G102_bond_calibration.csv')[0]['transfer'])
                check(checks,sc,'expected_event_estimate',abs(row['mean_K']/pcal-n),'<',1e-10)
            if stage=='full_echo':
                check(checks,sc,'complete_density_restoration',np.linalg.norm(rho-rho0,ord='fro'),'<',1e-10)
            if tape=='clear' and stage=='clock_only':
                check(checks,sc,'incomplete_echo',row['P_joint0'],'<',.8)
    for t in ('clear','random'):
        for reader in ('clock','count'):
            arrs=[]
            for n in (2,6):
                x=np.zeros(2 if reader=='clock' else 7)
                for r in obs:
                    if (r['tape'],r['stage'],r['n'])==(t,'forward',n):
                        x[r['spin'] if reader=='clock' else r['K']]+=r['prob']
                arrs.append(x)
            acc=.5*np.maximum(*arrs).sum()
            discrimination.append(dict(tape=t,reader=reader,n1=2,n2=6,Bayes_accuracy=acc))
            if reader=='count':
                if t=='clear':check(checks,t,'count_discrimination',acc,'>',.65)
                else:check(checks,t,'random_tape_no_count_information',abs(acc-.5),'<',1e-10)
    save(a.out/'observed.csv',obs);save(a.out/'summary.csv',summ);save(a.out/'discrimination.csv',discrimination);done(a.out,checks)
    plt=plot();fig,(ax,bx)=plt.subplots(1,2,figsize=(8,3.4),layout='constrained')
    for axis,t in ((ax,'clear'),(bx,'random')):
        for n in (2,6):
            w=[sum(r['prob'] for r in obs if (r['tape'],r['stage'],r['n'],r['K'])==(t,'forward',n,k)) for k in range(7)]
            axis.plot(range(7),w,'o-',label=f'{n} events')
        axis.set(xlabel='Observed Hamming count',ylabel='Probability',title=t.capitalize()+' memory');axis.legend(frameon=False)
    figure(fig,a.out)
if __name__=='__main__':main()
