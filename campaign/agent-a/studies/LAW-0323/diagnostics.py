"""Secondary estimates using the frozen data, including the frequency holdout."""
from curved import *
from scipy.stats import sem
data=np.stack([np.loadtxt('curved%d.dat'%n).reshape(9,64,-1) for n in [50,100,200]])
L=np.array([template(a,k,1) for a,k in profiles[1:]])
for i in [11,12]:
    g=data[-1,:,:,i]
    D=(g[1::2]-g[2::2])/2
    c=L[:3]@D[:3]/(L[:3]@L[:3])
    residual=D[-1]-L[-1]*c
    print('column fit k2 SE predicted k3 observed k3 SE residual SE',i,fmt([c.mean(),sem(c),L[-1]*c.mean(),D[-1].mean(),sem(D[-1]),residual.mean(),sem(residual)]))
    for j,row in enumerate(D):print('pair target observed SE',j,fmt([L[j],row.mean(),sem(row)]))
x=np.log([50,100,200])/2
for col in [7,8,9]:
    slope,b=np.polyfit(x,data[:,0,:,col],1)
    print('flat log slope SE total constant SE',col,fmt([slope.mean(),sem(slope),b.mean(),sem(b)]))
X=np.loadtxt('charge.dat')
print('flat relative, all misses',fmt([X[0,-3]/X[0,-2]-1,np.sum(abs(X[:,-3]/X[:,-2]-1)>.20)]))
