"""Independent real and rational countermodel searches. All equalities are exact."""
from z3 import *
def check(name,claims,ex=sat,ask=()):
    s=SolverFor('QF_NRA')
    s.set(timeout=20000)
    s.add(*claims)
    r=s.check()
    print(name,r,flush=True)
    if r==unknown:print(s.reason_unknown())
    assert r==ex
    if r==sat:
        xs=[s.model().evaluate(i) for i in ask]
        print('values',*xs)
        return xs
u,v,m,d,a,b,c,h,w,t,x,y,k,e,f,p,r,j,z,l,g=Reals('u v m d a b c h w t x y k e f p r j z l g')
check('01 mass shell',[u==a+b,v==a-b,u*v!=a*a-b*b],unsat)
check('02 elastic reflection',[(u+2*e)*y==e*v,(u+2*e)*(v-2*y)!=u*v],unsat)
check('03 cumulative strip',[u>0,v>0,(u+2*t)*y==t*v,h*v==u,w*v==1,y*(h+2*t*w)!=t],unsat)
check('04 two totals',[h+2*t*w==a+2*t*b,h+2*k*w==a+2*k*b,k!=t,Or(a!=h,b!=w)],unsat)
check('05 single total degeneracy',[t==1/40,h==11/10,w==4/5,b==9/10,a+2*t*b==h+2*t*w,a!=h],sat,(t,h,w,a,b))
check('06 count uncertainty',[x>=-1/5,x<=1/5,c<=y+x,y+x<c+1,Or(y<c-1/5,y>c+6/5)],unsat)
check('07 pilot recoil clock',[v>0,y>0,r*v==u,(u-2*e)*y==e*v,j*v==u+2*k,
        e*y*j!=(e+k)*r*y-k*e],unsat)
check('08 two rays',[u==j*v,u-2*f==j*(v-2*b),f!=j*b],unsat)
check('09 impulse',[2*p==j*v-2*f-v+2*b,f==j*b,2*p!=(j-1)*(v-2*b)],unsat)
check('10 memory',[v*(j-r)==2*k,2*v*r*(1+j)-2*(v-2*b)*j*(1+r)!=4*b*j*(1+r)-4*k],unsat)
check('11 calorimeter',[d*d==(2+y)**2-y**2,d*d-4!=4*y],unsat)
check('12 interval certificate',[x>=a,y<=b,a-b>1/10000,x-y<=1/10000],unsat)
check('13 if both directions agree',[j>0,f==j*b,v-2*b>0,j*v-2*f==g*g*j*(v-2*b),g>0,g!=1],unsat)
check('14 W bound',[d>0,d<=1002/1000,g>0,g<=51/50,w>0,w<=11/10,d*g*w>=2],unsat)
check('15 derivative with H',[a>=0,b>=0,h>=1,z>=1,w>0,g>0,w*g<2,h*h*x==h*h-a*b,
                            2*z<=w*g*x],unsat)
check('16 derivative with W',[h>0,w>0,a>=0,b>=0,h*x==h*(a+b)+2*a*b*w,x<0],unsat)
check('17 noisy stop dual sign',[a<=x,x<=b,c<=y,y<=d,Or(a-d>0,b-c<0),x==y],unsat)
check('18 timelike clock',[u>0,v>0,m>0,m*m==u*v,m*z==u,r*v==u,z*z!=r],unsat)
check('19 observational equivalence',[a==b,x==1,y==-1,x==a,y==b],unsat)
check('20 heat channel ambiguity',[a==1,b==1002/1000,u==13/10,z==1,2*f==u-z*a,2*k==u-z*b,f>k],sat,(a,b,f,k))
check('21 bias reverses difference',[u==3/2,v==3/2,d==1,g==51/50,2*f==u-d*g,
                 2*b*g==v*g-d,2*y*g==u*g-d,2*x==v-d*g,f>0,b>0,f<y,b>x],sat,(g,f,b,y,x))
check('22 unheralded terminal stall',[a==0,b==0,c>=0,c<=a+b,c>=1],unsat)
check('23 loss with margin',[x==11/10,w==4/5,t==1/40,(x+2*t*w)*y==t,x+2*t*w==h,
                                 h!=x],sat,(x,w,t,y,h))
check('24 probe alters sign',[u==6/5,v==5/4,d==1,2*x==u-d,2*y==v-d,2*a==u+2/5-d*4/3,x<y,a>y],sat,(u,v,d,x,y,a))
