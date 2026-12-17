from solve import *
from vary import Var
b=Box()
root=Path(sys.argv[1])
a=['10','30','40']
fields=np.vstack([np.fromfile(root/(tag+'.bin')).reshape(-1,b.V,4)[:24] for tag in a])
N=len(fields)
def signal(U):
    v=np.sin(2*b.faces(U)[[0,1,3]]).reshape(3,8,64)@b.waves[1:3].T
    return np.stack([(v*np.roll(v.conj(),t,1)).real.mean((0,1)) for t in range(5)])
light=np.array(list(map(signal,fields)))
def fmt(x):return ' '.join('%.8g'%v for v in x)
Z=[]
for h in [.8,1.,1.2]:
    x=np.vstack([np.loadtxt(root/(tag+('.rows' if h==1 else f'.{h}.var')))[:24] for tag in a])
    assert max(abs(Var(h).solve(fields[0],True)-x[0]))<6e-8
    w=np.exp(x[:,0]-x[:,0].max());w/=w.sum()
    def get(index):
        u=w[index];u=u/u.sum()
        c=(u@x[index,1:33]).reshape(8,4).T
        g=np.einsum('i,ijk->jk',u,light[index])
        r=[]
        for t in [2,3]:
            m=np.arccosh((c[t-2]+c[t])/(2*c[t-1]))
            p=np.arccosh((g[t-1]+g[t+1])/(2*g[t]))
            r.extend([m[1]-m[2],m[6]-m[7],p[0]-p[1],p[0],p[1]])
        return np.array(r)
    with np.errstate(invalid='ignore'):
        Y=[get(np.arange(N))]
        for q in [6,12]:
            y=np.array([get(np.setdiff1d(np.arange(N),j)) for j in np.arange(N).reshape(-1,q)])
            Y.append(y)
        Z.append(Y)
        print('h ESS mixed axis photon y z times 2,3',h,fmt([1/(w@w),*Y[0]]))
for j,k in [(0,1),(1,2),(0,2)]:
    f,x,y=[v-u for u,v in zip(Z[j],Z[k])]
    print('difference indices',j,k,fmt(f))
    print('error',fmt(np.maximum(x.std(0)*np.sqrt(len(x)-1),y.std(0)*np.sqrt(len(y)-1))))
