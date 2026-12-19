from model import ground,coeff,ops,matrix,light
from ensemble import *
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.stats import sem
import host
# Heavy, interior site positions 3 and 3+R, unit spacing
for n in (16,18):
    X,charge,i,j,b,_=links(n)
    v=np.ones(n);v[0]=v[-1]=.5
    from scipy.sparse import coo_matrix
    T=coo_matrix((-.5/np.sqrt(v[b]*v[b+1]),(i,j)),shape=(len(X),)*2).tocsr()
    for mass,r in ((1,3),(1,5),(2,7),(2,9)):
        F=np.zeros(n-1);F[3:3+r]=1
        G=T+diags(.5*((X+F)**2).sum(1)+mass*charge@((-1.)**np.arange(n)))
        E,z=ground(G)
        field=z[:,0]**2@(X+F)[:,3:3+r].mean(1)
        print('heavy',n,mass,r,'field %.9g'%field)
for n in [6,8,10,12]:
    a=np.ones(n)*8/n
    print('regular',n,fmt(light(a,'dual',2)[:4]))
host.rng=np.random.default_rng(320681)
old=np.loadtxt('common.dat');old=old[old[:,2]==12]
def trial(A,dt):
    # compute all elapsed times for each uninterrupted branch.
    def run(q):
        L=ops(12,q,2)[1];P=(L[:,0]%2)[:,None]
        H=[matrix(*coeff(a),q,.02,2) for a in A]
        x=ground(H[0])[1]
        out=[]
        for eta in [.98,1.]:
            def write(z):
                return np.hstack([z*(1-(1-eta)*P),z*P*np.sqrt(1-eta**2)]) if eta<1 else z
            for scale in [.25,1,4,16]:
                y=write(x*np.exp(-1j*dt[0]*scale*(x[:,0]@(H[0]@x[:,0]))))
                y=write(expm_multiply((-1j*dt[1]*scale)*H[1],y))
                assert abs(np.linalg.norm(y)-1)<1e-8
                out.append(np.vdot(y,H[2]@y).real)
        return np.array(out)
    return (run(.25)-run(0))/sum(A[-1])
rows=[]
for b in (1,4,16):
    for j in range(6):
        s=[host.sample(6,b) for _ in range(3)]
        a=np.array([d[1][0] for d in s])
        M=np.array([d[0][0] for d in s])
        dt=M[1:]/(48*a[:2].sum(1))*4/3
        v=trial(np.repeat(a,2,axis=1)*2/3,dt)
        assert abs(v[1]-old[len(rows),9])<1e-8
        rows.append([b,j,*M,*v])
save('bench.dat',rows)
z=np.array(rows)[:,5:]
print('drive mean',fmt(z.mean(0)))
print('drive SE',fmt(sem(z)))
print('paired versus static',fmt((z-old[:,8,None]).mean(0)),fmt(sem(z-old[:,8,None])))
