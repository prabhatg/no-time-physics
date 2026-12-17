"""Exact integer, discrete and real tests. SAT witnesses are existence tests."""
from z3 import *
def test(label,expect,*args):
    s=Solver()
    s.add(*args)
    r=s.check()
    print(label,r)
    assert r==expect
p,l,c,n,h,a,b,x,e,t=Ints('p l c n h a b x e t')
base=[p==2,h==0,p+l+c==0,-p+2*n==0,n+l+h==0,n+c-h==0,
      a-l==x-n,b-c==x-n,a+e==0,-b+t==0,e+t==0]
test('unshifted_scalar_stable_parity',unsat,*base,a==l,a%2==0)
test('SM_neutral_decays',sat,*base,e==0,a==0,b==0,x==2,l==-1,c==-1,n==1)
test('minimal_unique',unsat,*base,e==0,Or(a!=0,b!=0,x!=2,l!=-1,c!=-1,n!=1))
# linear charged monomials with neutral Higgs insertions, at most 4 scalars
forbidden=[a+2*i for i in range(-2,3)]+[x+2*i for i in range(-3,4)]
ok=[v!=0 for v in forbidden]+[a>=0,a%2==0]
test('no_smaller_tadpole_free',unsat,*base,*ok,a<6)
test('one_shift',sat,*base,*ok,a==6,b==6,x==8)
test('odd_fermion_to_even',unsat,*base,a%2==0,2*Int('j')+l==0)
test('bare_gap',unsat,*base,Or(l+c==0,n==0))
# signed masses and color parity
d,u,v,q,w=Ints('d u v q w')
C=d+u+v+2*(q+w)
E=2*d+8*(u+v)+10*(q+w)+6
signs=[Or(j==1,j==-1) for j in [u,v,q,w]]+[d==1,E==8*C]
test('odd_QCD',unsat,*signs,(-2*C)%2!=0)
test('ratio_allows_walls',sat,*signs,C==3)
test('fixed_weak',unsat,*signs,q+w==0,u+v==0,C!=1)
# residual parity for finite even cyclic charges and all integers
r,s,k=Ints('r s k')
test('cyclic_parity',unsat,k>0,r*2+1==2*k*s)
test('portal_forbidden_cyclic',unsat,k>0,(-p+p-a+a)%k!=0)
# identical charge assignment, two independent positive portal coefficients
y,f,g=Reals('y f g')
test('match_allowed',sat,*base,*ok,a==6,y>0,f==y*y,g==y*y)
test('split_allowed_same_charges',sat,*base,*ok,a==6,y>0,f==y*y,g==2*y*y,g!=f)
test('universal_matching',unsat,*base,*ok,y>0,ForAll(g,Implies(g>0,g==y*y)))
# neutral scalar matrix characteristic polynomial
A,B,z,T,P,X,Y=Reals('A B z T P X Y')
def det(l,x,y):
    return (A+T-l)*(A-l)*(B+T-l)-z*T*((A-l)*x+(A+T-l)*y)
test('pencil',unsat,z>0,T>0,det(A,X,Y)==det(A,P,0),det(A+T,X,Y)==det(A+T,P,0),Or(X!=P,Y!=0))
test('wrong_assignment',unsat,z>0,T>0,P>0,det(A+T,P,0)==0)
# duration and length rivals. Equal cycle and horizon counts, even fixing f.
F,M,H,D,R,V=Reals('F M H D R V')
invariant=[F>0,M>0,H>0,D>0,R>0,V>0,M*D==10,H*R==1,R*R==25*V*V]
test('separation_free_at_fixed_cycles',sat,*invariant,F==1,M==1,V==2)
test('another_separation',sat,*invariant,F==1,M==1,V==1)
test('duration_free_at_fixed_network',sat,*invariant,F==1,V==1,D==4)
test('known_ratio',unsat,*invariant,M==2*H,D!=5*R)
