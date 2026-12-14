"""Add two material coordinates to the field. Keep all modes in the Gram matrix."""
import field
from field import *
from scipy.linalg import eigh_tridiagonal
saved=field.line
def modes(L,mu,K):
    om,A,W,v=saved(L)
    if mu is None:return (om,A,W,v),None
    mass=np.ones(L+1)/L
    mass[[0,-1]]=mu
    diag=2*L*np.ones(L+1)
    diag[[0,-1]]=L+np.array(K)
    a,Q=eigh_tridiagonal(diag/mass,-L/np.sqrt(mass[1:]*mass[:-1]),lapack_driver='stev')
    assert a.min()>0
    V=Q/np.sqrt(mass[:,None])
    drive=np.pad(v,((0,0),(1,1)))@V
    # Equivalent norm bookkeeping for extra anchor preload.
    widths=np.sqrt(1+1/(np.array(K)*(W**2).mean(axis=1)))
    accounting=W*widths[:,None]
    return (np.sqrt(a),drive,accounting,v),V[[0,-1]]
def run():
    f,put=table('mobile','case L rule neg vacuum common phase field preload variance gain_over_blind')
    g0,w=table('ends','case L tau left_position right_position left_momentum right_momentum left_force right_force left_energy right_energy total_wave')
    env=(.02/128,10,.75,1.)
    setups=[('pinned',None,None)]+[('K'+str(z),(.05,.05),(z,z)) for z in [10,100,1000,10000]]+[('mixed',(.04,.09),(20,70))]
    for L in [512,1024]:
        for label,mu,K in setups:
            modal,end=modes(L,mu,K)
            field.line=lambda n:modal
            p=(1+control(env,1))/2
            out={r:solve(L,env,T,1,r) for r in ['active','plus','minus']}
            out['blind']=tuple(p*x+(1-p)*y for x,y in zip(out['plus'],out['minus']))
            for r in ['active','blind']:
                rho,v=out[r]
                put([label,L,r,neg(rho),v[0],v[1],np.angle(rho[3,1]*rho[0,2]),v[5],v[7],v[3],neg(rho)-neg(out['blind'][0])])
            if end is not None:
                om,J,*_=modal
                ge=geo(*env,0,0);D=ge[1]
                drive=forces(ge,0)@J
                for tau in np.linspace(0,2,129):
                    q=drive*(1-np.cos(om*tau))/om**2
                    p=drive*np.sin(om*tau)/om
                    x=end@q;mom=mu*(end@p);force=mu*(end@(drive*np.cos(om*tau)))*D
                    energy=D*(mom*mom/mu+K*x*x)/2
                    wave=D*np.sum(p*p+(om*q)**2)/2
                    assert abs(wave-D*drive@q)<1e-8 and energy.sum()<wave+1e-10
                    w([label,L,tau,*x,*mom,*force,*energy,wave])
    field.line=saved
    f.close();g0.close()
if __name__=='__main__':run()
