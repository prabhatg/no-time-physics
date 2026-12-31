"""Finite ensemble diagnostics with self-normalized importance weights and jackknife errors."""
import numpy as np
rows=[s.split() for s in open("links.log") if s.split()[1].isdigit()]
print('L rule ESS maxShare means: plaquette rough minH fraction index minD0 tail perp parallel')
for L,n in [(2,128),(3,64),(4,32)]:
    data=np.array([s[2:] for s in rows if int(s[0])==L],float)
    assert data.shape==(n,12)
    print('L',L,'n',n,'smallestH %.9g smallestD %.9g index_nonzero %d'%(min(data[:,2]),min(data[:,5]),np.count_nonzero(data[:,4])))
    for label,w in [('Haar',np.zeros(n)),('ov0',data[:,-2]),('ov1',data[:,-1]),('star0',data[:,-2]+data[:,-3]),('star1',data[:,-1]+data[:,-3])]:
        p=np.exp(w-w.max())
        p/=sum(p)
        obs=data[:,:9]
        y=p@obs
        jk=(y-p[:,None]*obs)/(1-p[:,None])
        delta=jk[:,8]-jk[:,7]
        se=(len(delta)-1)**.5*np.std(delta)
        print(L,label,'%.6g %.6g'%(1/(p@p),max(p)),*('%.7g'%u for u in y))
        print('  jackknife',*('%.6g'%u for u in np.sqrt(n-1)*jk.std(axis=0)),'fluxdiff %.6g se %.6g'%(y[8]-y[7],se))
