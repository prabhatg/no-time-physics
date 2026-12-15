import z3 as z
l,r,s,x,y,a,c,t,u,F,G=z.Reals('l r s x y a c t u F G')
def test(name,*p,expect=z.unsat):
    v=z.SolverFor('QF_NRA')
    v.set(timeout=6000)
    v.add(*p)
    result=v.check()
    print(name,result)
    assert result==expect
test('subcritical-gap',l>0,4*l<1,x*l*(2-3*l)==1-3*l+l*l,x<=1)
test('pre-pole',l>0,4*l<1,x*l*(2-3*l)==1-3*l+l*l,l*x>=1)
test('critical',l*4==1,x*l*(2-3*l)==1-3*l+l*l,x!=1)
test('raising-sum',0<l,4*l<1,s>r,r>0,x*l*(1+r)==r+l*l,y*l*(1+s)==s+l*l,y<=x)
test('subcritical-slope',l>0,4*l<1,a*(2-3*l)==1+l,z.Or(a>=1,a<=0))
test('critical-slope',4*l==1,a*(2-3*l)==1+l,a!=1)
test('combination',l>0,4*l<1,0<x,x<=1,a*(2-3*l)==1+l,c==a*a*x,c>=1)
test('spatial-tilt',t>0,u>0,t!=u,F*t==u,F==1)
test('symmetric-off-shell',t>0,u>0,t==u,F*t==u,F!=1)
test('symmetric-massive',t>0,u>0,t==u,F*t==u,0<l,4*l<1,
     a*(2-3*l)==1+l,0<x,x<1,c==a*a*x,c<F,expect=z.sat)
test('normalized-two-lag',r>0,s>0,x>1,s*x==r,s>=r)
test('threshold-rival',r>0,s>0,r==x*s,x>1,y>x,a>1,a<x,t>0,t<1,x==t*y+(1-t)*a,expect=z.sat)
test('thermal density',x>0,y>0,4*x*x==5,5*y==4,x*x*y!=1)
test('color sign',r>0,r!=1,s>0,a>0,
     (1-r)*(2*s*(1-r)*(4*r*r+3*r+1)-a*(r*r-1)*(1+r)**2)<=0)
test('screening rate',5*r>=4,5*r<=6,r*r+1>=16*r)
