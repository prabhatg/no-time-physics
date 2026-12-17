from z3 import *
def check(name,*expr,want=unsat):
    s=SolverFor("QF_NRA")
    s.add(*expr)
    out=s.check()
    print(name,out,flush=True)
    assert out==want
a,b,c,z,H,P,U,V,i,j,X,Y,D,A,L,M,e,h,k,w=Reals("a b c z H P U V i j X Y D A L M e h k w")
z0=Q(3,4)
check("R center barrier",a>=.5,a<=1.5,H>=-.018,P<=.018,12-3*a-9*z0+z0*(2*z0-a)*H-3*a*z0*P<=0)
check("center other factors",z>=z0,a>=.5,Or(3*z**3<1,4*a*z**2<1))
check("center cross term",a>=.5,a<=1.5,b>0,b<=2,U>=0,U<=3,V>=0,V<=4,(2*b-a)*(U-2)+3*a*(V-2)>33)
check("center bound without lapse prior fails",a==.0001,b==2*a/5,c==.0088,12-3*a-9*b+c*((5*b-a)/b**2)>11,want=sat)
check("metric ratios",X>=.99,X<=1.01,Y>=.99,Y<=1.01,D*Y==X,Or(D<.97,D>1.03))
box=[D>=.97,D<=1.03,a>=.9,a<=1.1]
check("radial coefficients",*box,A*(1+D)==4*D,Or(A<1.96,A>2.04,a*D<.87,a*D>1.14))
z1=Q(13,20)
check("R shell barrier",A>=1.96,A<=2.04,j>=.97,j<=1.03,X>=.87,X<=1.14,a>=.9,a<=1.1,H>=-.006,P<=.018,
 (A-1)*(j*z1-1)>=3-a-2*z1+(A*z1*z1-X*z1)*H-X*z1*P)
check("shell other factors",z>=z1,a>=.9,i>=.97,i<=1.03,Or(4*z**3<1,3*a*z*z<1,i>5*z**3))
common=[A>=1.96,A<=2.04,X>=.87,X<=1.14,D>=.97,D<=1.03,i>=.97,i<=1.03]
check("shell singular coefficients",*common,Or(A*i/3+D>1.74,X*i/3<.28))
check("bounded shell cross term",*common,b>0,b<=2,U>=-2,U<=3,V>=0,V<=3,(A*b-X)*U/3+X*(V-2)>7.5)
check("bound on pressure corrected mass",b>0,L>=0,93*L<=320-280*b,Or(b>=2,L>=3.5))
check("pressure restriction needed for estimate",b==1,L==10,P==L,A==2,a==1,j==1,(A-1)*(L+j*b-1)==P+3-a-2*b,want=sat)
check("allowed trace-free origin",L==0,b==1,A==2,j==1,P==0,a==1,(A-1)*(L+j*b-1)==P+3-a-2*b,want=sat)
