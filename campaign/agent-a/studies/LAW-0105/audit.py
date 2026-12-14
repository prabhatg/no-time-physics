"""Check the small plaquette by explicit sparse matrices and a different time integrator."""
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from rotor import build
import csv
def check():
    ds,O,terms=build(1,1)
    def embed(Q):
        A=sp.eye(1)
        for i,d in enumerate(ds):
            B=Q.get(i,np.eye(d))
            A=sp.kron(A,O[B] if isinstance(B,str) else B,format='csr')
        return A
    Q={a:sum( embed({i:O[a+'0']+O[a+'1']}) for i in range(4)) for a in 'zpm'}
    def norm(A):return abs(A).max()
    def comm(A,B):return A@B-B@A
    print('charge algebra',norm(comm(Q['p'],Q['m'])-Q['z']))
    # Direct construction from total generators, no pair expansion from the propagation code.
    end=[(0,1),(2,3),(0,2),(1,3)]
    D=0
    for v in range(4):
        z,p,m=[sum(embed({i:a+str(e.index(v))}) for i,e in enumerate(end) if v in e) for a in 'zpm']
        D+=.001*(22+v)*(1+.1*(v//2))*(z@z+2*(p@m+m@p))
    H=0;V=0
    for name,w,x,ops,k in terms:
        A=sum(r*embed(q) for r,q in ops)
        H+=w*A
        if name.startswith(('mass','pair')):V+=w*A
        if name=='loop0':W=A
    print('vertex, hermiticity, global charge commutators',norm(D-V),norm(H-H.T),*[norm(comm(H,q)) for q in Q.values()])
    assert max(norm(D-V),norm(H-H.T),*[norm(comm(H,q)) for q in Q.values()])<1.e-10
    H=H-V+D
    # Verify each local flux generator commutes with the bare plaquette.
    for v in range(4):
        for k in 'zpm':
            J=sum(embed({i:k+str(e.index(v))}) for i,e in enumerate(end) if v in e)
            assert norm(comm(J,W))<1e-12
    a=np.zeros(H.shape[0]);a[[0,4,8,12]]=.5
    T=embed({2:'T'})
    state=(a+1j*(T@a))/np.sqrt(2)
    assert max(np.linalg.norm(q@state) for q in Q.values())<1e-12
    b=np.zeros_like(a)
    # Link factor 2 is the upper horizontal. Use the m_left=-1/2,m_right=+1/2 state.
    b[2*5*16+np.array([0,4,8,12])]=.5
    oriented=(a+1j*b)/np.sqrt(2)
    sensor=np.zeros((5,5),complex)
    sensor[2,0]=sensor[0,2]=1
    probe=embed({2:sensor})
    X=embed({4:'X'})
    out=[]
    for source in [state,oriented]:
        time=np.linspace(0,5,21)
        obs=[]
        for w in [0,.13]:
            y=expm_multiply(-1j*(H+w*Q['z']),source,start=0,stop=5,num=21)
            def read(B):return np.real(np.sum(y.conj()*(B@y.T).T,axis=1))
            obs.append(np.stack([read(X),read(embed({5:'X'})),read(embed({1:'C'})),read(W),read(probe)],1))
            assert max(abs(np.sum(abs(y)**2,axis=1)-1))<1e-10
        print('clock A B far loop orientation changes',abs(obs[0]-obs[1]).max(axis=0))
        out.append(np.column_stack([time,*obs]))
    table=np.loadtxt('records.csv',delimiter=',',skiprows=1)
    test=table[(table[:,:4]==[1,1,1,0]).all(1)&(table[:,5]==1)]
    err=abs(out[0][:,1:5]-test[:,[11,12,15,16]]).max()
    print('alternate sparse evolution',err)
    assert err<1e-10
    np.savetxt('orientation.csv',np.vstack([np.column_stack([np.full(21,i),t]) for i,t in enumerate(out)]),
               delimiter=',',header='oriented,t,A,B,far,loop,sensor,Aplus,Bplus,farplus,loopplus,sensorplus',comments='')
def work():
    with open('gate.csv','w') as file:
        out=csv.writer(file,lineterminator='\n')
        out.writerow('NB,t,lossA,gainB_local,interaction,work_off,left_full,left_half,left_none'.split(','))
        for b in [1.1,1]:
            h0=np.diag([1,b*10/11]);v=np.array([[0,.03],[.03,0]])
            h=h0+v
            t=np.linspace(0,np.pi/.06,161)
            y=solve_ivp(lambda t,y:-1j*h@y,(0,t[-1]),np.array([1+0j,0]),method='DOP853',
                        t_eval=t,rtol=1e-12,atol=1e-14).y.T
            pb=abs(y[:,1])**2
            iv=.06*np.real(y[:,0].conj()*y[:,1])
            print('weight, transfer, switch-off work, accounting error',b,pb[-1],-iv[-1],max(abs(pb*(b*10/11-1)+iv)))
            assert np.max(abs(y[-1]-expm(-1j*h*t[-1])[:,0]))<1.e-9
            for i,u in enumerate(t):
                out.writerow([b,u,pb[i],pb[i]*10/11,iv[i],-iv[i],1-pb[i]+iv[i],1-pb[i]+iv[i]/2,1-pb[i]])
    # Canonical rays with H=N |p|. Reflect at x=1 without coordinate-energy change.
    def hit(t,y):return y[0]-1
    hit.terminal=True
    for rate in [0,.1]:
        def ray(t,y):return [(1+rate*y[0])*np.sign(y[1]),-rate*abs(y[1])]
        opts=dict(rtol=1e-12,atol=1e-14)
        r=solve_ivp(ray,(0,2),[0,21/22],events=hit,**opts)
        q=r.y[1,-1]
        def home(t,y):return y[0]
        home.terminal=True
        u=solve_ivp(ray,(r.t[-1],3),[1,-q],events=home,**opts)
        print('ray',rate,q,u.t[-1],u.y[1,-1])
        assert abs(u.t[-1]-(2*np.log1p(rate)/rate if rate else 2))<1e-10
        assert abs(q*(1+rate)-21/22)<1e-10
check()
work()
