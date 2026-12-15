from z3 import *
def test(label,*arg,expected=unsat):
 s=SolverFor('QF_NRA');s.set(timeout=20000);s.add(*arg);v=s.check();print(label,v);assert v==expected
x,y,z,b,t,h,r,w,e,a,c,d=Reals('x y z b t h r w e a c d')
box=[x>=0,x<=4,y>=0,y<=4,z>=0,z<=4]
test('boost lower bound',x>=0,t>0,25*t+30*b+9*x+25*t-30*b+9*x < 50*t)
test('two light rays',t>0,x>=0,t+x==2*b,t+x==-2*b)
test('one ray insufficient',t>0,x>=0,t*x>=b*b,t+x==2*b,expected=sat)
test('scalar time coefficient',*box,(6-x)*(6-y)*(6-z)<8)
test('electric stiffness',*box,48-4*(y+z)+y*z<32)
test('magnetic cost',*box,4-z<0)
test('PSD margin',*box,48-4*(y+z)+y*z-(x+y)*(4-z)-(x+z)*(4-y)<0)
test('corner zero',x==4,y==4,z==0,48-4*(y+z)+y*z-(x+y)*(4-z)-(x+z)*(4-y)==0,expected=sat)
test('pair bound',(x*y-z*w)**2>(x*x+z*z)*(y*y+w*w))
test('arbitrary slope weight',r==100,w>0,e==Q(1,1000),w*(r-1)**2<=3*r*e,expected=sat)
test('known slope fraction',r>=Q(2273,1000),w==1,e<=Q(2376,10000),w*(r-1)**2<=3*r*e)
test('path variance',a>0,b>0,x!=y,(a+b)*(a*x*x+b*y*y)<=(a*x+b*y)**2)
test('ungraded',a+b==2*h,c+d+e==3*h,a+b==c+d+e,h!=0)
test('gauge telescoping',a+x-y+b+y-z-c-x+w-d-w+z!=a+b-c-d)
test('quartic tensor', (x+y+z+w)**2!=x*x+y*y+z*z+w*w+2*(x*y+x*z+x*w+y*z+y*w+z*w))
test('no polarization matching under positive transfer',x>0,x<4,(12-x)*(4-x)==48-16*x+b*x*x,2*b>=3)
test('stable corner possible',b==3,2*b>=3,expected=sat)
