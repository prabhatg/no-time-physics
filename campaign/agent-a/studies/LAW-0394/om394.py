"""Exploratory conditional goodness-of-fit stress, centered near the upper crossing."""
import numpy as np
from independent394 import statistic, shape, raw, theory, show
from scipy.optimize import minimize_scalar,brentq
from scipy.stats import chi2
for P,df in [(shape,10),(raw,12)]:
    def result(om,c=1.):
        _,K,x,_=statistic(P,theory(np.array([om]),c))
        return x[0],K[0]
    for c in (1.,None):
        best=minimize_scalar(lambda x:result(x,c)[0],bounds=(.2,.4),method='bounded',
                             options=dict(xatol=1e-11))
        show(f'rank={df+1} c={c} (None means Lambda) best Om,chi2,K',best.x,best.fun,result(best.x,c)[1])
    cross=brentq(lambda x:result(x)[0]-chi2.isf(.05,df),.28,.32)
    assert 22<result(cross)[1]<38
    show('saturation high-side Om where nominal p=.05, p at .300, p at .314',cross,
         *[chi2.sf(result(x)[0],df) for x in (.300,.314)])
