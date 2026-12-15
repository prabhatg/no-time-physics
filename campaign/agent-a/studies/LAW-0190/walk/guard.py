from z3 import *
def check(name,expr,goal=unsat):
    s=Solver();s.add(expr);s.set(timeout=5000)
    q=s.check(); assert q==goal,q
    print(name,q)
x,y,t,k,u,g,a,b,c,v,w,alpha,h,i,j=Reals('x y t k u g a b c v w alpha h i j')
check('cone',And(t>0,t*t>x*x+y*y,t<=x))
check('upper-source',And(t>x,a==1,a*x==t))
check('two-sign',And(t>0,(t-x)**2+(t+x)**2<2*t*t))
check('moment',And(alpha==1,g>0,(1-alpha)*(v-alpha*w)>=alpha*g*g))
check('determinant',(1-alpha)*(v-alpha*(w+g*g))-(alpha*g)**2!=(1-alpha)*(v-alpha*w)-alpha*g*g)
check('strict-contact',And(0<alpha,alpha<=1,v>=0,w>=0,(1-alpha)*(v-alpha*w)>=alpha*g*g,alpha*(v+g*g)>v))
check('leak-suffices',And(v==1,w==0,g==3,alpha==1/10.0,(1-alpha)*(v-alpha*w)>=alpha*g*g),sat)
check('leaking-stencil',And(a+b==1,b==2,5*(a*a+b*b)==25,a==-1),sat)
check('split',And(a*a+b*b==1,(a*x+b*y)**2 > x*x+y*y))
check('timelike',And(h>0,k>0,t==(1+h)*k,t<=k))
check('boundary-cost',And(x>=2,2*(x-2)+4!=2*x))
check('spin-cost',And(t>0,g>0,(t-x)**2+(t+x)**2<=2*g*g,g<t))
