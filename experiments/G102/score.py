"""Full six-spin density and partial-trace energy/correlation ledger."""
from scipy.linalg import expm
from util import *
def main():
    a=args();ref=load(a.forecast/'forecast.csv');rows=[];checks=[]
    h=np.zeros((4,4));h[1,2]=h[2,1]=1
    gate=expm(-1j*np.arctan2(3,4)*h)
    # Independent separate-bond thermometer: read right-site energy after a physical pair gate.
    calibration=load(a.forecast/'bond_calibration.csv')[0]
    sample=np.diag(np.kron([.6,.4],[.8,.2]))
    after=gate@sample@gate.conj().T
    right_read=after[1,1].real+after[3,3].real
    check(checks,'calibration','one_bond_transfer_recovery',
          abs((right_read-.2)/(.4-.2)-float(calibration['transfer'])),'<',1e-10)
    Eop=np.array([[int(c) for c in f'{j:06b}'] for j in range(64)])
    unit=[]
    for parity in (0,1):
        u=np.eye(64,dtype=complex)
        for j in range(parity,5,2):
            u=np.kron(np.kron(np.eye(2**j),gate),np.eye(2**(4-j)))@u
        unit.append(u)
    for case,init in [('gradient',[.4]*3+[.2]*3),('reversed',[.2]*3+[.4]*3),('equilibrium',[.4]*6)]:
        diag=np.array([1.])
        for p in init:diag=np.kron(diag,[1-p,p])
        rho=np.diag(diag).astype(complex);right0=sum(init[3:]);old=right0;S0=entropy(diag)
        for n in range(17):
            f=next(r for r in ref if r['prep']==case and int(r['n'])==n)
            pops=rho.diagonal().real@Eop
            rblock=rho.reshape(8,8,8,8)
            left=np.trace(rblock,axis1=1,axis2=3);right=np.trace(rblock,axis1=0,axis2=2)
            SL,SR,St=(entropy(np.linalg.eigvalsh(mat)) for mat in (left,right,rho))
            amt=sum(pops[3:])
            row=dict(prep=case,n=n,**{f'p{i}':v for i,v in enumerate(pops)},E=sum(pops),
                     Q_right=amt-right0,cut_current=amt-old,S_left=SL,S_right=SR,S_full=St,I=SL+SR-St)
            if n==0:row['cut_current']=0.
            old=amt;rows.append(row);scope=f'{case}/{n}'
            check(checks,scope,'gaussian_vs_full_spin',max(abs(v-float(f[k])) for k,v in row.items()
                  if k not in ('prep','n')),'<',1e-10)
            check(checks,scope,'total_energy_drift',abs(row['E']-sum(init)),'<',1e-10)
            check(checks,scope,'global_entropy_drift',abs(St-S0),'<',1e-10)
            if case=='equilibrium': check(checks,scope,'no_flux_or_correlation',max(abs(row[k]) for k in ('Q_right','I','cut_current')),'<',1e-10)
            if n==16:
                check(checks,scope,'echo_restores_state',np.linalg.norm(rho-np.diag(diag),ord='fro'),'<',1e-10)
                check(checks,scope,'echo_removes_correlations',abs(row['I']),'<',1e-10)
            if n<16:
                u=unit[n%2] if n<8 else unit[(15-n)%2].conj().T
                rho=u@rho@u.conj().T
    w={r['prep']:r for r in rows if r['n']==8}
    check(checks,'gradient/8','forward_heat_into_right',w['gradient']['Q_right'],'>',.01)
    check(checks,'gradient/8','signed_gradient_reversal',abs(w['gradient']['Q_right']+w['reversed']['Q_right']),'<',1e-10)
    check(checks,'gradient/8','mutual_information',w['gradient']['I'],'>',.001)
    end=next(r for r in ref if r['prep']=='gradient' and int(r['n'])==16)
    check(checks,'echo','classical_mixer_miss',max(abs(float(end['mix'+str(i)])-float(end['p'+str(i)])) for i in range(6)),'>',.01)
    save(a.out/'observed.csv',rows);done(a.out,checks)
    plt=plot();fig,(ax,bx)=plt.subplots(1,2,figsize=(8,3.4),layout='constrained')
    for case in ('gradient','reversed','equilibrium'):
        w=[r for r in rows if r['prep']==case]
        ax.plot(range(17),[r['Q_right'] for r in w],label=case)
        bx.plot(range(17),[r['I'] for r in w],label=case)
    for axis,y in ((ax,'Energy into right half (Δ)'),(bx,'Mutual information (nats)')):
        axis.axvline(8,ls=':',color='gray');axis.set(xlabel='Forward and reverse layers',ylabel=y);axis.legend(frameon=False,fontsize=8)
    figure(fig,a.out)
if __name__=='__main__':main()
