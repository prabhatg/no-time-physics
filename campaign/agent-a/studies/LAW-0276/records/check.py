from flint import arb as R,ctx
from z3 import Solver,Reals,RealVal,Or,sat,unsat
ctx.prec=170
def test(name,*constraints,expected=unsat):
    s=Solver()
    s.set(timeout=6000)
    s.add(*constraints)
    ans=s.check()
    print(name,ans)
    assert ans==expected
u,v,w,a,b,c,d=Reals('u v w a b c d')
U,V,W=map(RealVal,['225/16','289/16','481/16'])
# Variables a and b are quotients at a first-mode minimizer, c at a rest minimizer.
cal=[v==V, u<=a, v==a+4*b, w<=a+16*b, v<=u+4*c, 0<=b,b<=1,0<=c,c<=1]
test('one mode slow rival',*cal,b==c,b==RealVal('1/4'),u==a,w==a+16*b,u!=U,expected=sat)
test('saturated slope clock',*cal,w==W,Or(u!=U,b!=1,c!=1))
test('early crossing upper mode',a==U,b==1,u==U+2,d==RealVal('1/4'),
     u>a,u+4*d<V,u+16*d<W,a+4*b==V,a+16*b==W,u!=U,expected=sat)
test('shared speed and range',a==RealVal('15/4'),2*b==a,2*c==a/2,b==c)
test('fixed range time wrap',a==RealVal('15/4'),b==5*a,c==a/2,
     b==10*c,17*a/15+17!=17*b/15)
test('fixed time length wrap',u==U,u+25!=RealVal('25/4')**2)
# Arb direct evaluator and envelope. x=mT/2π, y=mL/2π.
def report(key,*v):print(key,*(a.str(11) for a in v))
x=R(15)/4
y=x/2
def record(label,x,y,c,s):
    g=c*x/y
    a=(x*x+(s*x/y)**2).sqrt()
    b=(x*x+(2*s*x/y)**2).sqrt()
    report(label,x,y,g,a,b,x/y)
    return a,b
first,second=record('canonical',x,y,1,1)
slow=(x*x+3).sqrt()
aa,bb=record('slow',slow,slow/2,1,R(1)/2)
assert abs(aa-first)<R('1e-35') and second-bb>R('.8')
a,b=record('shared',x,y/2,R(1)/2,R(1)/2)
assert abs(a-first)+abs(b-second)<R('1e-35')
for k,xx,yy in [('timewrap',5*x,y),('lengthwrap',x,x/5)]:
    a,b=record(k,xx,yy,1,1)
    assert abs((a-first)-R((a-first).floor()))<R('1e-35')
    diff=abs(b-second)
    report(k+'_heldout_turn_distance',abs(diff-(diff+R(1)/2).floor()))
    assert abs(diff-(diff+R(1)/2).floor())>R('.01')
err=R('.001')
lo=((first-err)**2-4).sqrt()
hi=((4*(first+err)**2-(second-err)**2)/3).sqrt()
report('clock envelope',lo,hi)
assert x-lo<R('.005') and hi-x<R('.005')
report('upper branch x and gap', (x*x+2).sqrt(), (x*x+2).sqrt()-x)
