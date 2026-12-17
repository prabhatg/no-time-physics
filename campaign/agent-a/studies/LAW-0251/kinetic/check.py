from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat,Q
def test(s,*conds,yes=False):
    w=Solver();w.set(timeout=12000)
    w.add(*conds);r=w.check()
    print(s,r)
    assert r==(sat if yes else unsat)
    if yes:print(w.model())
b,c,r,x,y,j,v,w,d,z=Reals('b c r x y j v w d z')
test('cross invariant',x>=0,y>=0,x+y==1,x-y>=0,c>=0,c*c==(x-y)**2,c!=(x-y))
test('standing fields',x==1,y==0,x+y>0,x*y==0,yes=True)
test('incoherent fields',x==y,x+y==1,c==0,x*y>=0,yes=True)
test('rest budget',d>0,v>=d,5*j<=d,w>j,v+w<=d+j)
test('passive floor',b>=0,x>=0,r>0,b+x>=r,r*r==Q(1,2),x*x<=Q(1,3000),b*b<Q(47,100))
test('frozen polarizations',b>=0,r>=0,r*r==Q(1,2),b*b<=Q(7,100),b+x>=r,x*x<=Q(19,100))
test('pulse return',b>=0,b<=Q(235,1000),x>=0,x<=Q(1,1000),b*b+x*x>=Q(56,1000))
test('conducting null',x>0,y>0,x+y==1,x==y,j==x-y,j*j==0,yes=True)
def f(x):return x.str(10,radius=False)
for prec in (128,192):
    ctx.prec=prec
    pi=A.pi(); M=A('2.435e18'); G=A(1500); q=A('.3')
    H=G**2/(A(3).sqrt()*M); g=A('106.75')
    D=pi*pi*g*170**4/30; R=A('1.2')*D
    delta=A(4)/7*g*(A('10.75')/g)**(A(4)/3)
    allow=A('.2')/(delta+A('.2'))
    print(prec,'D R delta maxHidden',*map(f,[D,R,delta,allow]))
    assert A('.065')<allow<A('.066')
    t=A('.1')
    for r in ['.01','.005','.0025']:
        U=G**2*A(2).sqrt()/(M*A(r));s=U/2
        print('r, U, s',r,f(U),f(s))
        for tag,ell,frac in [('standing',A('.7'),2*A('.7').acos()/pi),
                             ('random',A('.25'),A(1))]:
            E=(R*ell).sqrt()*(-t).exp()
            for eff in [A(1),A('.0005')]:
                def ratio(m):
                    return eff*frac*(t/s)*2*m*q*q*E**2/(4*pi**3)*(-pi*m**2/(q*E)).exp()/(2*t*R)
                vals=[ratio(A(m)) for m in range(100,1001,100)]
                assert pi*2*100**2>q*E or ratio(A(100))>1
                assert vals[0]>1 and vals[-1]<1
                print(tag,'eff E lower work/budget at 100:1000',f(eff),f(E),*map(f,vals))
                low,high=100000,1000000
                while high-low>1:
                    m=(low+high)//2
                    if ratio(A(m)/1000)>1:low=m
                    else:high=m
                assert ratio(A(low)/1000)>1 and ratio(A(high)/1000)<1
                print('last failure bracket in MeV',low,high)
        for sigma in [A('1e-6'),A(1),A(170)]:
            leak=U/(2*sigma*H).sqrt()
            if sigma>=1:assert leak**2<A(1)/3000
            cap=1-(1/A(2).sqrt()-leak)**2
            dn=delta*(1-cap)/cap
            if sigma>=1:assert cap<A('.53') and dn>2.5
            print('sigma, max shift, max fraction, min Delta_N',f(sigma),f(leak),f(cap),f(dn))
        critical=U**2/(2*H*(1/A(2).sqrt()-allow.sqrt())**2)
        print('necessary sigma ceiling',f(critical))
        lag=3*pi/4
        b=(lag/10).sin()+A('.0011')
        e=A(-10).exp()+A('.00011')
        w=b*b+e*e
        assert b<A('.235') and e<A('.001') and w<A('.056')
        transfer=1-w
        dn=delta*w/transfer
        endH=H*(lag+A('.001'))/s
        assert endH<A('.02')
        amax=1/(1-endH)
        floor=transfer*R/amax**4/D
        assert floor>1 and dn<A('.2')
        print('H0 delay, lost fraction floor, Delta_N ceiling, visible/D floor',f(endH),f(transfer),f(dn),f(floor))
# Exploratory autonomous latch at a physical electric excess threshold
for prec in [128,192]:
    ctx.prec=prec
    pi=A.pi()
    kfloor=(1-(3*pi/4+A('.001'))*A('.01')*2/A(6).sqrt())**4
    lo=(A('.075')*pi).cos()*kfloor
    assert lo>A('.89')
    b=((1-A('.89'))/2).sqrt()+A('.00105')
    e=A(-10).exp()+A('.000105')
    left=b*b+e*e
    print(prec,'electric floor, redshift, hidden cap',lo,kfloor,left)
    assert left<A('.056') and (1-left)*A('1.2')*kfloor>1
