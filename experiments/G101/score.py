"""Independently scatter two labeled factors then measure spatial occupation without their tags."""
from scipy.linalg import expm
from util import *
def main():
    a=args(); ref=load(a.forecast/'forecast.csv'); checks=[]; result=[]
    U=expm(-1j*np.arctan2(3,4)*np.array([[0.,1.],[1.,0.]]))
    for f in ref:
        name,species,mu=f['device'],f['statistics'],float(f['overlap'])
        particle=np.kron(U,np.eye(2))
        if name!='single':
            phi={'double_0':0.,'double_quarter':np.pi/2,'double_half':np.pi}[name]
            particle=particle@np.diag([1,1,np.exp(1j*phi),np.exp(1j*phi)])@particle
        left=np.array([1.,0.,0.,0.])
        right=np.array([0.,0.,mu,math.sqrt(1-mu*mu)])
        sign=1 if species=='boson' else -1
        psi=np.kron(particle,particle)@(np.kron(left,right)+sign*np.kron(right,left))/math.sqrt(2)
        # Position probability obtained by summing over both particles' tag indices.
        pair=(abs(psi.reshape(2,2,2,2))**2).sum(axis=(1,3))
        p20,p11,p02=pair[0,0],pair[0,1]+pair[1,0],pair[1,1]
        row=dict(device=name,statistics=species,overlap=mu,P20=p20,P11=p11,P02=p02,
                 mean0=2*p20+p11,mean1=2*p02+p11)
        result.append(row);scope=f'{name}/{species}/{mu}'
        check(checks,scope,'amplitude_vs_tagged_tensor',max(abs(row[k]-float(f[k])) for k in
              ('P20','P11','P02','mean0','mean1')),'<',1e-11)
        check(checks,scope,'two_particle_normalization',abs(p11+p20+p02-1),'<',1e-12)
        check(checks,scope,'minimum_probability',min(p11,p20,p02),'>',-1e-12)
        check(checks,scope,'single_port_mean',max(abs(row[k]-1) for k in ('mean0','mean1')),'<',1e-11)
        if mu==0:check(checks,scope,'distinguishable_control',abs(p11-float(f['classical_P11'])),'<',1e-11)
        if name=='double_half':check(checks,scope,'silent_geometry',p11,'>',1-1e-11)
    w=[r['P11'] for r in result if r['device']=='single' and r['overlap']==1]
    check(checks,'single/full','exchange_split',abs(w[0]-w[1]),'>',.7)
    save(a.out/'observed.csv',result);done(a.out,checks)
    plt=plot();fig,ax=plt.subplots(figsize=(6,3.5),layout='constrained')
    for species in ('boson','fermion'):
        v=sorted([r for r in result if r['statistics']==species and r['device']=='single'],key=lambda r:r['overlap'])
        ax.plot([r['overlap'] for r in v],[r['P11'] for r in v],marker='o',label=species)
    ax.axhline(float(ref[0]['classical_P11']),color='#666',ls=':',label='independent particles')
    ax.set(xlabel='Tag overlap μ',ylabel='Coincidence probability',ylim=(-.03,1.03));ax.legend(frameon=False)
    figure(fig,a.out)
if __name__=='__main__':main()
