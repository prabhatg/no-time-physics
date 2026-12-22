"""Retrospective repair of the scalar ratio. Same inputs and predictions."""
import numpy as np
from scipy.special import ndtr,ndtri,logsumexp
from scipy.stats import qmc
import portal,refine
from data import interp
def corrected(M):
    y,err=interp(M)
    def stat(t):
        u=t[[0,3,5]]@t[[0,3,5]]
        d=t[[1,2,4]]@t[[1,2,4]]
        e=t[-3:]@t[-3:]
        z=2*(9*d-e)/(8*u+np.sqrt(64*u*u-4*(e-d)*(9*d-e)))
        return z,u,d,e
    z,u,d,e=stat(y)
    assert 0<z<1
    # d ln sqrt(z) = [(9-z²) dd + (z²-1) de - 8z du] / (2z(8u-2z(e-d)))
    der=np.array([-8*z,9-z*z,9-z*z,-8*z,9-z*z,-8*z,0,0,0,0,*([z*z-1]*3)])
    sd=np.linalg.norm(der*y*err)/(z*(8*u-2*z*(e-d)))
    return .5*np.log(z),sd
if __name__=='__main__':
    portal.summary=refine.summary=corrected
    portal.control()
    portal.score(*portal.ensemble())
    refine.repeat()
    for M in (1e7,1e9,1e12):
        x,s=corrected(M)
        print('grid M %.5g x %.9f s %.9f free prior tail min %.2f'%(M,np.exp(x),s,min(np.log(.3)-x,x-np.log(.0001))/s))
