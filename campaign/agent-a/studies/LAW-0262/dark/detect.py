from flint import arb as A,ctx
import z3 as z
ctx.prec=180
m=A(1100);S=A(1555850);v=A(246);G=A('1.166379e-5')
pi=A.pi();bar=A('6.5821196e-25')
cm=A('3.89379e-28')
def out(name,*nums):print(name,*(i.str(10) for i in nums))
def mu(b):return m*b/(m+b)
mn=A('.939')
sig=G**2*mu(mn)**2/(2*pi)*cm
out('Z neutron, Xe131 equivalent',sig,sig*((77-54*(1-4*A('.231')))/131)**2)
def dm(Ano,speed):
    return mu(A('.9315')*Ano)/2*(speed/A('299792.458'))**2
for i in [56,131,136,184]:
    out('max keV '+str(i),*(dm(i,n)*10**6 for n in [800,900,1650]))
for y in [A('.16'),A('.32')]:
    z2=(v*y)**2/2
    d=z2/S
    def bracket(sign):
        def p(u):
            x=sign*m-u
            return (x*x-m*m)*(x-S)-x*z2
        a,b=A(0),d
        for i in range(90):
            u=(a+b)/2
            if sign*p(u)>0:b=u
            else:a=u
        assert sign*p(a)<0 and sign*p(b)>0
        return a.union(b)
    e=bracket(1);f=bracket(-1)
    split=e+f
    x=m-e
    gh=abs(2*x*z2/(v*(2*x*(x-S)+x*x-m*m-z2)))
    si=mu(mn)**2/pi*(gh*A('.30')*mn/(v*125**2))**2*cm
    out('y shift+,shift-,split keV,gh,sigmaH',y,e*10**6,f*10**6,split*10**6,gh,si)
    # 3 light neutrinos, vector transition, illustrative dipole
    dip=A('.31')*A('.65')**2/(16*pi**2*m)
    out('nu seconds, dipole seconds, dipole_for_1s, sqrt(dMH2)',bar*20*pi**3/(G**2*split**5),bar*pi/(dip**2*split**3),(bar*pi/split**3).sqrt(),y*S/(8*pi**2).sqrt())
    assert split>dm(136,800)
    if y<A('.2'):assert split<dm(56,1650) and split<dm(136,900)
    else:assert split>dm(136,1650) and split>dm(184,900)
    out('max Z axial imbalance',abs(1-(m/x)**2)/(1+(m/x)**2+z2/(S-x)**2))
out('Bullet weak scale cm^2/g and l=0 8pi cap at v=3000',
    G**2*m*m/pi*cm/(m*A('1.78266e-24')),8*pi/(m*A('.01')/2)**2*cm/(m*A('1.78266e-24')))
# radiation era free-stream upper (given kinetic decoupling 1 MeV)
T=A('.001');a=A('2.35e-13')/T
out('comoving free stream to equality, Mpc',(3*T/m).sqrt()*a*(A('.000294')/a).log()*299792/(A('67.4')*A('9.2e-5').sqrt()))
def check(n,ans,*c):
    q=z.Solver();q.add(*c)
    assert q.check()==ans
    print(n,ans)
l,b,s,h,F,z1=z.Ints('l b s h F z1')
base=[F==1,h==0,F+l+b==0]
check('number',z.unsat,l==1,b==-1,h==0,2*(l+h)==0)
check('Majorana',z.sat,*base,2*s==0,l+h+s==0,l==0,b==-1)
check('PQsame',z.unsat,*base,2*s==0,l+h+s==0,b==l)
check('parity',z.unsat,z1==1,z1%2==0)
check('twoOdd',z.sat,z1==2,z1%2==0)
d,t,x=z.Reals('d t x')
check('treeIdentity',z.unsat,t!=0,x>0,x*x-t*t==0,x*x-t*t+d*x==0,d>0)
