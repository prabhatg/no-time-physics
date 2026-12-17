from flint import arb as R,ctx
import z3 as z
ctx.prec=168
A,B,a,b,t,X,J,C,L,y=z.Reals('A B a b t X J C L y')
def query(name,*facts,want=z.unsat):
    q=z.SolverFor('QF_NRA')
    q.add(*facts)
    r=q.check()
    print(name,r)
    assert r==want
core=[a>0,b>a,X>0,J>0,B<0,2*(b-a)*X==(2-t)*J,C==J-2*b*X+B*b*b]
query('cold with unbounded radiation coefficient',*core,t==1,C>=0)
query('moderate-pressure exclusion',*core,1<=t,t<2,a>=(t-1)*b,C>=0)
query('stronger pressure bound',*core,1<=t,t<2,-B*(b-a)>(t-1)*X,2*a>=t*(t-1)*b,C>=0)
query('extreme lapse at finite pressure',*core,t==1.1,b==1,a==.01,A*11==5,B==-.06,
    X==A+B*(b-1),J==1+2*A*(b-1)+B*(b-1)**2,-B*(b-a)>(t-1)*X,C>0,want=z.sat)
reg=[C<0,B<0,y>0,C*y*y+2*L*y+B>0]
query('compact regular scale bounds',*reg,z.Or(2*L*y<=-B,-C*y>=2*L,L<=0))
query('different link can have unbounded ratio',y>10000,A==B,B==0,1-2*A+B>0,want=z.sat)
p=R('.0086543123993')
c=p/(1-2*p)
def bound(A,B):
    C=1-2*A+B
    L=A-B
    s=(L*L-C*B).sqrt()
    lo,hi=-B/(L+s),(L+s)/(-C)
    def f(y):return C*(y**3-1)+3*L*(y*y-1)+3*B*(y-1)
    def g(y):return 3*C*(1-1/y)+3*L*(1-1/y**2)+B*(1-1/y**3)
    X=2*c*f(hi)
    rate=(X/3).sqrt()/lo
    density=X/lo**2+g(hi)
    print('A B ylo yhi fmax Hcap rhocap',*[float(v) for v in (A,B,lo,hi,f(hi),rate,density)])
    assert lo>0 and hi>lo and f(hi)>0
    return rate,density
h,r=bound(R(1),R(-1))
assert h<.312 and r<1.2
bound(R(1)/4,R(-4))
# b=1, a=epsilon, B= -epsilon. As epsilon decreases the allowed y interval widens.
for n in [10,100,1000,10000]:
    eps=R(1)/n
    bound(1/(2*(1-eps)),-eps)
