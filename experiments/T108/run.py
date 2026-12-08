import numpy as np
from scipy.linalg import expm
from apparatus import H,MARK,gate,memory,plot,pointer,require,save,specimen


def run():
    rho=specimen()
    home=gate()
    tags=['blank','click']
    rows=[]
    for theta in (0.,.5,1.):
        chi=theta*np.pi
        pulse=pointer(chi)
        marked=pulse@np.kron(rho,memory(0.))@pulse.conj().T
        for delay in (0,8,16):
            evo=expm(-1j*H*delay)
            joint_evo=np.kron(evo,np.eye(2))
            final=joint_evo@marked@joint_evo.conj().T
            branches=[]
            for i in range(2):
                diag=np.sqrt(1-MARK).astype(complex) if i==0 else np.sqrt(MARK)*np.exp(1j*np.array([0.,chi]))
                chain=evo@np.diag(diag)
                branches.append(chain@rho@chain.conj().T)
            comps=final.diagonal().real
            predicted=np.array([[branches[m][f,f].real for m in range(2)] for f in range(2)]).ravel()
            joint={f'{label}_{tag}':comps[2*f+m] for f,label in enumerate(('original','converted')) for m,tag in enumerate(tags)}
            dec=home-sum(comps)
            rows.append(dict(phase_pi=theta,late_delay=delay,nonhome=1-home,home=home,
                marked_click_mass=marked.diagonal().real[1::2].sum(),home_decay_by_late=dec,
                **joint,converted_total=comps[2:].sum(),converted_per_home=comps[2:].sum()/home,
                branch_residual=max(abs(comps-predicted)),budget_residual=abs(sum(comps)+dec+(1-home)-1)))
    refs={r['late_delay']:r['converted_total'] for r in rows if r['phase_pi']==0.}
    for row in rows:
        p=refs[row['late_delay']]
        q=row['converted_total']
        row['ideal_launches_per_arm_vs_phase0_3se']=(9*(p*(1-p)+q*(1-q))/(p-q)**2 if abs(p-q)>1e-15 else '')
    save(rows)
    plot([0,8,16],{f'Phase {th:g}π':[r['converted_per_home'] for r in rows if r['phase_pi']==th]
        for th in (0.,.5,1.)},'Delay following marker pulse (generator units)','Converted survivors per home',
        'Identical click efficiencies permit different late weak signals')
    require(max(max(r['branch_residual'],r['budget_residual']) for r in rows)<1e-11,'branch evolution')
    initial=[r for r in rows if r['late_delay']==0]
    require(max(r['marked_click_mass'] for r in initial)-min(r['marked_click_mass'] for r in initial)<1e-11
        and max(r['converted_total'] for r in initial)-min(r['converted_total'] for r in initial)<1e-11,'identical counts')
    held=[r for r in rows if r['late_delay']==8]
    require(abs(held[0]['converted_per_home']-held[-1]['converted_per_home'])>1e-4,'late phase contrast')


if __name__=='__main__':
    run()
