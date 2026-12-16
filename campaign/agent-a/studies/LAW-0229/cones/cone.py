from flint import arb as A,ctx
import z3 as z
ctx.prec=180
def fmt(*values):
    return ' '.join('%.10g'%float(v) for v in values)
def test(label, *cs, sat=False):
    s=z.Solver()
    s.add(*cs)
    verdict=s.check()
    print(label,verdict)
    assert verdict==(z.sat if sat else z.unsat)
    if sat:
        w=s.model()
        print(' '.join('%s=%s'%(x,w[x]) for x in sorted(w,key=str)))
a,b,c,m,p,q,r,d=z.Reals('a b c m p q r d')
# Normalize incoming dust M to one for these seven checks.
cut=[p==(1-2*a)**2,q==(1-2*b)**2,m==1-2*c,m>0,m*m==p*q]
test('single full transfer', m>0, m==1-2*a,a>=z.Q(1,2))
test('two positive rises',*cut,8*a==1,8*b==1,c==a+b)
test('opposite rises',*cut,8*a==1,8*b==-1,c==a+b)
test('one silent arm',*cut,8*a==1,b==0,c==a+b,sat=True)
test('dust repair',*cut,8*a==1,8*b==1,sat=True)
# m is repaired matter, d the increase relative to the repaired vacuum.
# r dust and 3d radiation in the identical rest stress rival.
bath=[*cut,d==a+b-c,d>=0,r>=0,r+4*d==m]
test('isotropic bath',*bath,8*a==1,8*b==1,sat=True)
test('kinetic bath fails',*bath,8*a==1,8*b==-1)
y=A('.7210138631')
M=y/A('.685')-y
s=A('.01')
N=A('.1230803430709')/A('1.1776e-61')**4
k=(1+s)/(1+2*s)
l,h=A('.035'),A('.075')
epsilon=A('.0001')
minM=M-4*h
assert minM>0 and y-2*h>0 and y+2*h<y+M
# Observe lower and upper rectangle absolute bounds, regardless of sign.
shift=2*l*l/M-(1-k)*2*h
err=4*epsilon+2*((4*h*epsilon+4*epsilon**2)/(M-epsilon)
                    +h*h*epsilon/(M*(M-epsilon)))
print('M, minimum M(raw), minimum shift, error allowance',fmt(M,minM,shift,err))
assert shift-err>A('.005') and err<A('.005')
# For the negative and positive bands each arm remains strictly subcritical.
Phi=lambda x: (1+(x/A(2).sqrt()).erf())/2
poisson=A(4000100)/(N*s).sqrt()+20*(-A(49)**2/3).exp()
def prob(l,h):
    z=lambda a: (a*(1+s)+y*s)/s.sqrt()
    return Phi(z(h))-Phi(z(l))-poisson
neg,pos=prob(-h,-l),prob(l,h)
rate=(neg+pos)**2
print('Poisson allowance per interval, negative, positive, qualifying pair',fmt(poisson,neg,pos,rate))
assert rate>A('.01')
n=5000
gap=A('.98')*rate
# one-sided existing midpoint test
print('upper error bound each side; midpoint',fmt((-n*gap*gap/2).exp(),A('.01')+gap/2))
assert (-n*gap*gap/2).exp()<A('.05')
