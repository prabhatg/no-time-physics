from flint import arb,ctx
import numpy as np
from numpy.polynomial.chebyshev import chebval
ctx.prec=240
def polynomial(q,n,s):
    v=np.ones(n+1)
    for i in range(1,n+1):v[i]=q*(i-1-s)/i*v[i-1]
    p=np.correlate(v,v,'full')[n:]
    p[1:]*=2
    return p*(1+q)**(-2*s)
for r in ('.95','.99','.9999'):
    t=(1-arb(r)**2).sqrt();q=(1-t)/(1+t)
    a=1/t.sqrt()
    for n in (2,8,32,128,512):
        tail=q**(n+1)/(1-q)
        # a relative error on each complex factor
        da=tail*(1+q).root(4)
        db=tail/(1-q).root(4)
        f=da*(2+da);g=db*(2+db)
        e=f+g+f*g
        F=((f+(1+f)*e)**2+g*g+(1+a*a)*e*e).sqrt()
        bound=2*F+F*F
        u=np.linspace(-1,1,4097)
        A=chebval(u,polynomial(float(q),n,-.25))
        B=chebval(u,polynomial(float(q),n,.25))
        aa=(1-float(r)**2*(u+1)/2)**(-.25)
        P=A*B-1
        f1,f2=A*(1-P)/aa,P/aa
        g1,g2=-P*aa,B*aa
        x=f1*f1+f2*f2;y=g1*g1+g2*g2;z=f1*g1+f2*g2
        assert abs(x*y-z*z-1).max()<1e-10
        err=(x+y-2+np.sqrt((x-y)**2+4*z*z))/2
        assert err.max() < float(bound)+1e-10
        print('r n q bound gridMax pass',r,n,q.str(8),bound.str(9),'%.8g'%err.max() if err.max()>1e-11 else '<1e-11',bound<arb('.01'))
