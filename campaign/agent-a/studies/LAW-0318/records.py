"""Pure count readout vs model-specific scale. No host size in the readout."""
import numpy as np,sys
from spectra import direct,basis,gram,predict
from slab import summarize
rng=np.random.default_rng(318672)
P=basis(2,0);G=gram(direct(2,10,5,1,0)[1])(P)
z=direct(2,10,5,1,1)[0];gap=z[1]-z[0]
print('reference gap and three-state U',gap,predict(G,P,5,1,1)[0][0])
raw=[]
for rho in (8,32,128):
    mx=0
    for b in (1,4,16):
        rows=[]
        for i in range(256):
            x=rng.uniform([0,-2],[6,4],(rng.poisson(18*rho),2))
            def read(b):
                u,v=(x*[b,1/b]).T
                A=(u<4*b)&(v>=0)
                B=(u>=2*b)&(v<2/b)
                return int(A.sum()),int(B.sum()),int((A&B).sum())
            a,c,k=read(b)
            assert (a,c,k)==read(1)
            assert np.array_equal(x.argsort(0),(x*[b,1/b]).argsort(0))
            T=np.sqrt(2*a/rho);L=np.sqrt((a+c)/rho)-np.sqrt(2*k/rho)
            U=predict(G,P,2.5*L,1,1)[0][0]
            assert abs(predict(G,P,5*L,2,1)[0][0]-2*U)<1e-10
            rows.append([T,L,2*np.pi/(gap*T),U,np.sqrt((a+c)/rho)-np.sqrt(k/rho)])
            raw.append([rho,b,i,a,c,k])
        mu,se=summarize('rho%d-b%d'%(rho,b),rows)
        if b==1:ref,err=mu,se
        else:mx=max(mx,max((abs(mu-ref)/np.hypot(err,se))[:2]))
    print('maxz',rho,mx,'counts min max',np.min(raw[-768:],axis=0)[3:],np.max(raw[-768:],axis=0)[3:])
if '--write' in sys.argv:np.savetxt('past.dat',raw,fmt='%d')
assert np.array_equal(raw,np.loadtxt('past.dat'))
