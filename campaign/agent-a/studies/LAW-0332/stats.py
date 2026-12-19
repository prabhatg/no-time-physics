import numpy as np
from scipy.stats import t
from flint import arb,ctx
ctx.prec=140
def stats(a):
    a=np.asarray(a)
    m=a.mean(0);se=a.std(0,ddof=1)/np.sqrt(len(a))
    return m,se
def show(a):
    m,se=stats(a)
    return np.round(m,7),np.round(se*t.ppf(.975,len(a)-1),7)
def aa(v):return arb(str(float(v)))
def slope(a,b):
    n=len(a)
    x=list(map(aa,a));y=list(map(aa,b))
    return (n*sum(i*j for i,j in zip(x,y))-sum(x)*sum(y))/(n*sum(i*i for i in x)-sum(x)**2)
def area():
    a=np.loadtxt('areas.dat')
    for d in (3,4):
        for n in (480,960):
            r=a[(a[:,0]==d)&(a[:,1]==n)].reshape(8,2,3,-1)
            fits=np.array([[float(slope(z[:,6],z[:,7])) for z in row] for row in r])
            print('d N',d,n,'eta CIs',*show(fits),'paired',*show(fits[:,1]-fits[:,0]),'means S',r[:,:,:,7].mean(0).round(5))
            for idx in (0,1):
                h=sum(slope(z[:,6],z[:,7]) for z in r[:,idx])/8
                print('conditional Arb eta',h.str(13),'formal G if positive',float(1/(4*h)) if h>0 else 'invalid')
            if d==4:
                # Paired host slopes treated as independent across hosts only.
                u=fits[:,1]
                for label,y,k in [('other cutoff',fits[:,0],0),('one loop',1/(48*np.pi),0),('free',u.mean(),1)]:
                    print('descriptive slope score',label,8*np.log(np.mean((u-y)**2))+2*k)
def thermal():
    for tag in (0,5,10):
        a=np.loadtxt('thermal%d.dat'%tag)
        for cutoff in np.unique(a[:,1]):
            z=a[a[:,1]==cutoff].reshape(3,8,-1)
            for row in z:
                A=row[:,6:9]
                print('mR cutoff n',row[0,0],cutoff,row[0,2],'fit and 95',*show(A))
                print('rms Rfit Rcount detector_freq ratio',*show(np.c_[row[:,9],row[:,6]/np.pi,row[:,10:13]]))
                print('max KMS, clipped,total modes, stationarity',row[:,13].max(),int(row[:,14].sum()),int(row[:,15].sum()),row[:,16].max())
                h=sum(aa(q) for q in A[:,0])/8
                print('Arb mean intercept normalized',(h/(arb.pi()/2)).str(12))
                if not tag:
                    m,e=stats(A)
                    print('pass',bool(abs(m[0]-np.pi/2)<=min(2*e[0],np.pi/20) and np.max(abs(m[1:]+np.pi/2))<np.pi/10 and row[:,9].mean()<.25))
            val=3*(z[2,:,5]-z[0,:,5])/np.log(2)
            print('apparent c',*show(val))
area()
thermal()
# Exploratory zero after seeing failure of central normalization.
a=np.loadtxt('thermal0.dat')
for N in (1000,2000,4000):
    q=a[(a[:,1]==1)&(a[:,2]==N)]
    assert np.all(q[:,7]+q[:,8]<0)
    r=.5*np.sqrt(-2*q[:,6]/(q[:,7]+q[:,8]))
    print('post-score shape radius',N,*show(r),'paired difference',*show(r-q[:,10]))
