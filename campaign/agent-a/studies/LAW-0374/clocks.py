"""Matched-line transfer. Synthetic drift and retrospective comparison."""
from flint import arb as R, ctx
ctx.prec=192
one=R(1)
g=R(2)/9
def out(k,*vs):
    print(k,*(x.str(11) for x in vs))
def same(x,y):
    assert (x-y).contains(0) and abs(x-y)<R('1e-42')
def masses(a,z):
    A=R(a)
    u=1-2*z/A
    s=A**(one/3)
    f=R('.00055')*z/A
    q=g+(1-g)*(R('.093')-R('.036')/s-R('.020')*u**2
              -R('.00014')*z*(z-1)/(A*s)+R('.0017')*u+f)
    return (q-f)/(1-f),f
sr=masses(88,38)
rb=masses(87,37)
pot=masses(41,19)
for label,(q,f) in zip(('Sr','Rb','K'),(sr,rb,pot)):
    out(label+' q_nuc f slope_V slope_Q',q,f,(1-q)/2,(1-q)*(1-f))
    assert R('.34')<(1-q)/2<R('.39')
    assert R('.68')<(1-q)*(1-f)<R('.78')
def lines(y,c):
    def level(n):
        t=n+one/2
        return y*t-R('.01')*(y*t)**2+c*(y*t)**3
    return [level(n)-level(0) for n in (1,2,3)]
def read(y,c,fix=False):
    l,m,n=lines(y,c)
    return 3*l-m+(R(23)/24*(n-3*m+3*l) if fix else 0)
def pred(y,ref,sp):
    q,f=sp
    x=(y**2)**((1-q)/(1-ref[0]))
    return x/(1+f*(x-1))
def actual(sigma,sp):
    q,f=sp
    E=sigma.exp()
    # Optical kick frequency locked to E. Output is recoil divided by E.
    return (E**2/((1-f)*(q*sigma).exp()+f*E))/E
for sigma in (R('1e-6'),-R('1e-6')):
    y=((1-sr[0])*sigma/2).exp()
    v=read(y,R(0))/read(one,R(0))
    same(y,v)
    a,b=[actual(sigma,s) for s in (sr,rb)]
    out('sigma V-1 QSr-1 QRb-1 diff',sigma,v-1,a-1,b-1,b-a)
    assert abs(b-a)>R('1e-13')
    for sp,t in ((sr,a),(rb,b)):
        same(pred(v,sr,sp),t)
        same(actual(sigma,(one,sp[1])),one)
        same(t*(one/t.sqrt())**2,one)
    c=R('.0001')
    naive=read(y,c)/read(one,c)
    fixed=read(y,c,True)/read(one,c,True)
    diff=pred(naive,sr,sr)-a
    out('cubic residual, corrected, hiding optical detuning',diff,pred(fixed,sr,sr)-a,one/a.sqrt()-1)
    assert abs(diff)>R('1e-10')
    same(fixed,v)
    same(pred(fixed,sr,sr),a)
print('published inputs transformed, uncertainties conditional')
qp=g+(1-g)*(R('.048')-R('.0017'))
kp=1-qp
kk=1-(87*pot[0]+41*rb[0])/128
out('Kp KKRb KRb raw frequency coefficient',kp,kk,-14890*kk)
def data(x,e,s):
    return R(x)/s,R(e)/abs(s)
sf=data('-3.8e-14','5.6e-14',-kp)
kr=data('.30e-14','1e-14',kk)
mu=data('-8e-18','36e-18',-kp)
raw=data('-31e-18','34e-18',-kp)
for label,d in zip(('SF6','KRb','Yb mu','Yb raw fixed g_Cs'),(sf,kr,mu,raw)):
    out(label+' sigma drift/yr, uncertainty',*d)
for name,x,y in (('SF6-KRb',sf,kr),('KRb-Yb(raw)',kr,raw),('SF6-Yb(raw)',sf,raw)):
    z=(x[0]-y[0])/(x[1]**2+y[1]**2).sqrt()
    out(name+' z',z)
    assert abs(z)<1
solar=R('.26')
k=2*solar*kp
amp=R('1.65e-10')
out('perihelion amplitude per d^2, conservative |d| ceiling',k*amp,
    ((R(7)+R('1.96')*72)*R('1e-18')/(amp*k)).sqrt())
out('d=1e-6 amplitudes Yb/Cs, V, Q_Sr',k*amp*R('1e-12'),
   -(1-sr[0])*solar*amp*R('1e-12'),-2*(1-sr[0])*(1-sr[1])*solar*amp*R('1e-12'))
