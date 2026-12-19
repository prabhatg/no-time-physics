from cutoff import *
X=np.loadtxt('cut800.dat')
b=np.log(2)/12/np.mean(X[:,2]-X[:,0])
def read(u,v,ks):
    powers=[k**b*np.exp(-4*d) for k in ks for d in [-.02,0,.02]]
    return np.array(regions(u,v,powers)).reshape(-1,3).mean(1)
print('threshold exponent',fmt(b/4))
for n,h in ((400,12),(800,12),(1600,8)):
    g=np.random.default_rng(325900+n);A=[]
    for _ in range(h):
        u,v=draw(g,n,0,3);s=read(u,v,[1,1.5,2.,4.])
        u,v=draw(g,n,.9,3)
        A.append([*(s[1:]-s[0]),read(u,v,[1.225**2])[0]-read(u,1-v,[.775**2])[0]])
    A=np.array(A);save('smooth%d.dat'%n,A)
    print(n,'shifts SE',fmt(*A.mean(0),*sem(A)),flush=True)
