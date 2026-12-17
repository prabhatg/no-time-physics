from flint import arb as A,ctx
# Table 11.4, λ in µm, positive limit, absolute limit, best fit, error, chi²
rows = [
(18,'49.4','39.2','18.9','12','272.27'),
(20,'26.3','21','10.1','6.47','272.34'),
(22,'15.4','12.4','5.91','3.83','272.41'),
(25,'7.90','6.40','3.03','2','272.50'),
(28,'4.51','3.73','1.75','1.17','272.59'),
(32,'2.56','2.08','.963','.661','272.71'),
(35,'1.77','1.45','.663','.464','272.81'),
(40,'1.06','.877','.394','.286','272.97'),
(45,'.699','.585','.257','.194','273.13'),
(50,'.494','.419','.179','.142','273.30'),
(56,'.350','.300','.124','.104','273.49'),
(63,'.251','.218','.0862','.078','273.71')]
def out(tag,*args):
    print(tag,*(v.str(10) for v in args))
def at(x,i):
    for a,b in zip(rows,rows[1:]):
        if a[0]<x<b[0]:
            t=(x/a[0]).log()/(A(b[0])/a[0]).log()
            if i==5:return A(a[i])+t*(A(b[i])-A(a[i]))
            return A(a[i])*(t*(A(b[i])/A(a[i])).log()).exp()
    raise ValueError(x)
import z3 as z
from math import sqrt,pi,log,exp
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
from evolve import kernel,ct
from entropy.late import model
ctx.prec=170
a,b,d,u,v,w,r,s,g,x,y=z.Reals('a b d u v w r s g x y')
def test(name,answer,*args):
 q=z.SolverFor('QF_NRA')
 q.add(*args)
 assert q.check()==answer
 print(name,answer)
 if answer==z.sat:
    print('model',sorted((str(k),str(q.model()[k])) for k in q.model().decls()))
test('spin',z.unsat,a>=b,a>=-b,u>=v,u>=-v,a*u<b*v)
test('entropy',z.unsat,x>0,y>0,(x-y)*s>=0,s*(1/y-1/x)<0)
test('occupation',z.unsat,a>=0,b>=0,(1+a)*(1+b)-a*b<1)
test('thermal',z.unsat,r>0,w>=0,s>=.02677,d==s*r**4+7*w,d<.02677*r**4)
test('rounding',z.sat,r==1,w==0,s==.026772,d==s*r**4+7*w,d<.0268*r**4)
test('balanced',z.unsat,a>=0,b>=0,u>=0,(a-b)*u==b*(1-a),(1+u)*b*(1-a)!=u*a*(1-b))
test('instability',z.unsat,g<=2*s,v>=0,s*(1+2*v)-g*v<s)
test('capped',z.sat,s==1,v==100,g>2*s,s*(1+2*v)==g*v)
# three equal-volume packets centered at p0*(.5,1,1.5).
same=[u+v+w==6,u+2*v+3*w==12,u>=0,v>=0,w>=0]
test('empty',z.sat,*same,v==0)
test('full',z.sat,*same,v==6)
test('moment2',z.unsat,*same,u+4*v+9*w==24,v!=6)
test('rescale',z.sat,x==2,y==3,u==5,s==u*y/x,s*x==y*u)
test('fixed_speed',z.unsat,x==2,y==3,u>0,s==u,s*x==y*u)
F=(A('2.435')*A('.938272')).sqrt()
hc=A('6.62607015e-34')*299792458*10**9/(2*A.pi()*A('1.602176634e-19'))
for count in (1,2):
 for num in ('75','75.5','76'):
    L=1000*hc*F/(A(num)**2*A(count).sqrt())
    mu,sig=at(L,3),at(L,4)
    ll=((mu/sig)**2-((A(1)/3-mu)/sig)**2)/2
    out('range absoluteGap positiveGap fit sigma lnRatio',L,3*at(L,2),3*at(L,1),mu,sig,ll)
    assert 3*at(L,2)>1
g0=(A('1.92')-A(2)/3)/(2*A.pi()*A('137.036')*F*10**9)
out('g CAST BabyIAXO IAXO',g0,A('5.8e-11')/g0,A('1.5e-11')/g0,A('4e-12')/g0)
C=A(4)/7*(A('10.75')/A('106.75'))**(A(4)/3)
out('floor',C)
assert A('.02677')<C<A('.0268')
m=A('9059.32')
D=m*m*F**2*10**18/32
H=(D/3).sqrt()/A('2.435e18')
G=m**3/(32*A.pi()*F**2*10**18)
K=32*A.pi()**2*G*D/(m**4*H)
out('shell K, 2KH/m, 10pctD in width .1 gives 2KH/m',K,2*K*H/m,2*K*H/m)
out('trigger TeV',*((A(q)**2-m*m)/(2*m*1000) for q in [60000,65000,90000]))
# Independent angular and radial reference with adaptive integration.
for t,a in [(1.,2.),(4.,2.),(12.,40.),(80.,30.),(2.,2.)]:
    vals=(ct.c_double*2)()
    x=60000/9059.32;d=x*x-1;j=1.
    kernel(t,a,x,1,.5,j,.02,1.,320,vals)
    r=sqrt(max(0.,d*d-t*t))
    def n(E):return 1/np.expm1(min(E,700.))
    def energy(p):
        E=sqrt(1+p*p)
        def angular(z):
            k=.5*(E*d+p*r*z)
            return (12*x*x*r*(d+t*t/2)*(expit(-k/t)-expit(-(k+E)/t))
                +4*(.08/pi)**2*(1+2*n((E+p*z)/(2*t))))
        return quad(angular,-1,1,epsrel=1.e-8,limit=150)[0]/2
    power=quad(lambda p:p*p*energy(p)*(n(sqrt(1+p*p)/t)-n(sqrt(1+p*p)/a)),0,45*max(t,a),epsrel=2e-7,limit=180)[0]/(2*pi*pi)
    print('direct',t,a,*['%.10g'%v for v in [energy(0),vals[0],power,vals[1]]])
    assert abs(power-vals[1])<.0001*max(1,abs(power)) and abs(energy(0)-vals[0])<1e-7
print('late Q copy h w u early late endpoint50 endpointRun weakLow weakHigh logL_ACT relprec')
for file in ('evolve','extra','split'):
 for line in open(file+'.log'):
    if not line[0].isdigit():continue
    q,j,h,cp,stim,edge,c,hd,acc,ph,w,u,d,*rest=map(float,line.split())
    if acc or ph!=1:continue
    late=model(w,u)
    z=late['Delta']
    ll=-((z+.154)**2-.154**2)/(2*.11**2)
    print(file,int(q),int(cp),int(h),*['%.8g'%b for b in [w,u,d,z,model(w,u,endpoint=50)['Delta'],model(w,u,endpoint=rest[-1])['Delta'],model(w,u,1.5,-.08)['Delta'],model(w,u,3.5,.08)['Delta'],ll,.11/z]])
    if w:print('MeV TprimeAt155 Tat155prime TprimeD TD',*['%.8g'%late[k] for k in ['TprimeAt155','Tat155prime','TprimeD','TD']])
