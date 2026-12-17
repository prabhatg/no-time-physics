import z3 as z
def check(title,*f,sat=False):
    s=z.Solver()
    s.set(timeout=10000)
    s.add(*f)
    c=s.check()
    print(title,c)
    assert c==(z.sat if sat else z.unsat)
q,u,d,l,e,n,x,y,b,c,g,j,i,k,t=z.Ints('q u d l e n x y b c g j i k t')
check('linear reduction',2*q+u+d==0,3*q+l==0,6*q+3*u+3*d+2*l+e+n==0,
    x==d+q,y==e-3*q,z.Or(u!=-q-x,d!=-q+x,l!=-3*q,e!=3*q+y,n!=3*q-y))
check('one generation mixed gravity floor',n==0,l+e==3,3*q+l==0,2*l+e==0,q!=1)
check('squared residues mod4',x>=0,x<4,(x*x)%4>=2)
check('squared residues mod3',*[z.And(a>=0,a<3) for a in (q,u,d)],(q+u+d)%3==0,(q*q+u*u+d*d)%3==1)
check('universal quark generation',g>=3,g<=8,j>=3,j<=8,g!=j,16*j+3*k==120,
      120*g+216*x==120*j+288*y,z.Implies(g==3,x%4<=1),z.Implies(j==3,(2*y)%3!=1))
check('same species type',g>=3,g<=8,j>=3,j<=8,g!=j,
      z.Or(120*g+216*x==120*j+216*y,120*g+288*x==120*j+288*y))
check('same-charge-moment shift witness',g==3,x==4,y==3,120*g+216*x==120*g+288*y,sat=True)
check('universal charge and Majorana',2*n==0,n==3*q-3,q!=1)
check('equal-W collision',g==3,j==6,16*g+3*k==120,15*j+3*t==120,43-8*g>0,43-8*j<0,sat=True)
check('electroweak sign',33-4*g>0,43-8*g>0,g>=6)
check('minimal positive',15*g-44>0,g<3)
check('hidden budget',16*g+3*k==120,g>=3,g<=8,g!=3,g!=6)
check('CKM connected two rows',q+d==3,u+d==3,q!=u)
s=z.Real('s')
check('held-out phase separation',s*s==2,s>0,z.Or(4*s-4<z.Q(1656,1000),4*s-4>z.Q(1657,1000)))
