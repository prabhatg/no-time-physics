from z3 import *
def verify(tag,cs,expect=unsat):
    s=SolverFor("QF_NRA")
    s.set(timeout=10000)
    s.add(*cs)
    result=s.check()
    print(tag,result)
    assert result==expect
a,b,w,x,u,v,e,r,q=Reals("a b w x u v e r q")
def shell(z,t):
    return 2*x+(b-1)*x*x+(a-b)*u*u-2*(e-b*t)*x*z+(1-b)*x*x*z*z
weak=[x>0,x<Q(1,2),w>0,w<=1,b>=0]
br=(1+b+b*w)*(1-x)**2-w*x*x
verify("positive",weak+[br<=0])
verify("forced",weak+[(b-1)*br==0,(a-b)*w==2*x*(b-1)*(1-x),Or(a!=1,b!=1)])
verify("endpoint_difference",[shell(v+u,u)-shell(v-u,-u)!=4*u*x*((1+(b-1)*(1-x))*v-e)])
verify("residual",[v*v==1+u*u,e==(1+(b-1)*(1-x))*v,shell(v+u,u)!=(a-b)*u*u-2*x*(b-1)*(1-x)])
verify("eliminate",[(1+(b-1)*(1-x))**2*(1+w)-(1+b*w+2*x*(b-1)*(1-x))!=(b-1)*br])
verify("product_mimic",[x==Q(1,16),b==Q(17,16),u==Q(1,2),a>1,a<b,e*e==1+a*u*u,e>0,e>x*r,r>1,q>0,q<1,r*q==1,shell(r,u)==0,shell(q,-u)==0,(r-q)!=2*u],sat)
T,L,D,H,P,N=Reals("T L D H P N")
verify("two_arms",[P==T-L,N==T+L,Or(2*T!=P+N,2*L!=N-P)])
verify("one_arm",[P==T-L,P==D-H,D>T,H>L,T>L,L>0,D<=Q(1,2),H<=Q(1,4)],sat)
verify("alias_cycles",[D-H==T-L+1,D+H==T+L+1,D!=T],sat)
verify("scale",[D==2*T,H==2*L,x>0,T>0,L>0,Or(x*(T-L)!=x*(D-H)/2,x*(T+L)!=x*(D+H)/2)])
verify("gain_mimic",[r>q,q>0,x>0,x<1,a>0,a<1,a*r==x*q],sat)
verify("record",[x>=0,q>=0,q<=x,x<=1,Or((1-x)+(x-q)+q!=1,1-x<0,x-q<0)])
verify("recoil",[(e-x)*(e-x)-(u-x)*(u-x)!=(e-u)*(e+u-2*x)])

