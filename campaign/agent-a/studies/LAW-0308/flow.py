"""Linear transverse probe, lattice units. Numerical profiles, Arb thermodynamics."""
from flint import arb as A,ctx
import numpy as np
from math import sin,cos,pi,exp
from orders import marks
ctx.prec=160
N=128
j=np.arange(N)
def profile(r):
    x=r**j
    return x/np.linalg.norm(x)
def log(*xs):
    print(*(format(x,'.8g') if isinstance(x,(float,np.floating)) else x for x in xs))
for p in [0.,.01,.05,.1,.2,.5,pi]:
    for k in [.25,1.]:
        t=4*k*sin(p/2)**2
        flow=np.exp(-t*j)
        log('field',p,k,*flow[[0,63,64,127]])
        for r in [0.,.5,.9,1-cos(p/2)]:
            if r>.999:continue
            x=profile(r)
            near=flow@x**2;far=flow@x[::-1]**2
            def value(rev):
                return sum(exp(-t*(127-i if rev else i))*r**(2*i) for i in range(N))/sum(r**(2*i) for i in range(N))
            assert abs(value(0)-near)<1e-12 and abs(value(1)-far)<1e-12
            log('envelope',p,k,r,near,far,far/near)
    r=1-cos(p/2)
    T=r*np.eye(N)-np.eye(N,k=1)
    u,s,v=np.linalg.svd(T)
    if r<.999:
        x=profile(r)
        assert abs(x@v[-1])>1-1e-12 and abs(x[::-1]@u[:,-1])>1-1e-12
        assert np.linalg.norm(T@x)<1e-12
        log('wall',p,r,sin(p/2),r**N*x[0])
    else:log('delocalized',p,s[-1])
for g in ['106.75','61.75','10.75']:
    for n in [1,3,16,48]:
        d=n*(A('10.75')/A(g))**(A(4)/3)
        print('extra and with distinct X',g,n,d.str(10),(d+A('.14055')).str(10))
# Uniform, shearless, parallel initially, full affine thickness = 1.
for f in [0,1,2,4]:
    t=(A(f)/100).sqrt()
    print('stress share',f,'/4 radius',(t.cos()).str(10))
# Layer-0 link counts on the same tail size. Tail projected on tail only.
for n in [4,8,16,32]:
    print('links',n,marks(tuple((1<<i)-1 for i in range(n)))[0],marks((0,)*n)[0])
for moments in [1,2,4]:
    z=(A(moments)/100).sqrt()
    clock=(3*(1-z*z.cos()/z.sin())/(z*z)).sqrt().sqrt()
    print('fraction',moments,'/4 fourth-root clock and transverse radius',clock.str(11),z.cos().str(11))
# Pulse restricted to the invisible tail. Finite signed kernel and inverse,
# first two off-diagonals, at the inherited rounded U. No spectral fit.
c=A(6).sqrt()/(2*A.pi());D=A(6).sqrt()/4;U=A('0.344043410837')
for r in [2,4,8]:
    b=1/(2*A.pi()*A(6).sqrt()*r*r)
    g1=(1+c*U)*3*b
    g2=-(1+c*U)*4*b-c*U*U*(3*b)**2/2
    k1=-g1/D**2;k2=g1*g1/D**3-g2/D**2
    assert g1>0 and g2<0 and k1<0 and k2>0
    print('chain response',r,*[v.str(11) for v in (g1,g2,k1,k2)])
