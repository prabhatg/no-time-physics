"""Exact comparisons and synthetic correlation budget."""
import z3 as z
from flint import arb as A,ctx
import csv
ctx.prec=112
def check(label,claim,*args):
    s=z.Solver()
    s.add(*args)
    out=s.check()
    print(label,out)
    assert out==claim
    if out==z.sat: print(s.model())
P,f,G,c2,W,U,a,b,R,S,d=z.Reals('P f G c2 W U a b R S d')
check('gb causal',z.unsat,P>11,f>0,G>-.001603,c2*(3*(4*P+f)+G)==4*P+f,z.Or(c2<=0,c2>=.333338))
check('old rival overlap at .0077 per f (one-sided budget)',z.unsat,W<.00204,U>.021,a<=.0077,b>=-.0077,W+a-1.46*b==U)
check('old rival overlap at .0078',z.sat,W<.00204,U>.021,a<=.0078,b>=-.0078,W+a-1.46*b==U)
check('3 TeV two-sided .0045',z.unsat,R>.01101,S<.002,d>=R-.0045,d<=S+.0045)
check('3 TeV two-sided .0046',z.sat,R>.01101,S<.002,d>=R-.0046,d<=S+.0046)
# identity for p7 scale variation
L,b0,b1,p3,p50=z.Reals('L b0 b1 p3 p50')
p5=p50+3*b0*p3*L/2
check('g7 logs',z.unsat,5*b0*p5/2+3*b1*p3/2!=5*b0*p50/2+3*b1*p3/2+15*b0*b0*p3*L/4)
with open('sm.csv') as h: data=list(csv.reader(h))[1:]
def err(T):
    t,w,dw,g,*_=map(A,min(data,key=lambda r: abs(float(r[0])-T)))
    e=3*dw*g*A.pi()**2/30
    print('T nearest err_w only',T,float(t),float(e))
    return e
x,y,E=err(700),A('1.46')*err(2000),err(3000)
print('3 TeV improvement',float(E/A('.0045')))
for r in [-1,0,'.95','.99',1]:
    print('synthetic r and sigmaW',r,float((x*x+y*y-2*A(r)*x*y).sqrt()))
print('r for sigma=.01896',float((x*x+y*y-A('.01896')**2)/(2*x*y)))
