import z3 as z
from fractions import Fraction as Q
def check(title,*hs,witness=False):
    s=z.SolverFor("QF_NRA")
    s.set(timeout=15000);s.add(*hs)
    r=s.check()
    print(title,r)
    assert r==(z.sat if witness else z.unsat)
a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y=z.Reals('a b c d e f g h i j k l m n p q r t u v w x y')
pi=[p>Q(31415926,10**7),p<Q(31415927,10**7)]
check("cap small",0<=x,x<a,0<=b,b<=1,(x-a)*(b-1)<0)
check("cap large",x>=a,b>=0,(x-a)*b<0)
check("saturated",a>0,a*j<=a*a,j>a)
check("scale variance",a>=0,a<=1,a*b*b+(1-a)*c*c<(a*b+(1-a)*c)**2)
check("threshold loss",q>=0,v>=q,v>0, z.Or(v-q<0,v-q>v))
for W in [1,4,49,52,53,54]:
    # W sqrt(32 pi^2)/(96 pi^2) versus one
    check('sharp-'+str(W),*pi, (W**2>=288*p*p if W<=53 else W**2<=288*p*p))
check("drop all negative vectors",*pi,w>=0,w<=52,w*w>=288*p*p*Q(99,100)**2)
for W in [1,4,54,75,76,111,126]:
    if W in (75,76):
        check('heat-near-'+str(W),*pi,z.Or(W<24*p*Q(99,100),W>24*p*Q(101,100)))
    else:check('heat-miss-'+str(W),*pi,W>=24*p*Q(99,100),W<=24*p*Q(101,100))
check("SM sign",x>=Q(1,24),1-24*x>0)
check("integer heat",*pi,w==24*p,z.Or(w<=75,w>=76))
check("species ceiling",n>0,a<=Q(24934,1000),t>36,n*a>=n*t)
check("hidden cancellation",3*(112-133)!=3*(7-28))
check("supertrace",2*c-2*(c+v)+2*v!=0)
check("finite rival",a+b+c==0,a+2*b+3*c==0,a==6,z.Or(c!=6,b!=-12))
check("threshold square",0<x,x<1,x-2*x*x+x*x*x<=0)
check("three moments",16+8*a+6*b+5*d==0,1+a+b+d==0,16+24*a+30*b+35*d==0,z.Or(a!=-9,b!=16,d!=-8))
check("stationary matter",(y-x)**2!=y*y-2*x*y+x*x)
check("vacuum shift",(n+1)*(n+2)-n*(n-1)==4*n+4*h,h!=Q(1,2))
check("primitive",d==2*k,k>=1,d<=2,d!=2)
check("fixed phase",c*(n-w)-c*(n-v)!=c*(v-w))
check("higher lift",d==2*k,k>=1,d!=2,witness=True)
check("passive normal order",k==0,d==2,h==0,witness=True)
check("signal impossible",p>=0,q>=0,r>=0,p+2*q+r==0,p+q+r>0)
check("degree variance",k>=1,d<=2*k,2*k*k-d/2<k)
check("force upper",f>0,m>=0,6*m>=f+6*m)
check("tensor ratio",m>0,k>0,m*k==1,k>1,m>=1)
check("minimal species fit",*pi,1-24*x==24*p,x<0,witness=True)
check("shape rival",*pi,a>0,b>0,a!=b,a*a+b*b==32*p*p,witness=True)
check("Ito",x>0,4*x-y!=0,8*x-2*y==4*x-y)
