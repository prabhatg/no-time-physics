"""Exploratory refit of the Joshi GS isotropic 12-site window, all 243 settings."""
from ions import *

def window(orientation,offset):
    f=Path('ion_window.txt')
    raw=np.loadtxt(f,dtype=int)
    up=np.fromstring(f.read_text().splitlines()[0][1:],dtype=int,sep=' ')
    assert raw.shape==(243,205) and up.shape==(200,)
    code=(raw[:,(orientation*np.arange(5)+offset)%5]-1)
    k=(code//2)@3**np.arange(5)
    assert np.array_equal(np.sort(k),np.arange(243))
    neg=(code[:,np.arange(12)%5]%2)@2**np.arange(12)
    shots=(raw[:,5:]^neg[:,None])[np.argsort(k)]
    return up,shots

def counts(shot):
    x=np.stack([np.bincount(row,minlength=n) for row in shot])/shot.shape[1]
    tf.walsh(x)
    return x

def real(C):
    for h in (1,-1):
        for off in range(5):
            up,shots=window(h,off)
            axes=(np.arange(243)[:,None]//(3**(np.arange(12)%5)))%3
            s=1.-2*((shots[:,:,None]>>np.arange(12))&1)
            bonds=(s[:,:,1:]*s[:,:,:-1])
            mask=axes[:,1:]==axes[:,:-1]
            print('same-axis mean',h,off,*(f'{v:.6f}' for v in [
                  bonds[:,:100].mean(1)[mask].mean(),bonds[:,100:].mean(1)[mask].mean()]))
    up,shots=window(-1,1)
    a=calibration(up)
    alt=calibration(up,26)
    print('calibrations 25,26',*(f'{p:.6f}' for p in (*a,*alt)))
    halves=[counts(shots[:,q]) for q in [slice(0,100),slice(100,200)]]
    print('half model S D9 other_half_D9 beta_max')
    for name,g in [('reflected',a),('n26',alt),('ideal',[0.,0.]),('literal',a)]:
        if name=='literal':
            up,full=window(1,0)
            halves=[counts(full[:,q]) for q in [slice(0,100),slice(100,200)]]
        for q,x in enumerate(halves):
            y,b,loss,_,grad=solve(C,x,g)
            co=forward(thermal(b)[0],g)
            held=np.sum((co-halves[1-q])**2)/n
            print(q+1,name,*('%.6f'%v for v in (y,loss,held,b.max())),flush=True)
if __name__=='__main__':
    real(whiten())
