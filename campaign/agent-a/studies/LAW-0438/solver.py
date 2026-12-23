"""QF_NRA reductions over exact reals. No fitted inputs."""
from z3 import *
def check(label,conds,expected=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=20000)
    s.add(*conds)
    result=s.check()
    print(label,result)
    if result==sat:
        m=s.model()
        for d in sorted(m.decls(),key=str):print(d.name(),m[d])
    if result==unknown: print(s.reason_unknown())
    assert result==expected
p,q,v,t,a,j,x,w,b,z,h,g,s,d,R,P,R2,P2=Reals('p q v t a j x w b z h g s d R P R2 P2')
check('unbalanced exchange',[t*t*a/2+t*v+q==p+j,v*(q-p+t*t*a/2)+t*v*v!=v*j])
check('negative loss at positive frequency',[x>0,(1-x*x/2)*2*x-x*(1-x*x)<0])
check('lag unique at fixed temperature',[t>0,2*t*a==h,2*t*b==h,a!=b])
check('same noise different temperature',[t==1,h==2,2*t*a==h,2*2*t*b==h,a!=b],sat)
check('same slope diverging spectra',[b==10,2*w*b==1,w>0,w<1,x==1,
        (1+b*b*x*x)**2>2000*(1+x*x)**2],sat)
check('Gaussian white R cubed law',[R>0,P>0,R2==2*R,P*R**3==P2*R2**3,P!=8*P2])
check('pulse log fidelity upper bound',[w>=0,g>=0,s>=0,s<=w,z>=0,z<=g,d>=0,
        d*s+d*z>d*(w+g)])
check('three-dimensional trace',[x*x+v*v+z*z==1,g*(x*x+v*v+z*z)!=g])
check('second moment envelope',[s>=0,s<=1,x>=0,x<=1,x*s>1])
check('decision in 1e-13 units',[(s/25>2)!=(s>50)])
check('proxy fails nominal target',[d>=3.84,d<=3.85,d>=4])
check('response cannot exceed .023 under limit',[d>=3.84,s>=0,s*d<=.088,s>=.023])
