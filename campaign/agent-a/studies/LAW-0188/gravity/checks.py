"""Exact real arithmetic reductions. No transcendental approximations."""
import z3 as z
def test(name,*constraints,expected=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*constraints)
    r=s.check()
    print(name,r)
    assert r==expected
x,y,q,w,l,v,u=z.Reals('x y q w l v u')
test('pair spectrum excludes 0<lambda<1',q>0,4*(x*y-w*w)>=q*q,
     4*(x*y-w*w)==q*q*(1-2*l)**2,l>0,l<1)
test('mean occupation from det',q>0,x*y-w*w==v*v*q*q,v>=z.Q(1,2),
     4*(x*y-w*w)==q*q*(1-2*l)**2,l!=z.Q(1,2)+v,l!=z.Q(1,2)-v)
test('integer-unit link pair bound after scaling',q>=1,4*x*x<=511,4*y*y<=511,
     v>=0,x*y-w*w==v*v*q*q,4*v*v>511)
test('small projected commutator escapes this argument',
     q==z.Q(1,100),x==1,y==1,w==0,v>=0,x*y-w*w==v*v*q*q,4*v*v>511,expected=z.sat)

R=z.Q(7,10)
# Total compensation c times the expectation of (s-R)_+².
I=4*(R**3*(1-R)**3/3+3*R**2*(1-R)**4/4+3*R*(1-R)**5/5+(1-R)**6/6)
s,t,r,c=z.Reals('s t r c')
for tag,U,V in [('time',z.Q(36,100),0),('space',0,z.Q(18,100))]:
    b=2*(u/15+2*v/5)
    assumptions=[z.Or(z.And(u==U,v==V),z.And(u==-U,v==-V)),
                 s>=0,s<=1,r>=0,t>=0,s==r+t,c*I==b*(1-R*R)]
    density=1+2*u*t*t+2*v*r*r-c*z.If(s>R,(s-R)**2,0)
    test(tag+' density strictly positive',*assumptions,density<=0)
    test(tag+' inner mass preserved',*assumptions,R**4+b*R**6!=R**4*(1+b*R**2))
    test(tag+' outer mass preserved',*assumptions,1+b-c*I!=1+b*R**2)
# First variations measured per R².
A=-u/15+3*v/5
B=-u/10+3*v/10
test('spatial adjustment recovers Einstein direction',A-z.Q(2,3)*B!=2*v/5)
test('absolute substitution demands trace-free direction',A==2*v/5,u!=3*v)
test('count and proper area differ',v==0,u==1,A!=0,expected=z.sat)
eta,g,h,k=z.Reals('eta g h k')
test('independent species Newton rescaling',eta>0,k>0,4*eta*g==1,4*k*eta*h==1,g!=k*h)
test('species cannot fix mismatched heat ratio',eta>0,k>0,4*k*eta*h==1,k*g==3,h==g,12*eta!=1)
