"""Exploratory two-axis comparator with the same source plane in either transfer."""
from response import *
# Compare x and y, holding common plane z,t. Only these two directions are summed in O.
def angular(path):
    records=[]
    for field in np.memmap(path,mode='r',dtype=np.complex128,shape=(384,12,8,8,8,4)):
        U=field[...,2];V=field[...,3]
        F=(U*np.roll(V,-1,axis=1)*np.conj(V*np.roll(U,-1,axis=0))).imag
        psi=np.fft.fft2(F,axes=(0,1))/np.sqrt(96.)
        # ± first t,z component, representative and opposite real quadratures
        O=psi[[1,1],[1,7],:,:]
        records.append([[np.mean((O*np.roll(O,-j,axis=ax).conj()).real) for j in range(5)] for ax in [2,1]])
    return np.array(records)
print("certified at T8",certify(8,10,108,8))
data=np.array([angular(base/f'8-12-{h}.bin') for h in [0,1]])
print('plane z t, comparing x and y continuation at T=8')
for h,B in zip(['cold','hot','both'],[data[0],data[1],np.vstack(data)]):
    for ax,r in zip(['x','y','diff'],[B[:,0],B[:,1],B[:,0]-B[:,1]]):
        z,u,v=r.T[:3]
        d,e=stats(2*(u-v))
        m,n=stats(2*(8*u-10*v-1.08*z))
        print(h,ax,*['%.9g'%x for x in [z.mean(),u.mean(),v.mean(),d,e,d-3*e,m,n,m-3*n]])
