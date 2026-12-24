from counts import *
from scipy.stats import binom
def lab(nu,seed,N):
    S,Z,r,a=config('B',nu)
    G=lambda z:pgf(S,Z,r,z)
    p=residues(G)
    rng=np.random.default_rng(seed)
    h=rng.multinomial(N,p,20000)/N
    k=(1/(h[:,0]+h[:,2]-h[:,1]-h[:,3])-1)/2
    d=1/(h[:,0]-h[:,2]+1j*(h[:,1]-h[:,3]))
    U=-d.imag/k
    W=2*np.arctanh(U)
    assert np.isfinite(W).all()
    v=(d.real-1-k)/2
    out(nu,N,'affinity p025 p50 p975',*np.quantile(W,[.025,.5,.975]),'negative double weight',(v<0).mean())
    if nu==1.5:
        # two-mode calibration, coefficient v identically zero
        pp=(k-k*U)/(1+k+np.sqrt(1+2*k+(k*U)**2))
        pm=(k+k*U)/(1+k+np.sqrt(1+2*k+(k*U)**2))
        norm=1/np.sqrt(1+2*k+(k*U)**2)
        tail=norm*(pp**4/(1-pp)+pm**4/(1-pm))
        out('inferred tail p025 p50 p975',*np.quantile(tail,[.025,.50,.975]))
    # Bound unresolved high occupation by a union over incident registers and total.
    dist=np.ones(1)
    for j in r:dist=np.convolve(dist,(1-j)*j**np.arange(16))[:16]
    out('incident total >15 probability',1-dist.sum())
if __name__=='__main__':
    lab(1.5,470,200000)
    lab(2.5,471,200000)
    out('test upper tail k>=416',binom.sf(415,42000,.008294196+.0005),binom.sf(415,42000,.011566197-.0005))
    out('ideal swap angle, from probability',np.arcsin(sqrt(abs(config('B',1.5)[0][0,1])**2)))
