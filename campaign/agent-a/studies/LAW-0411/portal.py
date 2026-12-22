"""Rebuild the 3221 content. All logs in threshold matching are natural logs."""
from flow import *
from data import interp
from scipy.special import ndtri,ndtr,logsumexp
from scipy.stats import qmc
from scipy.optimize import brentq

class Portal(Spec):
    def __init__(self,spin=False):
        super().__init__('3221')
        g=(2,2,1,3)
        ferm=[('W',3,x) for x in [(2,1,c.q/9,3),(1,2,c.q/9,3),(2,1,c.q,1),(1,2,c.q,1)]]
        val=c.coefficient(g,ferm+[('C',1,(2,2,0,1)),('C',1,(1,3,4*c.q,1))]+spin*[("C",1,(1,2,c.q,1))])
        self.b,self.B=np.array(val[0],float),np.array(val[1:],float)
        self.M=np.column_stack((b,self.P@self.b,np.ones(3)))
        self.inv=np.linalg.inv(self.M)
        self.S=np.vstack([self.S,np.array(c.trace(g,[(2,(1,1,c.q*4/9,3))]),float)])
        self.T+=np.array([.6,1.,0])
        assert np.allclose(self.P@self.S.sum(0)+self.T,[71.4,73,75])
        if spin:
            self.S=np.vstack([self.S,[4,3,2.5,4]])
            self.T+=np.array([1.2,0,0])
            assert np.allclose(self.P@self.S.sum(0)+self.T,[75.4,77,79])
        self.val=val
def point(k=1,spin=False):
    p=Portal(spin)
    U,I=p.thresh(np.array([[log(k)]]))
    A=obs(np.zeros((1,3)))
    r=p.check(A[0],U[0],I[0])
    v,ok=p.solve(A,U,I,N=64)
    assert ok[0] and max(abs(display(v[0])/display(r)-1))<1e-7
    return display(r)
