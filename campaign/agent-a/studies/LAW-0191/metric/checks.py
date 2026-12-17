import z3 as z

def impossible(name,*facts):
    s=z.SolverFor("QF_NRA")
    s.add(*facts)
    assert s.check()==z.unsat,name
    print("unsat",name)
a,b,A,B,U,V,D,E,F=z.Reals("a b A B U V D E F")
# A and B as full-step moments, U and V as candidate sum moments
impossible("two halves",A*92>=45,B*3<=1, U==2*a,V==2*b+4*a*a,b>=a*a,100*U>=99*A,100*V<=101*B)
impossible("unequal sharp halves identity",U==a+b,V==a*a+b*b+4*a*b,V!=U*U+2*a*b)
impossible("disk sign",23*(E-D)<=2,8*D< -1,E==F*F)
# Uniform radial control. Cov(t^r,t) for r=1,2,3 = 1/12,1/12,3/40
j=z.Real('j')
conditions=[2*A==1,3*B==1,4*U==1,12*D==-j,12*E==-j,40*F==-3*j,D==-A]
f2=3*(B-2*A*A)+E-4*A*D
f3=5*(U-9*A*B+12*A**3)+F-9*(D*B+A*E)+36*A*A*D
impossible("accidental second match",*conditions,z.Or(j!=6,f2!=0,5*f3!=2*A**3))
impossible("line constraints",a-2*b==-1,a==b,D+3*(b-a)==1,z.Or(a!=1,b!=1,D!=1))
impossible("longitudinal ambiguity",U*(V*D)-U*V*D!=0)
for name,cs in [('diagonal blind spot',[a==2,2*b==3,a-2*b==-1,a!=b]),('unequal radii',[a+b==1,3*a*b==z.RealVal('1/2'),a>=0,b>=0])]:
    solver=z.SolverFor('QF_NRA')
    solver.add(*cs)
    assert solver.check()==z.sat
    print('sat',name)
c,d,C=z.Reals('c d C')
u=B-A*A
v=2*C-9*A*u
impossible('negative half eighth',A==2*a,B==2*b+4*a*a,C==2*c+18*a*b,D==2*d+32*a*c+36*b*b,d>=0,D-4*A*v-9*u*u<0)
