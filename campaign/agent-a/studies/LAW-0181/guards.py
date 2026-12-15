import z3 as z
from fractions import Fraction as F
print('Z3',z.get_version_string())
def test(name,*q,w=False):
    s=z.SolverFor('QF_NRA')
    s.set(timeout=5000)
    s.add(*q)
    r=s.check()
    print(name,r)
    assert r==(z.sat if w else z.unsat)
    if w:print(sorted((str(k),str(s.model()[k])) for k in s.model()))
X=z.RealVal
a,b,c,d,e,f,g,p,q,r,s,t,u,v,x,y=z.Reals('a b c d e f g p q r s t u v x y')
test('positive cycle',a>2,b<=2,(a*a-2)**2<=2+b)
test('positive beta',r>0,r<1,b*(1-r)**2==2*r,b<=0)
test('coefficient mismatch',r>0,r<1,(1+r*r)*r*r!=r*r+r**4)
test('constant electric shift',r>0,r<1,r**4==1)
test('spin factor',b>=X('2.1'),b<=X('4.1'),x*x+y*y==1,c*c<=1,(x-c*y)**2+b*b*y*y>=X('5.1')*b)
test('reciprocal propagation',a>0,b>0,a*b==1,a>2,b>=1)
test('quadratic kernel',a>0,b>0,a*b<=0)
test('longitudinal zero',a*a+b*b>0,(a*a+b*b)*a-a*a*a-a*b*b!=0)
test('isotropic slope',b>0,v>=0,b*v*v==b,v!=1)
test('unequal axes',a>0,b>0,v>0,a*v*v==b,a==4,b==1,v!=1,w=True)
test('gap motion',x>0,x<1,c>0,c*x==c)
test('degenerate control',x==1,c>0,c*x==c,w=True)
test('two moment Cauchy',a>=0,b>=0,(a*x+b*y)**2>(a+b)*(a*x*x+b*y*y))
test('curvature split',a>0,b>0,(1+a)*b==a,a<=b)
test('time direction kernel',c>1,a>0,a+1/a==2*c,a==1)
test('density covariance',a>0,b>=0,b<=1,a*b>a)
test('cross without equal-time response',x==1,y==2,a==1,b==-1,a+b==0,a*x+b*y!=0,w=True)
test('opposite detector',a>0,b<0,a+b==0,a==2,w=True)
# outward bounds from the numerical data; all eliminated variables are real
assert F(31,10)**8*F(51,10)**9/10**8<200
assert 200*F(67044,100000)**66<F(8,10**10)
test('sector eigenvalue 0',x>=0,x*x<=X('.00876'),x>=X('.094'))
test('sector eigenvalue 1',x>=0,x*x<=X('.004042'),x>=X('.0636'))
test('eigenvector shift',d>0,d<=X('.0000000008'),g>=X('.0045'),v>=0,v*(g-d)<=2*d,v>X('.00000036'))
test('moments',v<=X('.00000036'),d<=X('.0000000008'),u>=X('.068'),u*6*v+4*d>=u*X('.0000023'))
for t0,cm,bm,am,P,L in [('neutral','.216152988','.022419714','.002330740','.016','.31'),('charged','.205818607','.024513072','.003105116','.261','.12')]:
    box=[]
    for val,num in [(a,cm),(b,bm),(c,am)]:
        box.extend([val>=X(num)-X('.0000025'),val<=X(num)+X('.0000025')])
    test(t0+' spectral fraction',*box,4*(a*c-b*b)>=X(P)*b*b)
    test(t0+' central interval',*box,z.Or(b<=X('.103')*a,b>=X('.12')*a))
    test(t0+' delayed bound',*box,p>=0,p<=X(P),2*a*((1-p)*X('.755')-p)<X(L))
