from common import *
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
RULES=[('string','free_endpoints')]*5
def run(i,rule):
    for c,tension in product(list(schedules()),(.0,.55)):
        t=flight(c,rule=='observe')[0]*.7;N=5;hop=.67
        if rule=='observe':
            # Explicit mobile charge position and four Z2 electric bits. Each
            # hop flips the crossed link; pinned charge is at x=0.
            states=[(j,b) for j in range(N) for b in range(16)]
            row=[];col=[];data=[]
            for v,(j,b) in enumerate(states):
                row.append(v);col.append(v);data.append(tension*b.bit_count())
                for dest in (j-1,j+1):
                    if 0<=dest<N:
                        row.append(dest*16+(b^(1<<min(j,dest))));col.append(v);data.append(-hop)
            ham=coo_matrix((data,(row,col)),shape=(80,80)).tocsr()
            ini=np.zeros(80,complex);ini[0]=1.
            psi=expm_multiply(-1j*t*ham,ini)
            # A sign change of the hopping is a gauge-equivalent staggered
            # pulse, realized here by local alternating phase readout.
            echo=(psi*np.array([(-1)**j for j,b in states]))@psi
            prob=abs(psi)**2;P=prob.reshape(N,16).sum(axis=1);amp=psi[0]
            flux=sum(prob[v]*b.bit_count() for v,(j,b) in enumerate(states))
            leakage=sum(prob[v] for v,(j,b) in enumerate(states) if b!=(1<<j)-1)
        else:
            eff=0. if rule=='free_endpoints' else tension
            eig,V=eigh_tridiagonal(eff*np.arange(N),-hop*np.ones(N-1))
            s=V@(np.exp(-1j*t*eig)*V[0]);P=abs(s)**2;amp=s[0]
            echo=(s*(-1)**np.arange(N))@s
            flux=np.dot(P,np.arange(N));leakage=0.
        vals=[{'return_real':amp.real,'return_imag':amp.imag},{'endpoint_capture':P[-1]},
              {'echo_real':echo.real,'echo_imag':echo.imag},{'string_energy':(0 if rule=='free_endpoints' else tension)*flux,'Gauss_violation':leakage},
              {'rod_mean_separation':np.dot(P,np.arange(N))}][i]
        for k,v in vals.items():yield name(*c,tension),k,v,.01
