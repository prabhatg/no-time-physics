"""Build frozen S21 templates from calibrated junction and bond blocks.
See lab.md for array conventions. Never infer component values from test labels."""
from circuit import *
import sys
def matrix(j,p):
    m=(p@j[:,:28,:].reshape(N,14,2,30)).reshape(N,28,30)
    return j[:,28:,28:]+j[:,28:,:28]@np.linalg.solve(np.eye(28)-m[:,:,:28],m[:,:,28:])
def build(j,h):
    if j.shape!=(2,N,30,30) or h.shape!=(2,2,N,14,2,2):
        raise ValueError('wrong array shapes')
    if not (np.isfinite(j).all() and np.isfinite(h).all()):raise ValueError('nonfinite calibration')
    if np.linalg.svdvals(j).max()>1+1e-10 or np.linalg.svdvals(h).max()>=1:
        raise ValueError('outside the contraction model, stop and investigate')
    a=np.array([[matrix(j[b],h[b,k]) for k in range(2)] for b in range(2)])
    return a,(a[:,1]-a[:,0])[:,:,1,0]
if __name__=='__main__':
    if len(sys.argv)==3:
        z=np.load(sys.argv[1],allow_pickle=False)
        assert z['freq'].shape==F.shape and np.allclose(z['freq'],F,atol=1e-9,rtol=0)
        a,t=build(z['J'],z['P'])
        print('passive max, active RMS',np.max(abs(a[1,0]-a[0,0])),rms(t[1]-t[0]))
        with open(sys.argv[2],'x') as f:np.savetxt(f,np.c_[F,t[0].real,t[0].imag,t[1].real,t[1].imag])
    else:
        for b in (0,1):print(b,edges(b))
        for l in [100,200]:
            p=line(l)
            a,t=build(np.array([star(b,True) for b in (0,1)]),np.array([[blocks(p,sign=s) for s in (1,-1)] for b in (0,1)]))
            assert np.max(abs(t-templates(p,True)))<1e-12
            print('template roundtrip',l,fmt(rms(t[1]-t[0])))
