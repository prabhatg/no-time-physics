"""Check the lifted scattering equations edge by edge, including on a return.
Energy of the charged memory is encoded by the sector. Bits encode its sign.
"""
from flux import *
from records import station
from scipy.sparse import csr_matrix, diags,eye,kron

def station_matrix():
    M=np.zeros((16,16))
    for n,x,l in product(range(4),range(2),range(2)):
        q=n+x
        outgoing=l if 0<q<4 else x
        odd=x if 0<q<4 else x^l
        for a in (0,1):
            M[(q-outgoing)*4+2*outgoing+a,n*4+2*x+l]=(-1)**(a*odd)/np.sqrt(2)
    check(M.T@M,np.eye(16))
    Q=np.diag([n+b for n,b,_ in product(range(4),range(2),range(2))])
    check(Q@M,M@Q)
    return csr_matrix(M)

# basis A(16), B(16), memory sign, rotor, probe sign.
U=station_matrix()
N=2048;idx=np.arange(N)
A=kron(U,eye(128),format='csr')
B=kron(eye(16),kron(U,eye(8)),format='csr')
def copy(src,dst):
    return csr_matrix((np.ones(N),(idx^(((idx>>src)&1)<<dst),idx)),shape=(N,N))
write=copy(7,2);kick=copy(3,1);read=copy(3,0)
x=np.zeros(N)
for j,b in product(range(4),(0,1)):
    x[((4*j+2*(1-b))*16+4*(3-j)+2*b)*8]=np.sin(np.pi*(j+1)/5)/np.sqrt(5)
check(x@x,1)
def lift(tags,d):
    n=len(tags);E=.6;v=np.sqrt(4-E*E);z=(-E+1j*v)/2
    H,p,k=graph(n,d);P=np.eye(len(k))[:,p]
    a=solve(E*np.eye(len(H))-H+z*P@P.T,1j*v*P[:,0])
    cut=len(k)-len(list(combinations(range(2*n),n)))
    count=k.copy()
    count[1:cut]=1;count[0]=0
    gates=[diags(float(t)**((idx>>4)&1),format='csr') for t in tags]
    gates[0]=gates[0]@A;gates[-1]=kick@B@gates[-1]
    pre=[x,gates[0]@x]
    post=[gates[0].T@(write@pre[1])]
    for g in gates:post.append(g@post[-1])
    paths=np.array([(pre if i<cut else post)[j] for i,j in enumerate(count)])
    psi=a[:,None]*paths
    residue=E*psi
    for i,j in zip(*np.nonzero(H)):
        if (i<cut)!=(j<cut):op=write
        elif count[i]>count[j]:op=gates[count[j]]
        elif count[i]<count[j]:op=gates[count[i]].T
        else:op=None
        residue[i]-=H[i,j]*(psi[j] if op is None else op@psi[j])
    residue[p]+=z*psi[p]
    residue[0]-=1j*v*x
    err=check(residue)
    for a0 in post:check((a0[(idx&4)==4]**2).sum(),.5)
    r=read@post[-1]
    check(r[((idx>>1)^idx)&1==1])
    check(r[((idx>>2)^(idx>>7))&1==1])
    joint=np.bincount(2*((idx>>2)&1)+(idx&1),weights=r*r)
    check(joint.reshape(2,2),station[np.prod(tags)])
    return err,(post[0]@x)**2
for n in (2,4):
    data=[lift(t,d) for t in product((1,-1),repeat=n) for d in (1,-1)]
    print('N, cases, worst residual, revoked fidelity to original input incl sign',n,len(data),max(a for a,b in data),min(b for a,b in data))
