import math
import numpy as np
from apparatus import H,gate,memory,plot,pointer,require,save,specimen


def info(joint):
    prod=np.outer(joint.sum(axis=1),joint.sum(axis=0));valid=joint>0
    return np.sum(joint[valid]*np.log(joint[valid]/prod[valid]))


def run():
    un=specimen()
    surviving=np.trace(un).real
    rho=un/surviving
    weak=(H+H.conj().T)/2
    gap=np.diag([0.,1.])
    obs=np.kron(weak,np.eye(2))+np.kron(np.eye(2),gap)
    rows=[]
    for beta in (0.,1.,2.,4.):
        q=1/(1+math.exp(beta))
        mem=memory(q)
        for th in (0.,1.):
            pulse=pointer(th*np.pi)
            pre=np.kron(rho,mem)
            joint=pulse@pre@pulse.conj().T
            # Swapping a fresh thermal cell with the pointer, path AXB -> ABX.
            composite=np.kron(joint,mem).reshape(2,2,2,2,2,2)
            post=composite.transpose(0,2,1,3,5,4).reshape(8,8)
            diag=post.diagonal().real.reshape(2,2,2)
            heat=diag[:,:,1].sum()-q
            blank=diag[:,1,:].sum()
            weak_after=np.trace(joint.reshape(2,2,2,2),axis1=1,axis2=3)
            dweak=np.trace(weak@(weak_after-rho)).real
            work=np.trace(obs@(joint-pre)).real
            # Independent overlap of conditional memory rotations and analytic populations.
            u0,u1=pulse[:2,:2],pulse[2:,2:]
            coherence_multiplier=np.trace(u0@mem@u1.conj().T)
            wanted=rho.copy()
            wanted[0,1]*=coherence_multiplier
            wanted[1,0]=wanted[0,1].conjugate()
            pmark=np.dot(rho.diagonal().real,q+(1-2*q)*np.array([.7,.3]))
            refwork=pmark-q+np.trace(weak@(wanted-rho)).real
            rows.append(dict(beta_gap=beta,phase_pi=th,home=gate(),surviving_home=surviving,
                input_pointer_q=q,reset_pointer_q=blank,heat_per_selected=heat,
                weak_energy_change=dweak,work_per_selected=work,energy_into_bath_per_launch=heat*surviving,
                drive_work_per_launch=work*surviving,joint_flavour_mark_info_nats=info(joint.diagonal().real.reshape(2,2)),
                reduced_work_error=abs(work-refwork),first_law_error=abs(work-heat-dweak),reset_error=abs(blank-q)))
    save(rows)
    plot([0,1,2,4],{f'Drive phase {th:g}π':[r['work_per_selected'] for r in rows if r['phase_pi']==th]
        for th in (0.,1.)}|{'Reservoir heat':[r['heat_per_selected'] for r in rows if r['phase_pi']==0]},
        'Inverse temperature × pointer gap','Energy per surviving home event (gap units)',
        'A common reset heat can conceal a difference in drive work')
    require(max(max(r['reduced_work_error'],r['first_law_error'],r['reset_error']) for r in rows)<1e-11,'joint reset and ledger')
    held=[r for r in rows if r['beta_gap']==2]
    require(abs(held[0]['heat_per_selected']-held[1]['heat_per_selected'])<1e-11 and
        abs(held[0]['work_per_selected']-held[1]['work_per_selected'])>1e-4,'equal heat different work')
    require(max(abs(r['heat_per_selected']) for r in rows if r['beta_gap']==0)<1e-11,'thermal dark control')


if __name__=='__main__':
    run()
