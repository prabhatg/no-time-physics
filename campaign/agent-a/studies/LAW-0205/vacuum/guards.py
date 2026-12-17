from fractions import Fraction as F
from sympy import Symbol, Poly, Rational, diff, expand
import z3 as z

X=[F(2)**i for i in range(-1,4)]
S=[64,0,84,0,2]
D=[0,64,0,11,0]
C=[s-2*d for s,d in zip(S,D)]
G=[s*(1-6*xi)+d for s,d,xi in zip(S,D,[F(23,96),0,F(131,504),0,F(1,6)])]

def guard():
    for co,n in [(C,0),(C,1),(C,2),(G,0),(G,1)]:
        assert sum(c*x**n for c,x in zip(co,X))==0
    for co,n,val in [(C,2,0),(G,1,8)]:
        assert sum((i-1)*c*x**n for i,(c,x) in enumerate(zip(co,X)))==val
    m3,m4,g2,g3=(sum(c*x**n for c,x in zip(co,X)) for co,n in [(C,3),(C,4),(G,2),(G,3)])
    assert m3>0 and g2>0
    assert (m3/6)*(-g3/6)+m4*g2/48 != 0
    print('exact vacuum and gravity moments',m3,m4,g2,g3)
    # Derivatives in beta of the four cut shapes before common normalizations.
    r=Symbol('r')
    assert expand(diff(2*r*(3-r*r),r)-6*(1-r*r))==0
    assert expand(diff(r**3*(5-2*r*r),r)-5*r*r*(3-2*r*r))==0
    # Descartes on the shifted flat heat polynomial in u=exp(-tau/2).
    t=Symbol('t')
    p=Poly(sum(c*t**int(2*x) for c,x in zip(C,X)),t)
    q,rem=p.div(Poly(t*(1-t)**3,t))
    assert rem.is_zero and q.eval(0)>0 and q.eval(1)<0
    signs=[1 if v>0 else 0 for v in q.all_coeffs() if v]
    assert sum(a!=b for a,b in zip(signs,signs[1:]))==1
    print('flat sign polynomial quotient',q.as_expr())

    def no(name,*args):
        sl=z.Solver()
        sl.add(*args)
        assert sl.check()==z.unsat,name
        print(name,'unsat')
    a,b,c,f,g,h,j,r=z.Reals('a b c f g h j r')
    no('negative shifted cut',a==1+b-c,b>=0,c>=0,c<=1,
       f>=j,f>=g,h>=j,f-a*j+b*h-c*g<0)
    no('lost positive profile',a==1+b-c,b>=0,c>=0,c<1,
       f>j,f>=g,h>=j,f-a*j+b*h-c*g<=0)
    no('negative Dirac derivatives',r>=0,r<=1,z.Or(6*(1-r*r)<0,5*r*r*(3-2*r*r)<0))
    no('positive weight sum cancellation with all attenuating shifts',
       a>=0,b>=0,c>=0,a+b+c==1,f>0,g>0,h>0,a*f+b*g+c*h<=0)
    no('gapless charged multiplet without infrared log',f==2*g,g>0,f+4*g<=0)
    no('different limiting weights',a-b+c==1,a-2*b+4*c==0,a-4*b+16*c==0,
       z.Or(3*a!=8,b!=2,3*c!=1))

if __name__=='__main__':
    guard()
