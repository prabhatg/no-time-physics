import numpy as np
from z3 import Ints,Solver,sat,unsat
a,b,n,m,f,g,x,y=Ints('a b n m f g x y')
def check(name,*eq,answer=unsat):
    s=Solver()
    s.add(*eq)
    r=s.check()
    print(name,r)
    assert r==answer
check("tail",n-a-f!=(n-1)-(a-1)-f)
check("head",m+a-g!=(m+1)+(a-1)-g)
check("only permitted shift",n-a==(n-1)-(a+x),x!=-1)
check("loop commutes Gauss",a-b!=(a-1)-(b-1))
check("electric commutator",(a-1)**2==a*a)
check("finite electric record",x>=1,x-1>=x)
check("tail Wilson",n>=1,n<=4,n-2==a+f,(n-1)-2!=(a-1)+f)
check("staggered",x*(x-1)==0,n-x==a+f,(n-1)-x!=(a-1)+f)
check("mobile",n==1,m==0,a==0,n-1==a,m== -a,answer=sat)
check("angle generator changes electric",a==1,(a-1)**2!=a*a,answer=sat)

links=[(0,1,0),(1,2,1),(3,2,0),(0,3,1),(3,4,1),(4,5,0)]
div=np.zeros((6,6),int)
for i,(u,v,d) in enumerate(links):
    div[u,i],div[v,i]=1,-1
loop=np.array([1,1,-1,-1,0,0])
def gauss(N):
    bg=2*np.ones(6,int) if N==4 else np.array([0,1,0,1,0,1])
    n=N*np.array([1,0,0,0,1,1])
    r=n-bg
    E=np.zeros(6,int)
    E[1]=-r[2];E[0]=E[1]-r[1]
    E[5]=-r[5];E[4]=E[5]-r[4];E[3]=E[4]-r[3]
    assert np.all(div@E==r) and not (div@loop).any()
    print('reference',N,n.tolist(),E.tolist())
    for path in [(0,1),(3,2)]:
        w=n.copy();z=E.copy()
        for e in path:
            u,v,_=links[e]
            z[e]-=1;w[u]-=1;w[v]+=1
            assert np.all(div@z==w-bg) and w.min()>=0 and w.max()<=N
def go(N,k):
    phi=2*np.pi*np.arange(k)/k
    h=np.zeros((k,4*N,4*N),complex)
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    B=np.diag([1,1,-1,-1])
    spin=np.kron(np.eye(2),np.array([[1,1],[1,-1]])/np.sqrt(2))
    for i in range(4):
        s=slice(i*N,(i+1)*N)
        h[:,s,s]=3.1*B if N==4 else .1*(-1)**i
    for i,(u,v,d) in enumerate(links[:4]):
        su,sv=slice(u*N,(u+1)*N),slice(v*N,(v+1)*N)
        t=spin.T@(1j*np.kron(X,[X,Y][d])-B)@spin/2 if N==4 else .5j*(-1)**(i==1)
        h[:,sv,su]=np.exp(1j*phi*(i==1))[:,None,None]*t
        h[:,su,sv]=h[:,sv,su].conj().transpose(0,2,1)
    leading=-(h@h)[:,2*N,0]/2
    assert np.max(abs(abs(leading)**2-(1+(1 if N==4 else -1)*np.cos(phi))/32))<1e-12
    e,V=np.linalg.eigh(h)
    rows=[2*N]+list(range(1,N))
    results=[]
    for time in (0,.125,.5,1):
        if not time:
            p=abs(leading)**2
        else:
            U=(V*np.exp(-1j*time*e)[:,None,:])@V.conj().transpose(0,2,1)
            assert np.max(abs(U[:,:,:N].conj().transpose(0,2,1)@U[:,:,:N]-np.eye(N)))<1e-12
            p=abs(np.linalg.det(U[:,rows,:N]))**2
        for M in (0,1,2,8):
            if M==0:pair=[p[0],p[k//2]]
            else:
                w=abs(np.exp(1j*phi[:,None]*np.arange(M)).sum(axis=1))**2/M
                assert abs(w.mean()-1)<1e-11
                pair=[np.mean(w*p),np.mean(np.roll(w,k//2)*p)]
            a,b=pair
            v=(a-b)/(a+b)
            if time==0:assert abs(v-(1 if N==4 else -1)*(1 if M==0 else 1-1/M))<1e-10
            if M==1:assert abs(v)<1e-12
            results.append([a,b,v])
            if k==256:print(N,time or 't^4',M,'%.12g %.12g %+.9f'%(a,b,v))
    return np.array(results)
for N in [4,1]:
    gauss(N)
    x,y=go(N,64),go(N,256)
    assert np.max(abs(x-y))<1e-10
