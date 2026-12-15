import z3 as z
a,b,c,d,e,x,f,g,k,t,h,v,w,u=z.Reals('a b c d e x f g k t h v w u')
def test(name,*p,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*p)
    result=s.check()
    print(name,result)
    assert result==expect
def D(y):return 1+2*k*c*y+k*k*y*y
test('monotone',k>0,c>=1,a>b,b>0,a*a*D(b)<=b*b*D(a))
test('uniform derivative bound',x>0,k>0,c>=1,(1+k*c*x)**2*(2*k*c*x)>D(x)**3)
test('subluminal',0<v,v<1,u>=0,u<1,x>0,x*x*(1+(v*v-1)*u*u)==v*v,z.Or(x>=1,x<v))
test('superluminal',v>1,u>=0,u<1,x>0,x*x*(1+(v*v-1)*u*u)==v*v,z.Or(x<=1,x>v))
test('signed derivative',x>0,u>0,u<1,v>0,v!=1,(1-v)*(-x*u*(v*v-1))<=0)
test('cross axis',a>0,b!=0,a+4*b>0,expect=z.sat)
test('flip',2*a+4*b==2*a,b!=0)
test('finite stack inverse',x>0,k>0,c>=1,1+2*k*c*x+k*k*x*x<=2*k*c*x)
test('pulse radius',a>0,a<=70137,b>=284438,e<=44800,x<=a+e,x>=b-e)
test('diagonal residual floor',a>=6279,b<=16962,b>=3*a)
test('D versus Z',a>=168,a<=169,b>=137,b<=150,c>=225,c<=226,d>=350,d<=351,d*a==c*b)
test('common factor',a>=137,a<=149,b>=5,b<=7,c>=350,c<=351,d>=32,d<=33,c*b==d*a)
# A transverse quadratic form can use two distinct multiplet norms
test('symmetric weights leave normalization',a>0,b>0,a!=b,expect=z.sat)
