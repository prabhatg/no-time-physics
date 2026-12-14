"""Finite rotational reference, charge transfer and clock propagation."""
from apparatus import setup,product,build,np,sp
from scipy.special import jv
from scipy.sparse.linalg import expm_multiply
from shells import rate,a,writer
import csv
def field(L,K,times):
    initial,mk,read,far,loop=setup(L,K)
    H,b=mk(np.ones(2*L+1))
    d=5 if K==1 else 14
    v=np.zeros_like(initial[:,:16])
    v[2*d**(2*L-1),[0,4,8,12]]=.5
    # left dual weight +1/2 and right weight +1/2 on the upper link
    order=int(np.ceil(b*max(times)+14*np.cbrt(b*max(times))+24))
    y=np.zeros((len(times),*v.shape),complex)
    old=np.zeros_like(v)
    for k in range(order+1):
        for j,t in enumerate(times):
            y[j]+=((-1j)**k*(2 if k else 1)*jv(k,b*t))*v
        v,old=(2 if k else 1)*H(v)/b-old,v
    out=[]
    for t,q in zip(times,y):
        def obs(z):return np.vdot(q,z).real
        assert abs(obs(q)-1)<1e-10
        out.append([obs(q@r) for r in read]+[obs(loop@q),obs(far[:,None]*q)])
    return out
def prob(t):return 8/9*np.sin(.75*.37*t)**2
def direct(times,tilt):
    clocks=[]
    ds,O,terms=build(1,1,tilt=tilt)
    # Rebuild all operators on physical space including the final spin.
    def op(q):return product(ds+[2],O,q)
    H=sum(r*w*op(k) for _,w,_,ops,_ in terms for r,k in ops)
    O.update({'plus':np.array([[0,1],[0,0]]),'minus':np.array([[0,0],[1,0]])})
    z,p,m=[sum(op({i:f+str(s)}) for i in range(4) for s in (0,1)) for f in 'zpm']
    Z,P,Q=op({8:'Z'}),op({8:'plus'}),op({8:'minus'})
    H=H+.37*(z@Z/4+(p@Q+m@P)/2)
    assert max(abs(H@k-k@H).max() for k in [z+Z,p+P,m+Q])<1e-11
    start=np.zeros(H.shape[0])
    start[2*(2*5*16+np.array([0,4,8,12]))+1]=.5
    X=op({4:'X'})
    for t in times:
        for h in [0,.13]:
            y=expm_multiply(-1j*t*(H+h*(z+Z)),start)
            o=np.sum(abs(y[::2])**2)
            clock=np.vdot(y,X@y).real
            print('full check',tilt,t,h,o,prob(t),clock)
            if h==0:clocks.append(clock)
            else:assert abs(clock-clocks[-1])<1e-9
            assert abs(o-prob(t))<1e-9
    return np.array(clocks)
with open('detector.csv','w') as file:
    w=writer(file,'L K amplitudes q proper_time reference A B C D loop far')
    pulses=[0,.2,.45]
    times=[4*rate(a,.95-q) for q in pulses]
    tilted=direct(times,1)
    matched=direct(times,0)
    for L,K in [(1,1),(1,2),(2,1)]:
        data=field(L,K,times)
        if L==K==1:
            print("clock errors matched and tilted",max(abs(matched-np.array(data)[:,0])),max(abs(tilted-np.array(data)[:,0])))
            assert max(abs(matched-np.array(data)[:,0]))<1e-9
        for q,t,obs in zip(pulses,times,data):
            w.writerow([L,K,16*(5 if K==1 else 14)**(3*L+1),q,t,prob(t),*obs])
        print('K,L,clock shifts and reference',K,L,np.array(data[-1])-data[0],prob(times[-1])-prob(times[0]),flush=True)
