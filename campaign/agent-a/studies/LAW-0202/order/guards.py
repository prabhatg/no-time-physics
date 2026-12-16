from z3 import *
def test(label,*terms,goal=unsat):
    s=SolverFor('QF_NRA')
    s.add(*terms)
    assert s.check()==goal
    print(label,goal)
a,b,x,y,u,v,c,d,g,m,h,l,p,q,t,r,w=Reals('a b x y u v c d g m h l p q t r w')
test('click elimination', (a+t+2*x)-(b+t)-(a+c+x)+(b+c)!=x)
test('dark channel', a==0,b>0,x>0,y>0,x!=y,a*x==a*y,goal=sat)
test('differential efficiency', x>0,y>0,y*40==x*41,a>0,b>0,
      x+a==y+b,a!=b,goal=sat)
eq=[x>0,u>0,y>0,v>0,x*x+2*u*x==v*v,y*y+2*u*y==4*v*v]
test('branch',*eq,Or(y<=2*x,4*x<=y))
test('inversion',*eq,2*u*(4*x-y)!=y*y-4*x*x)
test('gauge',m>0,l>0,t>0,c>0,g>0,h>0,b*g==m,r==t*g,w==l*h,d*g==h*c,
     Or(b*r!=m*t,b*w*c!=m*l*d))
test('time only fixed gap',m>0,t>0,g>1,m*t*g==m*t)
test('length only fixed conversion',c>0,l>0,h>1,c*(l*h)==c*l)
test('time targets disjoint', 0<x, 100*y>=99*x, 4000*y<=101*39*x)
test('length targets disjoint', 0<x,100*y<=101*x, 4000*y>=99*41*x)
test('gap targets disjoint',0<x,100*y<=101*x,4000*y>=99*41*x)
test('null singularity',x==0,y==0,u>0,v==0,x*x+2*u*x==v*v,y*y+2*u*y==4*v*v,goal=sat)
test('squared distance AMGM',x>0,y>0,x*x+y*y<2*x*y)
test('times order',0<a,a<b,g>0,(g+b)*a>=(g+a)*b)
test('affinity scalar',a>=0,b>=0,Or(4*(a*a-b*b)>5*(a*a+b*b)-6*a*b,
                                      4*(b*b-a*a)>5*(a*a+b*b)-6*a*b))
test('affinity telescopes',x<=1,y>=0, w>=x*(1-y),w<x-y)
test('upper one-step',p>0,p<=1/2,p>=q,q>=0,
    2*h*p*(1-p)<=d*d,h*p>d*d)
test('lower one-step',p>0,a>=b,b>=0,p==a*a,
     (a-b)**2*4*p<(a*a-b*b)**2)
test('plateau zero sensitivity',a>0,b==0,a*b!=0)
test('charge inversion',x>0,y>0,40*y==41*x,y-x!=x/40)
