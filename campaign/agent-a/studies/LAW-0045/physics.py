"""Eight physical spin slots. Apply the actual storage and routing permutations."""
from spin_ops import np,casimir,projector
import math,csv,itertools
EPS=1.e-10
def check(a):
    assert abs(a).max()<EPS,abs(a).max()
def emit(name,rows):
    with open(name,'w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        out.writeheader()
        for row in rows:
            out.writerow({k:'%.16f'%(v if abs(v)>5.e-16 else 0.) if isinstance(v,(float,np.floating)) else v for k,v in row.items()})
def spins(n,sites,j):
    return projector(np.linalg.eigh(casimir([2]*n,sites)),j*(j+1))
def generators(n):
    a=sum(np.kron(np.eye(2**i),np.kron(np.array([[0.,0.],[1.,0.]]),np.eye(2**(n-1-i)))) for i in range(n))
    return [(a+a.T)/2,(a-a.T)/(2j),np.diag([i.bit_count()-n/2 for i in range(2**n)])]
def make_reader():
    # G651, coupled only to the triple, S4, B4 and the socket.
    j1=spins(6,range(6),1)
    parts=[j1@spins(6,(0,1,2,k),2) for k in (3,4,5)]
    dual=np.linalg.pinv(sum(parts),rcond=1.e-9,hermitian=True)
    m=[a@dual/np.sqrt(2) for a in parts]
    w,u=np.linalg.eigh(np.eye(64)-sum(k.T@k for k in m))
    assert w.min()>-EPS
    w[abs(w)<1.e-9]=0
    m.append((u*np.sqrt(w))@u.T)
    check(sum(k.T@k for k in m)-np.eye(64))
    for g in generators(6):
        for k in m:check(k@g-g@k)
    return {l:np.kron(k,np.eye(4)) for l,k in zip('ISD?',m)}
def swap(i,j):
    return np.eye(256).reshape([2]*8+[256]).swapaxes(i,j).reshape(256,256)

# Basis order (S1 S2 S3 S4 B4 E X R), with original fourth initially at B4.
symmetric=np.zeros((16,5))
for b in range(16):
    k=b.bit_count()
    symmetric[b,k]=1/math.sqrt(math.comb(4,k))
singlet=np.array([0.,1.,-1.,0.])/math.sqrt(2)
# Start order (triple B4 S4 X E R). The columns carry sqrt probability.
seed=np.kron(np.kron(symmetric/np.sqrt(5),np.eye(4)/2),singlet[:,None])
seed=seed.reshape([2]*8+[20]).transpose(0,1,2,4,3,6,5,7,8).reshape(256,20)
pb=spins(8,[0,1,2,4],2)
check(pb@seed-seed)
check(np.array([np.sum(seed*seed)-1]))
unit=np.eye(256)
route={'I':swap(3,4),'S':unit,'D':swap(3,5)@swap(3,4)}
present={'real':unit,'spare':swap(5,6)}
reader=make_reader()
flag=(unit-swap(5,7))/2
check(flag@seed-seed)
probe={'1':flag,'0':unit-flag}
for g in generators(8):
    for k in [swap(3,4),swap(3,5),present['spare'],flag]:check(k@g-g@k)
