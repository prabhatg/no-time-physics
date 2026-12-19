"""Secondary conversion. Does not fit either cutoff to a prescribed G."""
import numpy as np
from scipy.stats import t
u=np.loadtxt('lat.dat')
for w in (0,3):
    for c in (0,1,2):
        a=u[(u[:,0]==128)&(u[:,4]==c)].reshape(8,6,9)[:,w:w+3]
        A=np.sqrt(24*np.pi*a[0,:,2])
        for i in (6,8):
            b=a[:,:,i]@(A-A.mean())/np.sum((A-A.mean())**2)
            m=b.mean()
            h=t.ppf(.975,7)*b.std(ddof=1)/np.sqrt(8)
            z=np.array([m,m-h,m+h])
            print('window rule col slope half95 ellOverLp lo hi',w,c,i,'%.10f %.10f'%(m,h),*['%.10f'%x for x in 2*np.sqrt(z.clip(0))])
