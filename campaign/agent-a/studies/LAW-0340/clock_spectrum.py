"""Continuum SJ sums, plus paired statistical summaries of clock.py."""
from clock import *
from scipy.special import spherical_jn
def plane(L):
    cutoff=131072
    step=8192
    P=np.zeros((32,32),complex);Q=P.copy()
    l=np.arange(1,33)[:,None]
    for start in range(0,cutoff,step):
        j=np.arange(start+1,start+step+1)
        # The symmetric frequencies obey alpha = (j-.5) pi - arctan(1/(2alpha)).
        center=(j-.5)*np.pi
        a=center.copy()
        for _ in range(8):
            a-=(a-center+np.arctan(.5/a))/(1-2/(1+4*a*a))
        assert max(abs(a-center+np.arctan(.5/a)))<5e-11 and a[0]>1
        for output,k,mult in [(P,a,2-4/(1+4*a*a)),(Q,j*np.pi,2)]:
            z=k/L
            b=spherical_jn(l,z)
            f=(2*l+1)*(-1j)**l*b/np.sqrt(4*k*mult)
            output+=f@f.conj().T
        if start+step in (8192,32768,131072):
            W=np.block([[P+Q,P-Q],[P-Q,P+Q]])
            for m in [8,16,32]:
                v=np.r_[0:m,32:32+m]
                Z=W[np.ix_(v,v)]
                yield [L,start+step,m,*evaluate(Z.real,2*Z.imag,m)]

def stats(A):
    assert A.shape==(48,26)
    for mode in [0,1]:
        for m in [8,16,32]:
            baseline=np.array(observe(*reference(m)))[5:12]
            print('labels',mode,'m',m,'analytic',*np.round(baseline,7))
            B=A[(A[:,1]==mode)&(A[:,2]==m)]
            for k in [0,1]:
                p=B[B[:,3]==k]
                assert np.array_equal(p[:,0],np.arange(4))
                print('kernel',k,'relative C M',*np.round(p[:,4:6].mean(0),7),'max rescale or reversal discrepancy %.7g'%max(p[:,6]))
                means=p[:,10:19].mean(0)
                width=p[:,10:19].std(0,ddof=1)*t.ppf(.975,3)/2
                gap=abs(means[2:]-baseline)
                print('consistency local cubic and seven gains',*np.round(means,7))
                print('95% half',*np.round(width,7))
                print('abs relative pass',round(max(gap),7),round(max(gap/baseline),7),bool(max(gap)<.05 and max(gap/baseline)<.05))
            delta=B[B[:,3]==0,12:19]-B[B[:,3]==1,12:19]
            print('paired gain difference',*np.round(delta.mean(0),7),'half',*np.round(delta.std(0,ddof=1)*t.ppf(.975,3)/2,7))

def compare(B,S):
    for L in [2,4,8,16]:
        for m in [8,16,32]:
            baseline=np.array(observe(*reference(m)))[5:12]
            for tag,rows in [('box',B),('plane',S)]:
                p=rows[(rows[:,0]==L)&(rows[:,2]==m)]
                dr=max(abs(p[-1,11:18]-p[-2,11:18]))
                mean=p[-1,11:18]
                gap=abs(mean-baseline)
                print(tag,L,m,'C M',*['%.7g'%x for x in p[-1,3:5]],'rescale or reversal %.6g'%np.nanmax(p[:,5]),'cut drift %.7g'%dr)
                print('seven gains',*np.round(mean,7),'abs rel joint pass',round(max(gap),7),round(max(gap/baseline),7),bool(max(gap)<.05 and max(gap/baseline)<.05 and dr<.002))
if __name__=='__main__':
    A=np.loadtxt('clock.dat'); B=np.loadtxt('clock_box.dat')
    stats(A)
    S=np.array([v for L in [2,4,8,16] for v in plane(L)])
    np.savetxt('clock_spectrum.dat',S,fmt='%.12g')
    compare(B,S)
