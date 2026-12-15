"""Optimize T36 candidate coefficients on LAW-0183 only. Bound on grid as search device."""
from scipy.optimize import linprog
from scipy.special import softmax
from pathlib import Path
import numpy as np,sys
A=np.loadtxt(Path(sys.argv[1])/'rows')
w=softmax(A[:,2]);X=A[:,3:42:3]
def err(Y,w,n):
    t=Y*w[:,None]
    z=(t.sum(0)-t.reshape(-1,n,t.shape[1]).sum(1))/(1-w.reshape(-1,n).sum(1))[:,None]
    return z.std(0)*np.sqrt(len(z)-1)
if __name__=='__main__':
    t=np.arange(13)
    E=np.r_[np.arange(0,3,.001),np.arange(3,16,.01)]
    S=np.maximum(err(X,w,16),err(X,w,32))/np.sqrt(2)
    F=np.cosh(np.outer(E,18-t))/np.cosh(18*E[:,None])
    for i,r in enumerate([np.tanh(18*E)*(E*np.cos(E)+np.sin(E)/2)/(.25+E*E),
                           2*np.tanh(18*E)*np.sin(E)]):
        for sign in [-1,1]:
            # Upper bound on sign*r. Restrict coefficient of K0 to control E>16
            tail=.063 if i==0 else 2.
            G=np.vstack([F,np.eye(13)[0]])
            s=linprog(np.r_[.153*F[962]+3*S,-.153*F[962]+3*S],np.c_[-G,G],-np.r_[r*sign,tail])
            assert s.success
            a=np.round(s.x[:13]-s.x[13:],5)
            a[0]+=.0005
            print(*('%.5f'%(v*sign) for v in a))
