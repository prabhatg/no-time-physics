from z3 import *
def test(label,*terms,yes=False):
    s=SolverFor('QF_NRA')
    s.add(*terms)
    out=s.check()
    assert out==(sat if yes else unsat)
    print(label,out)
    if yes:
        m=s.model()
        assert all(is_true(simplify(m.eval(t,model_completion=True))) for t in terms)
        print(sorted((str(d),str(m[d])) for d in m))
a,b,c,d,u,v,w,x,y,z,k,p,q,h=Reals('a b c d u v w x y z k p q h')
test('endpoint current',u+v-w==0,v==w,u!=0)
test('two contour response',a==0,b>0,c==0,d==0,b==1,b!=c,yes=True)
test('rescaled gains',a*b*c*d!=0,u*v*w*x!=0,(a*u*w)*(d*v*x)*b*c!=(b*u*x)*(c*v*w)*a*d)
test('Wick identity',2*a==x+u,2*b==y+v,2*(b*(a-u)-a*(b-v))!=v*x-u*y)
test('spacelike scalar CAR',a>0,b>0,u!=0,a*u*b==0)
test('state occupation',x>=1,y>=0,y>=u,y>=-u,Or(x*y+u<0,x*y-u<0))
test('diamond',h>0,h*h==1+k,k>=0,8*h*h*k*(4*h*h)**2!=256*h**4*k*(1+k)/2)
test('current and stress improvement',u+v==a+b,u==a+x,v==b-x,x==1,u!=a,a==1,b==1,yes=True)
test('causal charge vertex',q*x==b-a,w-q*x!=(p+w-b)-(p-a))
test('free transverse response',q*x==b-a,w-q*x==(p+w-b)-(p-a),p==0,w==1,q==1,a==1,b==2,y==0,z==1,y!=z,yes=True)
test('rest flux pole',h>0,x>0,h*h==x*y,x*y-h*h!=0)
test('bounded energy via ratios',a>0,b>0,x>0,y>0,c<a,x*a+y*b<=c*(x+y),c<b)
test('dilation rival',a==2,b==1,c==1,d==2,a*b==c*d,a!=c,yes=True)
eq=[2*a+b+c==0,3*a+d==0,6*a+3*b+3*c+2*d+u+v==0,
    6*a**3+3*b**3+3*c**3+2*d**3+u**3+v**3==0]
test('three families',*eq,a==1,b==-4,c==2,d==-3,u==6,v==0,x==3,yes=True)
test('four families',*eq,a==1,b==-4,c==2,d==-3,u==6,v==0,x==4,yes=True)
test('mixing',*eq,a==1,b==-2,c==0,d==-3,u==2,v==4,yes=True)
test('trace SU3',5*x==3,5*y==4,Or(x*x+y*y!=1,5*(2*x+1)!=11))
# Any positive two-sided decomposition needs at least linear occupation on the null.
test('null occupation cost',a>=0,b>=0,u>0,Or(a-b>=u,b-a>=u),a+b<u)
test('quadratic null transport',a>=0,b>=0,u>0,h>0,c>=0,2*h*c<u,
     a<=c*h*h,b<=c*h*h,Or(2*(a-b)>=h*u,2*(b-a)>=h*u))
# A positive floor on the null permits a smooth split, but changes the state.
test('kernel bath',a+b==2,a-b==1,a>0,b>0,yes=True)
