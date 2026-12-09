from common import *
from scipy.linalg import expm
RULES=[('full_work','mean_only'),('full_work','commuting'),('full_work','mean_only'),
       ('full_work','commuting'),('full_work','commuting')]
def run(i,rule):
    for beta,gap,axis in product((.55,1.7),(.72,1.5),(0.,1.18)):
        initial_gap=1.;w0=np.array([0.,1.]);wf=np.array([0.,gap])
        p=np.exp(-beta*w0);p/=p.sum()
        U=np.array([[math.cos(axis/2),-math.sin(axis/2)],[math.sin(axis/2),math.cos(axis/2)]])
        if rule=='observe':
            # Conditional projective energy measurements, exact Born traces.
            rho=np.diag(p);P=np.eye(2)
            joint=np.array([[np.trace(np.outer(U[:,n],U[:,n])@np.diag(P[m])@rho@np.diag(P[m])).real for n in range(2)] for m in range(2)])
        else:joint=p[:,None]*(np.eye(2) if rule=='commuting' else U**2)
        W=wf[None,:]-w0[:,None];avg=(joint*W).sum()
        phi=(joint*np.exp(1.2j*W)).sum()
        if rule=='mean_only':phi=np.exp(1.2j*avg)
        J=np.exp(-beta*avg) if rule=='mean_only' else (joint*np.exp(-beta*W)).sum()
        Pf=joint.sum(axis=0)
        vals=[{'characteristic_real':phi.real,'characteristic_imag':phi.imag},
              {'negative_work_probability':joint[W<0].sum()},
              {'Jarzynski_factor':J},{'mean_work':avg},
              {'relaxation_heat_to_bath':gap*(Pf[1]-1/(1+math.exp(beta*gap)))}][i]
        yield from yield_values(name(beta,gap,axis),vals)
