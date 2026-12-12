"""Branch-controlled local unitary records. No projection on successful erasure."""
import numpy as np,csv
from mechanics import writer,pi
def circuit(n,offset,skip=False):
    layers=[]
    for layer in range(20):
        phases=[('p',j,.23*np.cos(1.3*j+.17*layer)) for j in range(n)]
        hops=[('h',j,.31+.09*np.sin(.7*j+.2*layer)) for j in range(layer%2,n-1,2)]
        layers.extend(phases+hops)
    if skip:return layers
    return layers+[(kind,j,-t-(offset if kind=='h' else 0.)) for kind,j,t in layers[::-1]]
def orbital(n,offset,skip=False,repeat=1):
    U=np.eye(n,dtype=complex)
    for kind,j,t in circuit(n,offset,skip):
        if kind=='p':U[j]*=np.exp(-1j*t)
        else:
            a,b=U[j].copy(),U[j+1].copy()
            U[j]=np.cos(t)*a-1j*np.sin(t)*b
            U[j+1]=np.cos(t)*b-1j*np.sin(t)*a
    F=np.linalg.matrix_power(U,repeat)
    return np.linalg.det(F[::2,::2])
def full(n,offset,skip=False):
    init=sum(1<<i for i in range(0,n,2))
    state=np.zeros(2**n,complex);state[init]=1.
    for kind,j,t in circuit(n,offset,skip):
        if kind=='p':
            state.reshape(-1,2,1<<j)[:,1]*=np.exp(-1j*t)
        else:
            f=state.reshape(-1,4,1<<j)
            a,b=f[:,1].copy(),f[:,2].copy()
            f[:,1]=np.cos(t)*a-1j*np.sin(t)*b
            f[:,2]=np.cos(t)*b-1j*np.sin(t)*a
    norm=np.vdot(state,state).real
    count=np.bitwise_count(np.arange(len(state),dtype=np.uint32))
    assert max(abs(state[count!=n//2]))<1e-13 and abs(norm-1)<1e-11
    return state,init
def reduce(z,phase):
    # <environment_idle|environment_shot>=z. Order 00,01,10,11.
    G=np.kron([[1,z.conjugate()],[z,1]],np.ones((2,2)))
    amp=np.array([1,1,1,np.exp(-1j*phase)])/2
    return G*np.outer(amp,amp.conj())
def neg(r):
    assert abs(r.trace()-1)<1e-10 and min(np.linalg.eigvalsh(r))>-1e-10
    pt=r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    return -np.minimum(np.linalg.eigvalsh(pt),0).sum()
def audit():
    w,idx=full(8,.03)
    idle=np.zeros_like(w);idle[idx]=1
    joint=np.vstack([idle,idle,w,w*np.exp(-1j*.74)])/2
    err=max(abs(joint@joint.conj().T-reduce(orbital(8,.03),.74)).ravel())
    print('small state explicit trace discrepancy',err);assert err<1e-11
def measure():
    audit()
    cases=[]
    with open('echo.csv','w') as file:
        out=writer(file,'offset skip real imag modulus determinant_error')
        for d,skip in [(0.,False),(.005,False),(.03,False),(.1,False),(0.,True)]:
            state,idx=full(20,d,skip)
            z=state[idx];err=abs(z-orbital(20,d,skip))
            print('echo',d,skip,z,abs(z),err,flush=True)
            out.writerow([d,int(skip),z.real,z.imag,abs(z),err])
            assert err<1e-10
            cases.append(('unreversed' if skip else 'offset'+str(d),z))
    # Equal-energy orthogonal internal labels with a spread of inverse angles.
    # Tracing the unresolved label gives the weighted sum, not the mean modulus.
    for width in [.005,.03,.1]:
        def band(n):
            x,w=np.polynomial.legendre.leggauss(n)
            return sum(p*orbital(20,width*t) for t,p in zip(x,w))/2
        z=band(64);print('band',width,z,abs(z-band(32)))
        cases.append(('band'+str(width),z))
    # The occupied tag is swapped into a fresh, empty label after an ideal echo.
    extra=np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]])
    before=np.array([0,1,0,0]);marked=before@extra@before
    cases.extend([('marked',marked),('dephased',0),('additive',1),('nonmetric',1),('finite',1),('otherOverlap80',.8)])
    clocks=np.genfromtxt('clocks.csv',names=True,delimiter=',')
    c1,c2=clocks[clocks['id']==2]
    hold=(-pi-c1['phase0'])/c1['motion']
    print('additional hold',hold)
    with open('witness.csv','w') as fp:
        out=writer(fp,'model e hold phase visibility negativity purity '+' '.join(t+str(i) for t in ['re','im'] for i in range(16)))
        for row in [c1,c2]:
            for tag,z in cases:
                phase=row['phase0']+row['finite' if tag=='finite' else 'motion']*hold
                if tag=='additive':phase=0.
                rho=reduce(z,phase)
                out.writerow([tag,row['e'],hold,phase,abs(z),neg(rho),np.trace(rho@rho).real,*rho.real.ravel(),*rho.imag.ravel()])
    with open('repeat.csv','w') as fp:
        out=writer(fp,'q e K offset fresh reused fresh_negativity reused_negativity')
        for r in csv.DictReader(open('tuned.csv')):
            if r['status']!='ok':continue
            K=int(r['repeats']);phase=K*float(r['phase'])
            for d in [0.,.005,.03,.1]:
                fresh=orbital(20,d)**K
                reused=orbital(20,d,repeat=K)
                out.writerow([r['q'],r['e'],K,d,abs(fresh),abs(reused),neg(reduce(fresh,phase)),neg(reduce(reused,phase))])
if __name__=='__main__':measure()
