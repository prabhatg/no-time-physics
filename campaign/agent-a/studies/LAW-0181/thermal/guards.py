import z3 as z
t,h,c,u,q,k,e,a,b,x,y=z.Reals('t h c u q k e a b x y')
def test(name,want,*rules):
    s=z.SolverFor('QF_NRA')
    s.add(*rules)
    s.set(timeout=3000)
    r=s.check()
    print(name,r)
    assert r==want
# c=cosh and h=sinh. Analytic comparisons from the paper proof are inputs.
test('strict massive deficit',z.unsat,c>1,h>t,t>0,u==h+c,t*(h+1)>=u*h)
test('Wilson derivative',z.unsat,u>1,2*u*h==u*u-1,2*u*u*k==2*u+u*u-1,k*u!=1+h)
test('anisotropy',z.unsat,e>0,q>0,k*(1+2*e*q)==q,k>=q)
test('high order',z.unsat,e>0,q>0,k*(1+2*e*q)==q,(q-k)*(1+2*e*q)!=2*e*q*q)
test('compact shift',z.unsat,0<x,x<1,1-y*y>=0,1+x*x-2*x*y<(1-x)*(1-x))
test('neutral swap',z.unsat,0<x,x<1,a>0,b>0,a*(1-x)**2==b*x*x,u*(1-x)==x,a!=b*u*u)
test('unresolved channels',z.sat,a==1,b==1,x==z.Q(1,2),y==z.Q(1,3),(a*x+b*y)!=(a+b)*x)
test('shared resonance',z.unsat,a==x*q,b==x*k,a+b!=x*(q+k))
