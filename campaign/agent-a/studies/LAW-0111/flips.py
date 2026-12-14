"""Three-mode projected dynamics, all four clock values, direct Fock-space propagation."""
from model import *
from scipy.sparse import kron,diags,eye,csr_matrix
from scipy.sparse.linalg import expm_multiply
def trial(cut,hold,zero=False):
    (om,J,_,_),_=line_data(512);om=om[:3];J=J[:,:3]
    rail,t=device(hold=hold)
    F=[np.array([[r[4],-r[5]*(not zero)],[-r[5]*(not zero),-r[4]]]) for r in rail]
    spins=[np.kron(F[0],np.eye(2)),np.kron(np.eye(2),F[1])]
    a=diags(np.sqrt(np.arange(1,cut)),1,shape=(cut,cut))
    N=np.arange(cut)
    K=diags((NA*gap[0]*x+NB*gap[1]*y)/h)
    H=kron(K,eye(cut**3),format='csr')
    for j in range(3):
        lift=lambda q:kron(kron(eye(cut**j),q),eye(cut**(2-j)))
        B=sum(f*n*s*dj for f,n,s,dj in zip(bare,[NA,NB],spins,J[:,j]))
        H+=kron(eye(4),lift(diags(om[j]*D0*N)),format='csr')
        H-=kron(csr_matrix(B),lift(a+a.T),format='csr')/sqrt(2*h*om[j])
    psi=np.zeros(H.shape[0]);psi[0]=1.
    y0=expm_multiply(-1j*T*H,psi).reshape(4,-1)
    prior=np.array([NA,NB])*bare*rail[:,4]@J/(D0*np.sqrt(2*h*om**3))
    z=om*D0*T
    amp=np.exp((prior**2)@(1j*(z-np.sin(z))-(1-np.cos(z))))
    return [cut,int(hold),int(zero),len(psi),abs(np.linalg.norm(y0)-1),np.sum(abs(y0[1:])**2),abs(y0[0,0]-amp)]
if __name__=='__main__':
    f,w=table('flips','cut biasOnly diagonal dimension normError flip vacuumAmplitudeDiff')
    for n in (5,8,11):
        for hold,zero in [(False,True),(False,False),(True,False)]:
            r=trial(n,hold,zero)
            print(*r,flush=True);w(r)
    f.close()
