from z3 import *
a,b,c,d,e,h,j,x,y,z,p,t,u,w,v,q,r=Reals('a b c d e h j x y z p t u w v q r')
def check(tag,expr,expected=unsat):
    s=Solver()
    s.add(expr)
    ans=s.check()
    print(tag,ans)
    assert ans==expected
T=a*(1-b)*(1-c)*(1-d)+(1-a)*b*(1-c)*(1-d)+(1-a)*(1-b)*c*(1-d)+(1-a)*(1-b)*(1-c)*d
R=a*(b+(1-b)*(c+(1-c)*d))+(1-a)*(b*(c+(1-c)*d)+(1-b)*c*d)
check('multi',R!=1-(1-a)*(1-b)*(1-c)*(1-d)-T)
check('probability',And(*[And(f>=0,f<=1) for f in [a,b,c,d]],R<0))
check('four',(-h+4*a)+(-h+4*b)+(-h+4*c)+(-h+4*d)!=-4*(h-a-b-c-d))
check('zero',(1-2*t)*(1+t)-(1-t)*(1-t)!=t-3*t*t)
check('bubble',And(w>0,t>0,w*a==q,w*b==q-t,a<=b))
check('fit',And(a>0,d<q,d==q-a*t,t<=0))
check('quartic',(y-x+2*u*j)**2-(2*u*j)**2!=(y-x)**2+4*u*j*(y-x))
check('trial',And(p<0,w>=0,q+w==p,q>=0))
check('triangle',And((h+x)*a==1,(h+y)*b==1,a-b!=a*b*(y-x)))
check('curvature',And(p>0,t>0,x>0,w>0,d*w==4*p*t*x,d<=0))
check('offset',And(h>0,a>0,b!=0,a/h==(a*2)/(2*h),b+h!=h),sat)
check('symmetric',And(t>0,a>=0,b>=0,c>0,d==t*c+a+b,d<=0))
