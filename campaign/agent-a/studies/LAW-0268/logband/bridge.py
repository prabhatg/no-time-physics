"""Perturbation of the certified leading orbit with the matched charged term and gravity."""
from reference import A,S,integrate,ctx,show
pi=A.pi()
G=A('1555848.307');M=A('2.435e18');f=(M*A('.938272')).sqrt()
m=A(32).sqrt()*G**2/f; H=G**2/(A(3).sqrt()*M);h=H/m
source=3*H**2*A('.002030978105')
chi=A('.00041351610496')*source*f/G**4
D=A(125)**2*246**2/8; E=source*M*A(6).sqrt()/4
zeta=(1+E/D).sqrt()-1
d=D/G**4
c=(9*A(100000)**4+12*A(30000)**4+2*A(1100)**4)/(16*pi**2*G**4)
tau=c-2*d*zeta
P=1+tau/2
q=(A('.01755384599')+4*D*zeta*(1+zeta)/(3*f*f*H**2))*f*f/(4*M*M*P)
show('c tau q chi h',c,tau,q,chi,h)
k=A('.35','.0003');e=A('.5')
u,v,w,period=integrate(e,k)
show('lead a b c period ceiling',u.lower(),v.lower(),w.lower(),period.upper())
def rng(a,b):return A(a).union(A(b))
def sym(x):return A(0,x)
# exact D0 as a function of the physical radius x
def residual(x):
    return P*((1-q*x*x/(1+x*x))**2-1)-(d*zeta*(1+zeta)+chi*x)/(1+x*x)**2
pbox=rng('.29','1.71')
xbox=pbox.sqrt().sqrt()
inj=residual(S([xbox,1]))
assert abs(inj[0])<A('1e-20') and abs(inj[1])<A('1e-20')
extra=inj*(S([xbox,1])**4-1)**2
assert abs(extra[1])<A('1e-18') and abs(extra[2])<A('1e-18')
# R via Taylor integral, J via log integral. Stay continuous at the double zero.
def invfn(p):
    ip=1/p.union(A(1))
    R=ip/2
    J=ip
    dd=P+sym('1e-20')-c*R/2
    dy=(P+sym('1e-19')-c*J/4)/dd.sqrt()
    return dd,dy
Dbox,j=invfn(pbox)
show('global D dy/dp',Dbox,j)
assert j>0 and Dbox*A('.71')**2>e
drift=450*3*h
de=rng(0,drift)
Hmin=h*(e-de).sqrt()
vmax=e.sqrt()/4
umax=(A('.71')*(P+c*abs(pbox.log()))*xbox**3/4 + A('1e-18') + 3*h*vmax).upper()
assert umax<A('.3')
ms=(f/M)**2*(6*vmax**2+2*vmax*umax/Hmin)
shear=(A(9)/4+A(9)/2)*h*h
dk=900*h*k**2
show('de dk2 umax MS rescaling',drift,dk,umax,ms,shear)
def phase_cell(a,k=k):
    y0=e.sqrt()*a.cos()
    p0=1+y0
    dbox=Dbox
    for _ in range(2):
        dp=y0*(((1-de/e)/dbox).sqrt()-1)
        p=p0+dp
        assert p>A('.29') and p<A('1.71')
        dbox,dy=invfn(p)
    # actual/frozen time weights from the angular rates
    weight=p0**A('-.75')
    ratio=1/((1+dp/p0)**A('.75')*dy+sym(3*h*weight/2))
    # radial coefficient and correction at fixed physical time
    mass=lambda r:r.sqrt()*(7*r-3)/4
    dr=dp*(7*3*p.union(p0)-3)/(8*p.union(p0).sqrt())
    corr=tau*mass(p)/2-c*p.sqrt()*(16+12*p.log())/64+sym('1e-18')
    base=k*k+mass(p0)
    change=dr+corr+sym(ms+shear+dk)
    err1=abs(ratio-1)
    err2=abs((ratio-1)*base+ratio*change)
    eps=err1.max(err2)
    assert ratio>0
    return weight*ratio, weight*abs(1-base)/2, weight*eps,base+change
for N in [128,512]:
    half=pi/N
    T=mu=err=A(0)
    for i in range(N):
        a=half*(i+rng(0,1))
        time,lognorm,pert,omega=phase_cell(a)
        T+=2*half*time
        mu+=2*half*lognorm
        err+=2*half*pert
    dist=err*(mu+err).exp()
    show('cells T lognorm L1err maperr upper',A(N),T.upper(),mu.upper(),err.upper(),dist.upper())
omega=phase_cell(A(0))[-1]
show('outer omega^2',omega)
assert 1<omega<4 and T<9 and dist<A('.02')
lo=u-abs(dist);lb=v-abs(dist);lc=w-abs(dist)
assert lo>0 and lb>0 and lc>0
show('component gains lower',(lo+4*lb).lower(),(lo+lc/4).lower())
assert lo+4*lb>A('2.3') and lo+lc/4>A('2.3')
assert (-1350*h).exp()>A('.999')
phase=A('.999')*(m/G)**4*A('.349')**2*A('.0006')/(2*pi**2)
vac=phase*((A('2.3')**24/2)**2/4-A('.5'))
anysum=phase*(A('2.3')**48/4-1)
show('vacuum24 arbitrary48',vac,anysum)
assert vac>1 and anysum>2
# Exploratory cone and independent residual budget
a=A('4.5')
show('new gains',(lo+a*lb).lower(),(lo+lc/a).lower())
assert lo+a*lb>A('2.60') and lo+lc/a>A('2.60')
vac=phase*((A('2.60')**19/2)**2/4-A('.5'))
anysum=phase*(A('2.60')**37/4-1)
show('vacuum19 arbitrary37',vac,anysum)
assert vac>1 and anysum>2
r=err+A('.0004')
extended=r*(mu+r).exp()
show('additional L1 stress map error',extended.upper())
assert extended<A('.02')
assert u+4*v-5*A('.02')>A('2.3') and u+w/4-5*A('.02')/4>A('2.3')
# Secondary comparison. True orbit with no expansion, no drift and no metric
# perturbation. Reuse the wider already proved error bounds over a half return.
kall=rng(0,'.56')
T=mu=err=A(0)
for i in range(512):
    a=half*(i+rng(0,1))
    time,lognorm,pert,omega=phase_cell(a,kall)
    T+=half*time
    mu+=half*lognorm
    err+=half*pert
distance=err*(mu+err).exp()
show('frozen charged half lognorm L1 maperr',mu.upper(),err.upper(),distance.upper())
assert distance<A('.00002')
for kl in ['0','.544720','.544730']:
    a,b,cross,dummy=integrate(e,A(kl),half=True)
    show('leading and charged c at k',A(kl),cross,(cross+sym(distance)).lower(),(cross+sym(distance)).upper())
    if kl=='.544730':assert cross>distance
    else:assert cross< -distance
