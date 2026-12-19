from model import ground,coeff,ops,matrix,light
from ensemble import *
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.stats import sem
import host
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
            for scale in [2,8]:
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
        
        rows.append([b,j,*M,*v])
save('slow.dat',rows)
z=np.array(rows)[:,5:]
y=np.loadtxt('bench.dat')
assert np.array_equal(y[:,:5],np.array(rows)[:,:5])
for i in (0,1):
    t=np.array([2,4,8,16])
    a=np.column_stack([z[:,2*i],y[:,7+4*i],z[:,2*i+1],y[:,8+4*i]])
    intercept=np.linalg.lstsq(np.c_[1/t,np.ones(4)],a.T,rcond=None)[0][1]
    diff=intercept-old[:,8]
    print('marker index',i,'means, intercept, SE, paired diff, SE',fmt([*a.mean(0),intercept.mean(),sem(intercept),diff.mean(),sem(diff)]))
