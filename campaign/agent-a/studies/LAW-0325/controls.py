from flow import *
from detectors import moment,joint,state,single
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.stats import sem
def fork():
    # x below both y,z. Positive SJ subspace is one mode.
    W,D=state(np.arange(3),np.array([0,2,1]),0)
    e,U=np.linalg.eigh(1j*D);w=U[:,-1]*np.sqrt(e[-1]);g=.45
    A,q=joint(W,D,g,np.arange(3))
    z=np.arange(8);r=A.sum(1)
    for n in [12,24]:
        a=np.diag(np.sqrt(np.arange(1,n)),1)
        y=np.zeros((8,n),complex);y[0,0]=1
        for j in range(3):
            F=g*(w[j]*a+w[j].conj()*a.T)
            M=expm(-1j*F)
            y=y@((M+M.conj().T)/2).T+y[z^(4>>j)]@((M-M.conj().T)/2).T
        P=abs(y)**2;Q=P.sum(1)
        energy=P@np.arange(n)
        assert max(abs(Q-q))<2e-8
        assert abs(energy.sum()-g*g*np.trace(W))<2e-8
        print('fork levels max probability error counts energy',n,fmt(max(abs(Q-q)),Q@r,energy.sum()))
        if n==24:
            print('scalar energy conditioned on 0,1,2,3 detector clicks',fmt(*[energy[r==j].sum()/Q[r==j].sum() for j in range(4)]))
            print('detector means and covariance',fmt(*(Q@A),Q[3]+Q[7]-(Q@A)[1]*(Q@A)[2]))
    # Single-excitation RWA resonant limit: same mode at 1,2, either swap.
    assert abs(w[1]-w[2])<1e-12 and D[1,2]==0
    field=np.eye(3)[0]
    def swap(i):
        M=np.eye(3,dtype=complex);M[0,0]=M[i,i]=0;M[0,i]=M[i,0]=-1j
        return M
    print('RWA B if A off vs on',fmt(abs((swap(2)@field)[2])**2,abs((swap(2)@swap(1)@field)[2])**2))
def opt():
    for row in np.loadtxt('fields8.dat'):
        c=row[10:17]*row[17:24];R=sum(1/c)
        for d in [.01,1.]:
            l=brentq(lambda l:np.arcsin(l/c).sum()-d,0,min(c))
            prof=np.arcsin(l/c)
            wk=c@(1-np.cos(prof))
            assert wk>=(1-np.cos(d))/R-1e-12 and wk<=d*d/(2*R)+1e-12
            print('angle R inferred work uniform',fmt(d,R,d*d/(2*wk),wk,c.sum()*(1-np.cos(d/len(c)))))
    Q=np.array([[i in v for i in range(1,5)] for v in [(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]],int)
    H=np.diag([2,1.5,3,3,3,1])
    for i,j in [(0,1),(1,2),(1,3),(2,4),(3,4),(4,5)]:H[i,j]=H[j,i]=-1
    x=np.array([1,2,1,1,1,1])/3
    assert np.linalg.norm(H@x)<1e-10 and np.linalg.eigvalsh(H)[0]>-1e-10
    d=2*np.arccos(40/41);p=d*(Q@np.arange(4))
    def work(p):
        y=x*np.exp(1j*p)
        return np.vdot(y,H@y).real
    s=p-d/2*Q[:,1]*Q[:,2];v=p.copy()
    v[2:4]=np.angle(2*np.exp(1j*p[1])+np.exp(1j*p[4]))
    assert abs(work(s)-work(p)+1282/206763)<1e-12
    print('site nearby optimal cost',fmt(work(p),work(s),work(v)))
    # phase current pi/2 and kick pi/3, pointer sign average
    a=pi/3
    print('current work + - average',fmt(-np.cos(pi/2+a),-np.cos(pi/2-a),0))
def perc(n,g):
    rows=[]
    for i in range(n):
        a=0
        for j in np.flatnonzero(g.random(i)<.05):
            a|=rows[j]|(1<<int(j))
        rows.append(a)
    return np.unpackbits(np.frombuffer(b''.join(a.to_bytes((n+7)//8,'little') for a in rows),np.uint8),bitorder='little').reshape(n,-1)[:,:n].T.astype(bool)
def routing():
    def greedy(C,reverse):
        tails=[];ids=[]
        for j in range(len(C)):
            i=next((k for k,t in enumerate(tails) if C[t,j]),len(tails))
            if i==len(tails):tails.append(j)
            else:tails[i]=j
            ids.append(i)
        return np.array(ids),len(tails)
    g=np.random.default_rng(325438)
    for n in (64,256,1024):
        V=[]
        for _ in range(64):
            C=perc(n,g);a,k=greedy(C,0);b,l=greedy(C.T[::-1,::-1],1)
            G=np.c_[a,k+b[::-1]]
            x=g.integers(2,size=k+l)
            y=run(G,x,g.integers(2,size=n))
            z=run(G,x,np.ones(n,int))
            V.append([C.sum()*2/n/(n-1),k+l,np.mean((y==1)|(y==2)),np.mean((z==1)|(z==2))])
        print(n,'percolation comparable wires active deterministic-active',fmt(*np.mean(V,0)))
if __name__=='__main__':fork();opt();routing()
