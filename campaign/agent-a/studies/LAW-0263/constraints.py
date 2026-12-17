from z3 import *
def test(name,expect,*q):
    s=Solver();s.add(*q)
    r=s.check();print(name,r);assert r==expect
l,c,n,w,p,q,d=Ints("l c n winding parity q d")
# p=1 labels odd, SM and Phi even; Majorana and Dirac mass terms
base=[2*n==0, l+c+w==0, Or(l+n==0,c+n==0), p==1, d+2*q==1]
# q is net quark doublet winding, d net winding over D,D2
for k in [-1,0,1]:
    s=Solver();s.add(*base,w==k,q==0)
    a=[]
    while s.check()==sat:
        h=s.model();r=[h[z].as_long() for z in (l,c,n,w,p,q,d)]
        a.append(r);s.add(Or(*[z!=i for z,i in zip((l,c,n,w,p,q,d),r)]))
    assert s.check()==unsat and len(a)==(1 if k==0 else 2)
    print('enumerated',sorted(a))
    test('universal_'+str(k),sat if k==1 else unsat,*base,w==k,3*q+w==1,2*d+q+3*w==5)
    test('both_'+str(k),sat if k==0 else unsat,*base,w==k,l+n==0,c+n==0)
test('no_parity_mixing',unsat,*base,p==0)
test('neutral_cannot_forbid_opposite_by_PQ',unsat,*base,w==0,c+n!=0)
test('neutral_common_even_unbounded_q',unsat,*base,w==0,3*q==1)
test('no_number_violation',unsat,l==1,c==-1,2*n==0,Or(l+n==0,c+n==0))
A,B,C,F,G=Reals('A B C F G')
for label,lb in [('LD2wide',39558000),('LQwide',8368),('LD2narrow',7560),('LQnarrow',1.59),('DD2',.215),('D10',.0156)]:
    # normalized samples at three evenly spaced points. A,B arbitrary affine controls
    E=RealVal(str(lb));cap=RealVal('.052662')
    vals=[A,A+B,A+2*B+4*E]
    test('affine_'+label,sat if lb<.052662 else unsat,*[Abs(h)<=cap for h in vals])
    test('saturation_'+label,sat,*[Abs(h)<=E for h in vals])
    test('curved_'+label,sat,*[vals[i]+C*i*i==0 for i in range(3)])
test('two_scale_zeros',unsat,2*A==3,A==1)
test('two_finite_terms',sat,2*A-3+B==0,A-1+C==0)
# profile c0+c1*z+c2*z²
test('low_degree',unsat,A==0,A+B==1,A+3*B==1)
test('unique_soft',unsat,A==0,A+B+C==1,A+3*B+5*C==1,Or(B!=2,C!= -1))
test('same_cold_distinct_origin',sat,A==0,A+B+C==1,A+3*B+5*C==1)
test('same_cold_different_contact',sat,A==0,A+B+C+F==1,A+3*B+5*C+7*F==1,6*B+20*C+42*F!= -8)
test('higher_winding_mixing',unsat,l+c+1==0,l+c+1+2*(1-1)!=0)
test('temp_hidden',sat,A==2500,B==10000,C==1,F==4,C*B==F*A)
test('absolute_clock',sat,A==2,B==3,F==6,G==1,A*B==F*G,A!=F)
test('absolute_ruler',sat,A==3,B==5,F==15,G==1,A*B==F*G,A!=F)
# Exact charge-blind polynomial comparison, allowing arbitrary parity-even radial powers
for order in [2,3,4,5]:
    p=[Real('p'+str(i)) for i in range(order+1)]
    cond=[sum(p)==1,sum((2*i+1)*a for i,a in enumerate(p))==1,p[0]==0]
    test('flat_'+str(order),sat,*cond)
    test('hide_contact_'+str(order),sat if order>=3 else unsat,*cond,sum((2*i+1)*2*i*a for i,a in enumerate(p))==0)
