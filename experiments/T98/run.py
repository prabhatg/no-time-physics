import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from counter import CFG,GATE,distribution,generator,plot,rates,require,save


def compare(n,d,s):
    mix=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2.)
    eig=np.array([-.5j/CFG['tau_short_s'],CFG['delta_m_over_hbar_s']-.5j/CFG['tau_long_s']])*CFG['unit_s']
    h=mix@np.diag(eig)@mix.T
    # All superoperators use column-vectorized two-state density matrices.
    op=-1j*(np.kron(np.eye(2),h)-np.kron(h.conj(),np.eye(2)))
    monitor=np.diag([1.,s,s,1.])
    mat=np.zeros((4*(n+1),4*(n+1)),dtype=complex)
    for x in range(n):
        up,down=rates(x)
        sl=slice(4*x,4*x+4)
        mat[sl,sl]=op-(up+down)*np.eye(4)
        mat[4*x+4:4*x+8,sl]=up*monitor
        if x:
            mat[4*x-4:4*x,sl]=down*monitor
    state=np.zeros(4*(n+1),complex)
    state[0]=1
    observed=(expm(d*mat)@state)[-4:]
    # Independently propagate density blocks as ordinary 2x2 matrices.
    def derivative(t, vec):
        rho=vec.reshape(n+1,2,2)
        change=np.zeros_like(rho)
        for x in range(n):
            up,down=rates(x)
            v=rho[x]
            change[x]+=-1j*(h@v-v@h.conj().T)-(up+down)*v
            moved=v.copy()
            moved[0,1]*=s
            moved[1,0]*=s
            change[x+1]+=up*moved
            if x:
                change[x-1]+=down*moved
        return change.reshape(-1)
    alt=solve_ivp(derivative,(0.,d),state,atol=1e-13,rtol=2e-12,method='DOP853').y[:,-1].reshape(n+1,2,2)[-1]
    done=distribution(n,d)[-1]
    orig,conv=observed[0].real,observed[3].real
    residual=max(abs(alt.ravel(order='F')-observed))
    # In the passive case flavour and the clock are independent up to capture.
    passive_residual=0.
    if s==1.:
        transient=generator(n)[:n,:n]
        def converted_flux(t):
            amps=np.exp(-1j*eig*t)
            first=rates(n-1)[0]*expm(transient*t)[-1,0]
            return first*abs((amps[0]-amps[1])/2)**2
        passive_residual=abs(conv-quad(converted_flux,0,d,epsabs=1e-13)[0])
    budget=[1-GATE,GATE*(1-done),GATE*(done-orig-conv),GATE*orig,GATE*conv]
    return dict(n=n,deadline=d,overlap=s,mechanical_miss=budget[0],no_trigger_by_deadline=budget[1],
        triggered_decayed=budget[2],triggered_original=budget[3],triggered_converted=budget[4],
        completion_per_counter=done,conditional_converted=conv/done,independent_ode_residual=residual,
        passive_integral_residual=passive_residual if s==1 else '',budget_error=abs(sum(budget)-1))


def run():
    rows=[compare(n,d,s) for n in (1,4) for d in (8,16,32) for s in (1.,.8,0.)]
    save(rows)
    sel=[r for r in rows if r['n']==4]
    plot([8,16,32],{f'Overlap {s:g}':[r['triggered_converted'] for r in sel if r['overlap']==s] for s in (1.,.8,0.)},
         'Deadline (inverse attempt rate)','Converted, surviving triggers per launch','Collision monitoring changes the weak-flavour reading')
    require(max(max(r['independent_ode_residual'],r['budget_error'],r['passive_integral_residual'] or 0.) for r in rows)<1e-10,'independent weak dynamics')
    h=[r for r in sel if r['deadline']==16]
    require(h[0]['triggered_converted']-h[1]['triggered_converted']>1e-5,'monitoring contrast')


if __name__=='__main__':
    run()
