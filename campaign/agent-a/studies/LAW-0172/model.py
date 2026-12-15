"""Conditional first-order inflation + sudden reheating, certified arithmetic in prescribed formulas."""
from flint import arb as A,ctx
ctx.prec=360
P=A.pi()
C=A(299792458)
M=A('2.435e18')
hb=A('6.582119569e-25')
ell=hb*C/M
mpc=A('3.085677581491367e22')
H0=67360/mpc
g=A('106.75')
end=1+2/A(3).sqrt()
pivot=C/40/P/mpc
def show(key,*xs):print(key,*[A(x).str(12) for x in xs])
def root(fn):
    lo,hi=end,A(200)
    assert fn(lo)<0 and fn(hi)>0
    for i in range(145):
        mid=((lo+hi)/2).mid()
        if fn(mid)<0:lo=mid
        else:assert fn(mid)>0;hi=mid
    return lo.union(hi)
def N(y):return 3*(y-end-(y/end).log())/4
def eps(y):return 4/(3*(y-1)**2)
def match(y,As):
    mass=M*(32*P**2*As*eps(y)).sqrt()/(1-1/y)
    rate=mass**3/(48*P*M**2)
    H=mass*(1-1/y)/2
    HE=mass*(1-1/end)/2
    temp=(90/(P**2*g)).sqrt().sqrt()*(M*rate).sqrt()
    ar=A('2.7255')*A('8.617333262e-14')/temp*(A('3.91')/g).root(3)
    ae=ar*(rate/HE).root(3)**2
    return H,mass,rate,temp,ar,ae,ar*rate/(2*P*hb),ae*HE/(2*P*hb),N(y)-(ae*H/(2*P*hb*pivot)).log()
for lA in ['3.030','3.058','3.044']:
    As=A(lA).exp()/10**10
    y=root(lambda z:match(z,As)[-1])
    H,mass,rate,temp,ar,ae,fr,fe,res=match(y,As)
    assert res.contains(0)
    e=eps(y)
    ns=1-6*e+2*e*(2-y)
    show('logAs,y,N,As,ns,r,m,fr,fe',lA,y,N(y),As,ns,16*e,mass,fr,fe)
show('ell,H*,Gamma,Treh,ar,ae',ell,H,rate,temp,ar,ae)
S=8*P**2*M**2/H**2
assert (S*As*e).contains(1)
a=A(3).sqrt()/10
c=2*P/a
F=A('1.17102')
show('S,b,var,Pt,c,cF,snapshot_ratio,rho_required',S,2*e*S,4*e*S,16/S,c,c*F,c*F/(4*e),1-2*e/(c*F))
def db(z):return z*(z.exp()+1)/(z.exp()-1)
for z in [A(1),A(2),c]:
    J=next(j for j in range(1,201) if db(z/j)<A('2.028'))
    assert db(z/(J-1))>A('2.028')
    show('mark,db,ratio,min_J',z,db(z),db(z)/2,J)
show('global rms,eV^4',A('2.5e-11')/A('.69991')/(3*A('.12911').sqrt()))
# power coefficient Sh=P_t K transfer/f^3
K=ar**4*(rate/hb)**2/(16*P**2)
ptmax=mass**2/(2*P**2*M**2)
def spec(f):
    if f>fe:return None
    def func(y):return N(y)-(ae*mass*(1-1/y)/(4*P*hb*f)).log()
    # upper bracket has pivot input uncertainty, use fewer well separated steps
    lo,hi=end,A(200)
    assert func(lo)<0 and func(hi)>0
    for _ in range(105):
        mid=((lo+hi)/2).mid()
        if func(mid)<0:lo=mid
        else:assert func(mid)>0;hi=mid
    z=lo.union(hi)
    u=f/fr
    x=2*u
    D=3*(x.sin()-x*x.cos())/x**3
    Dx=3*(x.sin()/x-D)/x
    tr=(u*D)**2+(D+u*Dx)**2
    pt=ptmax*(1-1/z)**2
    sh=pt*K*tr/f**3
    assert f*tr<16*fr and sh>0
    return N(z),tr,sh,sh.sqrt(),(2*P*f)**4*sh/15
freq=['.003','100','10000','20000','675000','1000000','1350000','2000000','15000000','15600000','17845000','35690000']
for f in freq:
    v=spec(A(f))
    if v:show('Hz,Nexit,T,Sh,ASD,S_A',f,*v)
    else:print(f,'above exit band')
show('LPF acceleration ASD',A('.376')*spec(A('.003'))[-1].sqrt())
for f in ['10000','675000','17845000']:
    v=spec(2*A(f))
    show('Hz,ideal one-axis quanta/h',f,3600*v[-1]/(8*(2*P*A(f))**2) if v else 0)
show('max energy eV, f-sum W/kg',2*P*hb*10**9*fe,A('1e-18')*(2*P)**4*ptmax*K*16*fr/24)
for L in map(A,[4000,39,5]):
    W=4*P*(L/ell)**2
    V=(c/2).sqrt()*ell/(P*L)
    bound=685*ell/(4*a*a*W*C)
    floor=C/(4*P*L)
    show('L,area fractional variance,PSD ASD bound,B variance,white ASD,Omega floor',L,F/(4*a*W),bound.sqrt(),V,(V*L/C).sqrt(),2*P**2*floor**2/(3*H0**2)*V*2)
show('half wavelength,EM L,T,TT L,T',C/35690000,3/P**2,-3/(2*P**2),45/P**4, A(15)/8*( -2/P**2 + A(9)/P**4))
