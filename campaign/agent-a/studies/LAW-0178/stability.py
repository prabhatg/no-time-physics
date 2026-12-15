from z3 import Reals, SolverFor, unsat, sat
a,b,c,t,u,v=Reals("a b c t u v")
def check(tag,eq,expected=unsat):
    s=SolverFor("QF_NRA")
    s.add(*eq)
    status=s.check()
    print(tag,status)
    assert status==expected
# w=a+ib=exp(-s), inverse polynomial 1-2 c w+w^2
band=[0<=t,t<=3/4,c==1-2*t]
root=[1-2*c*a+a*a-b*b==0,2*b*(a-c)==0]
check("open disk",band+root+[a*a+b*b<1])
check("Rouche product first factor",band+[u*u==1-c*c,a*a+b*b<1,(a-c)**2+(b-u)**2<=0])
# w -> r*w homotopy zero-free on unit circle at every fixed 0<=r<1
check("closed subdisk",band+root+[v>=0,v<1,a*a+b*b<=v*v])
check("simple transverse",band+root+[t>0,a==c,b==0])
check("boundary zero",[c==1,a==1,b==0]+root,sat)
check("electric inertia omitted N2",[t==3/4,c==1-4*t,b==0,-1<a,a<0]+root,sat)
check("same failure N>=2 corner",[v>=2,t==3/4,c==1-2*v*t,c>=-1])
