"""Adversarial pure states with initial supply–rotor correlations, including clipping."""
import numpy as np
rng=np.random.default_rng(188332)
for q in [1,3,5,7]:
    # Generate finite sections in rotor and battery coordinates.
    for L in [5,19,40]:
        k,j=np.indices((25,401))
        k=k.ravel()-12;j=j.ravel()
        shift=-L*q*(2*k+q)
        ok=(k+q<=12)&(0<=j+shift)&(j+shift<=400)
        target=(k[ok]+12+q)*401+j[ok]+shift[ok]
        assert len(np.unique(target))==len(target)
        assert np.all(j[target]-j[ok]==shift[ok])
        assert min(abs(shift[ok]))>=q*L
        ratios=[];bound=[]
        # Pick a phase in each fixed total-energy shell to align all allowed pairs.
        for s in [1.,5.,10.,25.,100.,1000.]:
            phase=rng.normal(size=8000)
            z=np.exp(1j*phase[j+L*k*k]-.25*((j-200)/s)**2-.1*k*k)
            z/=np.linalg.norm(z)
            mu=(abs(z)**2)@j
            sigma=np.linalg.norm((j-mu)*z)
            m=z[target].conj()*z[ok]
            v=m.sum()
            w=m/shift[ok]
            comm=np.sum((j[target]-mu)*w)-np.sum((j[ok]-mu)*w)
            assert abs(comm-v)<1.e-11 and abs(v)<=2*sigma/(q*L)+1.e-11
            ratios.append(abs(v)*q*L/(2*sigma))
            bound.append(abs(v))
        print('odd q L max(abs(V)) max(abs(V)/bound)',q,L,'%.7g'%max(bound),'%.7g'%max(ratios))
