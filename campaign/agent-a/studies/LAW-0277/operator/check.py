from flint import arb as R,acb as C,ctx
from math import factorial
import z3 as z
import sympy as s
ctx.prec=330
pi=R.pi()
c=pi/24
b=1/(2*pi*R(6).sqrt())
q=R('.01')
N=40
def coeff(j,repair):
    u=1+R(j)/2
    p=3-4*u if repair else R(1)
    dp=-4 if repair else 0
    A=b*pi/2*u.gamma()*c**-u/(4**j*factorial(j)*factorial(j+1))
    h=(u.digamma()-c.log())/4-(R(j+1).digamma()+R(j+2).digamma())/2
    return A*p/2,A*(p*h+dp/4)
plain,fixed=[[coeff(j,repair) for j in range(N)] for repair in [False,True]]
def show(tag,*args):
    print(tag,*(x.str(11) for x in args))
def bound():
    # large arguments use |K1| bound. Integrals of (3+4*t)*s^p*exp(-t)
    def I(p):
        u=(p+R(1))/4
        return u.gamma()*c**-u*(3+4*u)/4
    large=4*pi*b*(I(1)/q+(pi/2).sqrt()*I(R(3)/2)/q**(R(3)/4))
    show('large bound on |k|, |G|',large,large*q**2)
    assert large*q**2<R(1)/4
    rem=sum(q**j*(j*(abs(a)*(4/q).log()+abs(d))+abs(a)) for j,(a,d) in enumerate(fixed[1:],1))+R('1e-90')
    show('small log coefficient, angular remainder',fixed[0][0],rem)
    assert fixed[0][0]+rem<0
    assert fixed[0][1]>-2 and rem<R(".027") and fixed[0][0]<R("-.389")
    tail=R(2000)*N**4*(3*q/4)**N/factorial(N+1)
    assert tail<R('1e-90')
    show('tail for angular or absolute error',tail)
def series(w,cs,cut=False):
    l=C((abs(w)/4).log(),-pi) if cut else w.log()-R(4).log()
    p=d=C(0)
    for a,g in reversed(cs):
        d=d*w+p+a/w
        p=p*w+a*l+g
    return p+1/w,d-1/w**2
def root():
    z=C('-2','.0005')
    for _ in range(8):
        f,d=series(q*q*z,plain)
        z=(z-(q*q*f+R('.5'))/(q**4*d)).mid()
    f,d=series(q*q*z,plain)
    r=R('1e-24')
    box=z+C(R(0,r),R(0,r))
    assert box.imag>0 and abs(q*q*box)<q
    slope=(q**4*d).mid()
    rem=abs(q*q*f+R('.5'))+R('1e-90')+r*abs(q**4*series(q*q*box,plain)[1]-slope)
    assert rem<r*abs(slope)
    print('plain centre',z.str(45),'radius 1e-24')
    show('Rouche ratio, L growth at k=0',rem/(r*abs(slope)),box.sqrt().real)
def shell():
    for E in [10000,100000]:
        for m in ['5e-11','125','173']:
            x=(R(m)/E)**2
            u=4+5*x
            p=(16+8*x+9*x*x).sqrt()
            lo=8*x/(u+p)
            hi=(u+p)/(2*(2+x))
            change=(3*x-x*x)/(4-5*x+x*x)
            assert 0<lo<x and 2<hi<4
            G=q*q*series(C(-q*q*x),fixed,True)[0]
            G+=C(R(0,'1e-90'),R(0,'1e-90'))
            inv=-2*(1+2*G)/((1+G)*(1+4*G))
            assert inv.imag>0
            show('scale m change lightShift heavyMassL finiteChange',R(E),R(m),change,(lo/x).sqrt()-1,hi.sqrt(),inv/x-1)
def controls():
    X,T,U=z.Reals('X T U')
    def test(name,want,*conds):
        solver=z.SolverFor("QF_NRA")
        solver.add(*conds)
        status=solver.check()
        print(name,status)
        assert str(status)==want
    Q=(2+X)*T*T+(4+5*X)*T+4*X
    test('positive-real-root','unsat',X>=0,T>0,Q==0)
    test('complex-pole','unsat',X>=0,U!=0,Q==(2+X)*U**2,2*(2+X)*T*U+(4+5*X)*U==0)
    test('repaired-small-negative-real','unsat',X>=0,T> -z.RealVal(1)/4,2*(1+2*T)+X*(1+T)*(1+4*T)==0)
    test('cancelled-wavefront-negative-residue','sat',T==-5,U*4*T==5*(T+1)*(T+4),U<0)
    test('contact-positive-weight','unsat',T>X,T>0,T*U>=1,T*T*U<=X)
    test('ordinary-heavy-shell','sat',X==0,T==-2,Q==0)
    # Two finite orders, four events each. Equal bottom-to-top counts.
    I=s.eye(4)
    def calc(H):
        H=H/100
        P=lambda a:H*(I+a*H).inv()
        F=-2*(I-P(1)/3-8*P(4)/3)
        assert F*(I+H)*(I+4*H)==-2*(I+2*H)
        return F[3,0]
    a=calc(s.Matrix([[0,0,0,0],[3,0,0,0],[-4,3,0,0],[0,-4,3,0]]))
    b=calc(s.Matrix([[0,0,0,0],[3,0,0,0],[3,0,0,0],[0,3,3,0]]))
    assert a!=b
    print('chain and diamond (equal count)',a,b)
if __name__=='__main__':
    controls()
    bound()
    root()
    shell()
