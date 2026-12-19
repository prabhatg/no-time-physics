from order import *
ns=np.array([200,400,800,1600])
ds=np.log(1.225/.775)/6
x=np.log(ns)/6
a=[np.loadtxt('weyl%d.dat'%n) for n in ns]
mu=np.array([A[:,0].mean() for A in a]);se=np.array([sem(A[:,0]) for A in a])
dif=[(A[:,5]-A[:,10]) for A in a]
for n,A,D in zip(ns,a,dif):
    print(n,'S SE endpoint c SE delta S SE',fmt(A[:,0].mean(),sem(A[:,0]),D.mean()/ds,sem(D)/ds,D.mean(),sem(D)))
T=np.diff(np.eye(4),axis=0)/np.diff(x)[:,None]
def report(A):
    print('slope estimates SE',fmt(*(A@mu),*np.linalg.norm(A*se,axis=1)))
report(T)
report(np.linalg.pinv(np.c_[np.ones(3),1/np.sqrt(ns[:-1])])@T)
# independent flat entropy and paired differences, eight noise estimates common to both fits
y=np.r_[mu,[d.mean() for d in dif]];err=np.r_[se,[sem(d) for d in dif]]
Z=np.zeros(4)
for sep in (False,True):
    X=np.vstack([np.r_[Z+1,Z],np.r_[x,Z],np.r_[Z,Z+ds]]).T
    if not sep:X=np.c_[X[:,0],X[:,1]+X[:,2]]
    M=np.linalg.pinv(X/err[:,None]);coef=M@(y/err);chi=np.sum(((y-X@coef)/err)**2)
    print('separate',sep,'fit SE chi2 AIC',fmt(*coef,*np.linalg.norm(M,axis=1),chi,chi+2*len(coef)))
r=np.sqrt(.5)*np.pi
print('endpoint predicted delta, thermal excess at beta=1, extensive thermal',fmt(ds,np.log(np.sinh(r)/r)/3,r/3))
# independent fields on same geometry have perfectly correlated sampling errors
for A,D in zip(a,dif):
    print('replicates 3SE at target, gap one vs two using doubled noise',int(np.ceil((6*D.std(ddof=1)/ds)**2)))
