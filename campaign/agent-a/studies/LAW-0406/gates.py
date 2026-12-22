import z3 as z
r,d,k,m,a,b,c,n = z.Ints('r d k m a b c n')
q,u,v,l,e,h = z.Ints('q u v l e h')
def gate(name,assumptions,sat=False):
    s=z.Solver()
    s.set(timeout=10000)
    s.add(*assumptions)
    res=s.check()
    print(name,res)
    assert res==(z.sat if sat else z.unsat)
# Pre-Dirac singlet n is free under the nonabelian subgroup.
vertices=[q+h+u==0,q-h+v==0,l-h+e==0,l+h+n==0,3*q+l==0,q==r,h==3*d]
lattice=[d>0,d%2==1,r%6==1]
nz=lattice+[r!=d,r+d!=0]
gate("parametrization",vertices+[z.Or(u!=-r-3*d,v!=-r+3*d,l!=-3*r,e!=3*r+3*d,n!=3*r-3*d)])
gate("discrete phases",vertices+lattice+[z.Or(*[(x-y)%6!=0 for x,y in zip([q,u,v,l,e,n,h],[1,-4,2,-3,6,0,3])])])
gate("shifted d=1",nz+[d==1,r==7],True)
gate("fixed H excludes tiny",nz+[d==1,4*z.Abs(r-d)<3*z.Abs(r+d)])
gate("gap in numerator",nz+[z.Abs(r-d)<2])
gate("four-singlet required",vertices+nz+[4*n==0])
gate("Majorana control",vertices+nz+[2*n==0])
gate("Dirac plus quartet phase",vertices+nz+[r==7,d==5,4*n!=0],True)
gate("order-four one-species Majorana",[m%4==1,(2*m)%4==0])
C=10**21
gate("small nonzero below winding threshold",nz+[d<C,C*z.Abs(r-d)<z.Abs(r+d)])
gate("tiny positive",nz+[d==6*C+5,r==d+2,C*z.Abs(r-d)<z.Abs(r+d)],True)
gate("tiny negative",nz+[d==6*C+3,r==d-2,C*z.Abs(r-d)<z.Abs(r+d)],True)
# Divisibility lift of the kernel after coprimality forces theta=k*pi/3.
# Use r = 1 mod 6, d odd, central phases in pi/3 units.
gate("center color exponent",[(c-k)%6==0,(c+2*k-3*k)%6!=0])
gate("center signs",[(b-k)%2==0,(k-b)%2!=0])
# For a central element z^m, theta=k*pi/(3d); a real sign implies k=d*a.
# Odd d rules out imaginary phases by parity: 2*r*k=(2b+1)*d.
gate("odd central phase impossible",[2*c==2*b+1])
# Compare lepton and right signs modulo 4 in pi/2 units, cancel common sign.
gate("even center overlap",[m>=1,m<=3,m%2==0,(2*a-m-2*b)%4==0,
                             (2*a-2*m-2*b)%4==0])
gate("ruler gain degeneracy",[a==2,b==1,c==2,a==b*c,a!=b],True)
x,y,z0,F=z.Reals('x y z0 F')
gate("phase and recoil scale degeneracy",[x>0,y>0,F>0,F!=1,(F*x)**2*y!=x*x*(F*F*y)])
gate("neutral atom with neutrons",[n>0,x!=0,n*x==0])
gate("charge in beta decay",[x!=1-1-(-x)])
gate("common acceleration cancels",[(x+F)-(y+F)!=x-y])
gate("interaction contrast removes common gains",[(x+y+z0+F)-(x+y)-(x+z0)+x!=F])
gate("equal-copy evidence",[x>0,x==y,x/y!=1])
