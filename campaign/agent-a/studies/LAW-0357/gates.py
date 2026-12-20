"""QF linear and low-degree exact reals. Every SAT query checked against its assignment."""
from z3 import Solver,Reals,Real,Or,And,sat,unsat,Not,is_true,RealVal
out={1:0,-1:0}
def test(label,ans,*conditions):
    s=Solver();s.set(timeout=8000);s.add(*conditions);r=s.check()
    print(label,r)
    assert r==ans
    if r==sat:
        m=s.model()
        assert all(is_true(m.eval(c,model_completion=True)) for c in s.assertions())
    out[r.r]+=1
a,b,c,d,f,g,h,j,k,l,m,n,p,r,s,t,u,v,w,x,y,z=Reals('a b c d f g h j k l m n p r s t u v w x y z')
test('frame-active',sat,d+f==0,f!=0)
test('interior-Ward',unsat,d+f==0,f==0,d!=0)
test('mean-only',sat,x+y==0,x!=0)
test('ensemble-vs-sample',sat,x+y==a+b,x*x+y*y!=a*a+b*b)
test('same-both-Hessians',sat,a==0,b==c,c!=0,b-c==0)
test('contact-fixed',unsat,a-b==a-c,b!=c)
test('tuned-field-poles',sat,k!=j,(k+j)*101==200,k==RealVal('0.25'))
test('pole-branch',unsat,(k*k-j*j)*101==200*(k-j),k!=j,101*(k+j)!=200)
test('extra-credit-split',sat,101*(k+j)==200,k*k!=j*j)
test('kinetic-positive',unsat,x*x+y*y<=0,Or(x!=0,y!=0))
test('response-null',unsat,p>0,a>0,b>0,p*(a+b)==0)
test('unseen-spacelike',unsat,x*x+y*y+z*z<=d*d,d>=0,d<z)
test('saturation',unsat,d>=0,x*x+y*y+z*z<=d*d,d==0,x!=0)
test('three-leg-balance',unsat,p+r==0,r==0,p!=0)
test('positive-disk',unsat,x*x+y*y<=d*d,d>=0,h>d,x+h<=0)
test('reverse-sign',sat,x*x+y*y<=d*d,d>0,h>0,h<d,x+h<0)
test('zero-angle',sat,p==0,x==p*y,x==0,y!=0)
test('relative-calibration',sat,c==d,d==1,a*c==1,a+3*b<0)
test('known-two-directions',unsat,a+b==c+d,a+4*b==c+4*d,a!=c)
test('new-contact',sat,a+b+c==0,a+4*b+16*c==0,a+9*b+81*c!=0)
test('three-terms',unsat,a+b+c==0,a+4*b+16*c==0,a+9*b+81*c==0,Or(a!=0,b!=0,c!=0))
test('sign-with-matched-poles',sat,x==y,u==v,b==-c,b>0)
test('rank-one',unsat,x==a*a,y==b*b,z==a*b,z*z!=x*y)
test('invisible-vertex',sat,x==1,y==1,z!=0,z*z!=x*y)
test('no-negative-tails',unsat,x>0,y>0,x+y<0)
test('lost-line',sat,x>0,y<0,x+y<0)
test('fixed-preparation',unsat,x==1,x+y==1,y!=0)
test('two-observers',sat,p>0,r>0,p+r==1,p!=r)
test('single-frequency',unsat,x==0,x*4!=0)
test('zero-first-positive-cubic',sat,x+2*y==0,x+8*y>0)
# Compact stresses on a plane as double curls of a potential. Clamp all exterior faces.
# For an independently varied arbitrary strain, equality of *every* contraction
# would force equality of tensor entries. Flat mechanics has no such data.
for n in (3,4,5):
    D=range(n);H=range(n+1)
    cells=[(i,j) for i in D for j in D]
    def fld(name):
        val={ij:Real(name+str(ij)) for ij in cells}
        return lambda i,j:val.get((i,j),0)
    A,B,C=fld('A'),fld('B'),fld('C')
    def div(F,G,i,j):return F(i,j)+G(i,j)-F(i-1,j)-G(i,j-1)
    closed=[div(F,G,i,j)==0 for F,G in [(A,B),(B,C)] for i in H for j in H]
    zero=[sum(F(i,j) for i,j in cells)==0 for F in (A,B,C)]
    # Plus strain varying in one direction. Additional spectator dimensions can be zero.
    q=sum(j*j*A(i,j) for i,j in cells)
    test('compact-components-'+str(n),unsat,*closed,Not(And(*zero)))
    test('opposite-wave-'+str(n),sat,*closed,*zero,q==2)
    test('missing-derivative-'+str(n),sat,*closed,*zero,q==-2)
    test('prescribed-Hilbert-'+str(n),unsat,*closed,q==2,q<0)
    test('boundary-omitted-'+str(n),sat,*[div(A,B,i,j)==0 for i,j in cells],Not(zero[0]))
print('totals',out[-1],'UNSAT',out[1],'SAT')
