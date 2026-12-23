from z3 import *
def query(name,conds,want=unsat):
    s=SolverFor("QF_NRA")
    s.set(timeout=15000)
    s.add(*conds)
    z=s.check()
    print(name,z)
    if z==sat:
        m=s.model()
        for d in sorted(m.decls(),key=str):print(d.name(),m[d])
    if z==unknown: print(s.reason_unknown())
    assert z==want
a,b,s,t,u,v,k,z,w,x,y,p=Reals("a b s t u v k z w x y p")
query("frozen gives unit strength",[k>0,2*k==k])
query("two static calibrations",[a==1,b==2,a*s==1,b*t==1,a*a!=b*b],sat)
query("boost drag",[(a+v)-(b+v)!=a-b])
query("momentum",[a+x+b-x!=a+b])
query("energy after clearing denominators",[-(b-a)*b+a*b-a*a+(b-a)**2!=0])
query("negative loss",[a>0,b>0,z*a*a*b==(b-a)**2,z<0])
query("stored force with no new information",[a==1,b==a,z==(a-b)**2,x*a*a==1,z==0,x!=0],sat)
query("reversible control",[-(b-a)+b-a!=0])
query("equal unit square with positive diagonal conductance",[a>0,a*a==2,a*(4-3*a)>=0])
# necessary grounded covariance inequality, normalized distances
sides=[s,t,u,v]
box=[c for d in sides for c in (d>=.99,d<=1.01)]
query("impossible six ranges",box+[a>=1.37,b>=1.37,b*(s+t+u+v-2*a-b)>=(s-t)*(u-v)])
query("four-cycle saturation",[a==Q(4,3),b==a,b*(4-2*a-b)==0],sat)
query("area excess above five errors conservative envelope",[p>=.00235,y<=1,z>0,z<=.000064,1+p-y<=5*z])
query("amplitude rival",[a==1,b==4,a*s==1,b*t==1,s!=t],sat)
