# Supplement to kinetic/kernel.py. Coherent conditional mean wake, not total power.
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from kinetic.kernel import R,Z,F,ctx,alpha,collision,independent,sol
import numpy as np
def wake(x,t,n):
    g,r=sol(x,t,n)
    d=collision(t,n)
    a=R(x.numerator)/x.denominator
    D=[Z(v,-a) for v in d]
    for l in range(n-1,1,-1):
        D[l-2]+=(a*alpha(l))**2/D[l-1]
    v=[1/D[0]]
    for l in range(2,n):
        v.append(-Z(0,a*alpha(l))*v[-1]/D[l-1])
    mag=sum(abs(z)**2 for z in v[::2]).sqrt()
    diss=sum(w*abs(z)**2 for z,w in zip(v,d))
    assert (diss-g.real).contains(0)
    term=8*a*a/15
    g=g.real+R(0,r.upper())
    est=term*(mag+R(0,r.upper()))**2
    assert est<term*g*28/5 and est>term*g*g
    vv=independent(x,t,n)
    assert abs(float(est)-float(term)*np.sum(abs(vv[::2])**2))<1e-10
    return est,g,est/(term*g)
for x,n in [(F(1,10),25),(1,60),(10,160),(100,520)]:
    for t in [F(1,10),F(4,5)]:
        print('x,channel,conditional wake power,thermal response,reduced ratio',x,t,*[v.str(10) for v in wake(x,t,n)])
# Scalar OU square pulse in relaxation units h'= -h + 1 + sqrt(2) noise.
for u in [R('0.1'),R(1),R(10)]:
    m=u-1+(-u).exp()
    cold=2*m-(1-(-u).exp())**2
    assert 0<cold<2*m
    print('width,b,stationary v/b,cold v/b',u.str(9),m.str(9),2,(cold/m).str(9))
