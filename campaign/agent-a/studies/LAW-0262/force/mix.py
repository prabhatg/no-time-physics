from windows import *
import z3 as z
a,b,c,x,y,w,q,t,d=z.Reals('a b c x y w q t d')
def test(label,expect,*args):
    S=z.SolverFor('QF_NRA')
    S.add(*args)
    ans=S.check()
    print(label,ans)
    assert ans==expect
    if ans==z.sat: print('witness',sorted((str(k),str(S.model()[k])) for k in S.model().decls()))
rule=[a>0,a<c,c<b,(b-a)*w==c-a]
test('spectral',z.unsat,*rule,z.Or(w<=0,w>=1))
test('static',z.unsat,*rule,w*b+(1-w)*a!=c)
test('moments',z.unsat,*rule,w*b*b+(1-w)*a*a<=c*c)
test('double',z.sat,*rule,a==1600,b==3969,c==2738)
test('angle',z.unsat,t>0,d>0,c>0,d*c*c==a*b,(c-a)*(b-c)==c*c*t,*rule,a+b!=c*(1+t+d))
test('common',z.sat,x==1,y>0,y*y==2*x*x,y!=x)
test('kernel',z.unsat,a>0,b>0,x>0,x<y,a*b*(y-x)**2<=0)
test('masked',z.sat,a>0,b==0,x==1,y==2,a*b*(y-x)**2==0)
test('null',z.unsat,x>0,y>0,q<=1,x*x+y*y+2*q*x*y>(x+y)**2)
test('eigen',z.unsat,q>0,a>0,b>0,(q-a)*(q-b)==0,a<q,q<b)
test('one',z.unsat,a>0,b>0,x>=a,x<=b,b<a)
u=A('75.5')
c=(h(1,u)*f0)**2
def row(x,i):
    return A(next(r for r in rows if r[0]==x)[i])
for l,r in ((40,63),(18,56),(35,56),(50,63),(18,63)):
    a,b=l*l,r*r
    w=(c-a)/(b-a)
    R=((c-a)*(b-c)).sqrt()/c
    k=(c-a)*(b-c)/(a*b)
    fmt('short long wlong F/f kappa/chi',l,r,w,R,k)
    B=(1-w)/(3*row(l,4));C=w/(3*row(r,4))
    mu=row(l,3)/row(l,4); mv=row(r,3)/row(r,4)
    offset=-2*(B*mu+C*mv)
    low=(B-C)**2+offset
    high=(B+C)**2+offset
    fmt('qmin qmax',low,high)
    if (l,r) in [(40,63),(18,56)]:assert high<A('6.17')
    for gap in (20,52,100):
        p=(-A(gap)/l).exp()
        t=(-A(gap)/r).exp()
        x=(1-w)*(-A(52)/l).exp()*(1-p)/3
        y=w*(-A(52)/r).exp()*(1-t)/3
        D=[x*p**i+y*t**i for i in range(3)]
        z0=D[0]*D[2]-D[1]**2
        assert z0>0 and (z0-x*y*(p-t)**2).contains(0)
        # uniform absolute error e per U. Unknown unbiased Newtonian offset.
        # |delta(det)|<=2e B+8e². To certify a sign even under worst errors,
        # bound det discrepancy between two fits within e of same observations.
        B0=D[0]+2*D[1]+D[2]
        bound=z0/(B0+(B0**2+8*z0).sqrt())/2
        fmt('gap det excess e',gap,z0,z0/D[1]**2,bound)
        assert 4*(bound*A('.999'))*B0+32*(bound*A('.999'))**2<z0
