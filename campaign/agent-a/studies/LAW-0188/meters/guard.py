from z3 import *
def check(name,status,*conditions):
    q=SolverFor("QF_NRA");q.set(timeout=5000);q.add(*conditions)
    tag=q.check()
    assert tag==status,(name,tag)
    print(name,tag)
a,b,c,r,x,y,z,u,v,p,q,w,t=Reals("a b c r x y z u v p q w t")
check("tip-strip",unsat, y+u<=6,u>=0,u*u>=(4-y)**2+16,y>1)
check("edge-triangle",unsat,c>=3,b>=3,t*t>=64+(c+b)**2+r,t*t-r-(c-b)**2<100)
check("edge-attainer",sat,y==1,u==5,y+u==6,u*u==16+(4-y)**2,(2*u)**2==100)
check("center-attainer",sat,y==0,u==4,y+u<=6,u*u==16+y*y,(2*u)**2==64)
# Squared Euclidean Cauchy residual as nonnegative sum of 2x2 minors.
V=[4,c,x,z];W=[4,b,-p,-q]
dot=lambda m,n:sum(a*b for a,b in zip(m,n))
res=dot(V,V)*dot(W,W)-dot(V,W)**2
check("minor-identity",unsat,res!=sum((V[i]*W[j]-V[j]*W[i])**2 for i in range(4) for j in range(i)))
check("positive-at-null-loss-floor",unsat,x>0,x<=r/2,r>0,(r-x)**2<r*r/4)
check("lens-root-range",unsat,a>0,b>0,c>0,z>0,z<=a,z<=b,(a-z)*(b-z)==c*z,2*z>=a+b+c)
check("boost-square",unsat,(5*t+3*x)**2-(3*t+5*x)**2!=16*(t*t-x*x))
check("orientation-null",unsat,w*(a-b)+w*(b-a)!=0)
check("orientation-preparation",sat,w==Q(3,4),a>b,w*(a-b)+(1-w)*(b-a)>0)
A=u*u-r;B=v*v-w
check("conformal-identity",unsat,
      r*B**2+w*A**2-2*c*A*B-(u*B-v*A)**2!=A*B*(r+w-2*c-(u-v)**2))
check("clock-accuracy-incompatibility",unsat,t>=Q(9,10),t<=Q(11,10)*Q(64,99))
