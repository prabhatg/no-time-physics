from windows import *
# Conditional rest predicts the moving pair. This test never uses input m to construct predictions.
for L in [4,6,8]:
    T=16
    theta,v,u,W,Z,C=scan(L,T,10,16)
    for tilt in [1,1.2]:
        rest=energies(weight(theta,[0,0,0],L,T,u,W,tilt,True))/2
        err=[]
        for n in rays[1:]:
            u0=theta/L
            p=pi*np.array(n)/L
            observed=energies(weight(theta,n,L,T,u,W,tilt,True))
            def pred(c):
                x=(np.cosh(rest)+2)*B(u0,c)[:,None]
                return sum(np.arccosh(x/B(u0+r*p,c)[:,None]-2) for r in [1,-1])
            assert np.max(abs(observed-pred(tilt)))<1e-10
            gap=(observed-pred(1))/observed
            err.append(np.sqrt(W.sum(1)@(gap*gap)))
        printer('conditional',L,tilt,*np.array(err).ravel())
