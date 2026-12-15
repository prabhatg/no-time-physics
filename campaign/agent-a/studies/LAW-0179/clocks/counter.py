"""Exact identities and attacks only. No floating-point matrix assumptions."""
import z3 as z
a,b,c,d,u,v,w,p,q,r,h=z.Reals('a b c d u v w p q r h')
counts=[]
def test(name,expected,*premises):
    s=z.SolverFor('QF_NRA')
    s.add(*premises)
    result=s.check()
    print(name,result)
    counts.append(result)
    assert result==expected
test('two-clock stationary',z.unsat,a>0,b==2*a,c==4*a,2*b!=c)
test('opposite phase joint forecast',z.sat,a==1,b==-a,2*p==1+a,2*q==1+b,p==1,q==0)
test('product component visibility bound',z.unsat,
     0<=a,a<=1,0<=b,b<=1,c*c<=a*(1-a),d*d<=b*(1-b),4*c*d>1)
test('product saturation',z.sat,a==1/2,b==1/2,c==1/2,d==1/2,4*c*d==1)
test('conditional probability',z.unsat,a>=-1,a<=1,b>=0,b<=1,2*p==1+a*b,z.Or(p<0,p>1))
test('normalized trine',z.unsat,u+v+w==0,6*p==1+a*u,6*q==1+a*v,6*r==1+a*w,2*(p+q+r)!=1)
test('clock rate rescaling',z.sat,a==1,b==2,c==2,d==1,a*b==c*d,b!=d)
test('paired opposite copies',z.unsat,a+b==0,c==a*u+b*u,c!=0)
test('single-face susceptibility',z.unsat,
     16*p==2*a*(4-b)+2*b*(4-a)+a*b,16*p!=8*(a+b)-3*a*b)
test('kernel lower bound',z.unsat,a>=0,b>=0,c>=0,a<=4,b<=4,c<=4,
     16*p==16*(a+b+c)-3*(a*b+b*c+c*a),4*p<a+b+c)
test('range inversion',z.unsat,r>0,a>0,16*r*b==a*(16-r),16*c==a,
     h*(c+b)==16*c,r!=h)
test('shear witness',z.sat,2*a==1,1-a*a>0,p==36+32*a,q==36-32*a,p==52,q==20)
print('Z3',z.get_version_string(),counts.count(z.unsat),'unsat',counts.count(z.sat),'sat')
