"""Arb bounds and adversarial checks. Fixed published values, fm and MeV."""
from flint import arb as R,ctx
from math import factorial
import z3 as z
ctx.prec=256
def p(label,*values):
    print(label,*(v.str(11,radius=False).rstrip('0').rstrip('.') if 'e' not in v.str(11,radius=False) and '.' in v.str(11,radius=False) else v.str(11,radius=False) for v in values))
def box(y):return y.lower(),y.upper()
mn,mp,M,hc,Bobs=map(R,['939.56542194','938.27208943','2.435e21','197.32698046','2.224575'])
mu=mn*mp/(mn+mp)
alpha=mn*mp/(8*R.pi()*M**2)
g=alpha/3
K=hc**2/(2*mu)
limit=mu*(alpha+g)**2/2
p('mu, Gmnmp, Emax, Emax/B, required coupling ratio',mu,alpha,limit,limit/Bobs,(Bobs/limit).sqrt())
assert limit < R('1.46044e-74') and limit/Bobs < R('6.57e-75')
for m in ['6.3','13.4','20']:
    mMeV=R(m)*R('1e-9')
    v=2*mu*g/mMeV
    p(m+'meV radial scalar-only bound',v)
    assert v<R('3e-28')

def invert(s,f):
    # sigma in barns, f in fm using Babenko-Petrov convention
    D=((100*s/R.pi()-f*f)/12).sqrt()
    return f/2+D,f/2-3*D,f/2-D,f/2+3*D
for label,s,ds,f,df in [('Houk','20.436','.023','-3.756','.009'),('Dilg+interferometry','20.491','.014','-3.7384','.002')]:
    a,b,c,d=invert(R(s),R(f))
    p(label+' (at,as) plus then minus',a,b,c,d)
    assert (R.pi()*(3*a*a+b*b)-100*R(s)).contains(0)
    assert (3*a+b-2*R(f)).contains(0)
    assert (R.pi()*(3*c*c+d*d)-100*R(s)).contains(0)
    assert (3*c+d-2*R(f)).contains(0)
    lo=K/a**2
    r=2*((Bobs/K).sqrt()-1/a)*K/Bobs
    p('Bzero, Bzero/B, r fitted at zero shape',lo,lo/Bobs,r)
    band=invert(R(s,ds),R(f,df))[0]
    p('input rectangle at then Bzero',*box(band),*box(K/band**2))
    assert 5.39<band and band<5.44 and K/band**2<R('1.44')
    if label=='Houk':triplet=a

def root(f,L,U,steps=125):
    assert f(L)<0 and f(U)>0
    for _ in range(steps):
        x=(L+U)/2
        if f(x)>0:U=x
        else:
            assert f(x)<0
            L=x
    return L.union(U)
for fac in [R(1)/4,R(1)/2]:
    x=root(lambda x: x*(1/fac-1)+x.tan(),R('1.58'),R('3.14'),165)
    y=root(lambda y:y-x*y.sin(),R.pi()/2,x,96)
    radius=triplet*fac
    assert (radius*(1-x.tan()/x)-triplet).contains(0)
    assert (y/y.sin()-x).contains(0)
    B=K*(x*x-y*y)/radius**2
    p('R x y V0 Bwell Bwell/B',radius,x,y,K*x**2/radius**2,B,B/Bobs)
    if fac<R('.4'):Bsmall=B
    else:assert B>Bsmall

# Riccati comparison envelopes for the scalar-only tail outside b.
C=2*mu*g/hc
b=R(3)
A0,B0=-1/R('5.42'),R('.875')
k=R('.001')
eps=R('1e-16')
D=R(10000)
a=abs(A0)+eps
for m in ['6.3','13.4','20']:
    q=R(m)*R('1e-9')/hc
    I=[-(-q*b).ei()]+[R(factorial(i-1))*(-q*b).exp()*
        sum((q*b)**j/factorial(j) for j in range(i))/q**i for i in range(1,5)]
    Amax=C*(I[0]+2*a*I[1]+a*a*I[2])
    assert Amax<eps
    A1=-C*(I[0]+2*A0*I[1]+A0*A0*I[2])
    dAerr=C*eps*(2*I[1]+2*a*I[2])
    A=A0+A1+R(0,dAerr)
    da=-1/A+1/A0
    B1=-2*C*(B0*I[1]+(A0*B0-R(1)/2)*I[2]-2*A0*I[3]/3-A0*A0*I[4]/6)
    # |B-B0|<=D while inside bootstrap, A deviates at most eps
    dBerr=2*C*(D*I[1]+(a*D+eps*abs(B0))*I[2]+2*eps*I[3]/3+2*a*eps*I[4]/6)
    Bmax=2*C*((D+abs(B0))*(I[1]+a*I[2])+I[2]/2+2*a*I[3]/3+a*a*I[4]/6)
    assert Bmax<D and dBerr<abs(B1)*R('1e-13')
    dr=2*(B1+R(0,dBerr))
    p(m+'meV q, da, dr, dr_error_ceiling, phase ceiling, energy ceiling',q,da,dr,2*dBerr,C*I[0]/k,g*hc/b)
    assert dr>R(12) and dr<R(1300) and abs(da)<R('1e-17') and C*I[0]/k<R('2.12e-34') and g*hc/b<R('1.30e-37')
    assert 1-2*(2*B0+dr)/(-1/A)<0

def check(label,*cs,sat=False):
    S=z.SolverFor('QF_NRA')
    S.add(*cs)
    out=S.check()
    assert out==(z.sat if sat else z.unsat)
    if sat:
        witness=S.model()
        assert all(z.is_true(witness.eval(statement,model_completion=True)) for statement in cs)
    print(label,out)
a,b,f,r,x,y,h,t,u,w,d=z.Reals('a b f r x y h t u w d')
check('gravity over target',x>0,x<470,y>0,y<8*z.Q(1,10**39),x*y*y>=4)
check('no scalar-only binding',x>=0,y<=x*z.Q(3,10**28),x-y<0)
check('alternate spin assignment',a!=b,3*a+x==3*b+y,3*a*a+x*x==3*b*b+y*y,a>0,b<0,x<0,y>0,sat=True)
check('L0 target excluded',a>=z.Q(539,100),42>=h,h>0,h>=2*a*a)
check('spurious threshold pole loss',a>5,a<6,r>=12,2*a*x==2+a*r*x*x)
check('same scattering length variable pole',a==5,r==1,x>0,y>0,x!=y,a*x==1,2*a*y==2+a*r*y*y,r*y<1,sat=True)
check('shape ambiguity',a==5,r==1,x>0,y>0,x!=y,2*a*x==2+a*r*x*x,2*a*y==2+a*r*y*y-2*a*h*y**4,h==z.Q(1,2),r*x<1,r*y<1,sat=True)
# Separable C0 with a sharp relative-momentum cutoff
for L in map(R,['100','120','140','500']):
    Cinv=mu*hc/(2*R.pi()*triplet)-mu*L/R.pi()**2
    gamma=root(lambda h:2*h*(L/h).atan()/R.pi()-hc/triplet,R(1),R(500))
    E=gamma**2/(2*mu)
    assert Cinv<0
    p('cutoff C0(MeV^-2) gamma(MeV) B(MeV) B/Bobs',L,1/Cinv,gamma,E,E/Bobs)
gamma=(2*mu*Bobs).sqrt()
p('fitted cutoff MeV',gamma*(R.pi()*hc/(2*gamma*triplet)).tan())
# Exploratory after noticing agreement at 140 MeV. Same C0, ∫F² dk and scattering length.
for L in map(R,['140','139.57039']):
    A=hc/triplet
    Lg=2*L/R.pi().sqrt()
    Ly=4*L/R.pi()
    gs=root(lambda x:2*x*(L/x).atan()/R.pi()-A,R(1),R(160))
    gg=root(lambda x:x*((x/Lg)**2).exp()*(x/Lg).erfc()-A,R(1),R(160))
    gy=Ly*(1/(1-2*A/Ly).sqrt()-1)
    assert gs<gg and gg<gy
    assert abs(gs**2/(2*mu*Bobs)-1)<R('.01') and gg**2/(2*mu*Bobs)>R('1.2')
    p('same C0 L B_sharp B_Gauss B_Yamaguchi',L,gs**2/(2*mu),gg**2/(2*mu),gy**2/(2*mu))
