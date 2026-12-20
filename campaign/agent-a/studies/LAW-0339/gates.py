from z3 import *
from pathlib import Path
import sys
def check(name,want,*args,logic='QF_NRA'):
    s=SolverFor(logic);s.set(timeout=20000);s.add(*args)
    f=Path('smt',name+'.smt2')
    if '--write' in sys.argv:f.write_text(s.to_smt2())
    # SMT parser expands let binders. Names of printer-generated temporaries are immaterial.
    old=parse_smt2_string(f.read_text())
    new=parse_smt2_string(s.to_smt2())
    assert len(old)==len(new) and all(eq(x,y) for x,y in zip(old,new)),name
    out=s.check()
    print(name,out)
    assert out==want
    if out==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in [*args,*old])
        witness=f.with_suffix('.model')
        if '--write' in sys.argv:
            vs=sorted(z3util.get_vars(And(*args)),key=str)
            witness.write_text(''.join(f'(define-fun {z} () {z.sort()} {m.eval(z).sexpr()})\n' for z in vs))
        # Replace declarations by archived ground definitions, including algebraic roots.
        ground=witness.read_text()+'\n'.join(z for z in f.read_text().splitlines() if not z.startswith('(declare-fun'))
        terms=parse_smt2_string(ground)
        assert len(terms)==len(old) and all(is_true(simplify(t)) for t in terms),name
x,y,t,r,u,v,w,h,k,s,g,b,a,c=Reals('x y t r u v w h k s g b a c')
check('ensembleInvariant',unsat,(1+x)/2+(1-x)/2!=1)
check('validPort',unsat,x>=-1,x<=1,Or((1-x)/2<0,(1-x)/2>1))
check('phaseFlip',sat,x>0,x<1,y==-x,(1-y)/2>(1-x)/2)
check('marker',sat,x==Q(1,2),y==Q(1,2),t<0,1+2*x*y*t-x*x-y*y-t*t>=0)
check('saturated',unsat,x==1,y==1,t<1,1+2*x*y*t-x*x-y*y-t*t>=0)
check('translation',unsat,(x-h)**2+(x-k)**2!=2*(x-(h+k)/2)**2+(h-k)**2/2)
check('visibility',unsat,v>=0,b>=0,t*t<=v*b,1+5*v/8+(v*b-t*t)/16<1)
check('extraNoise',sat,v==Q(32,81),t==v,b==5*v,(v*b-t*t)/16>0)
check('work',unsat,v>0,s==5*v/8,s*4/5!=v/2)
check('area',sat,r==1,c==Q(8,9),a==4,b==Q(4,9),r*c*c==a*b*b)
check('reset',unsat,x!=y,(x*x+y*y)/2==((x+y)/2)**2)
check('coherentBell',unsat,s>0,s<1,g>s,2*(1-s*s+g*s)<=2)
check('drive',sat,s>0,s<1,g>0,g<s,2*(1-s*s+g*s)<2)
check('classicalCHSH',unsat,*[q*q==1 for q in (x,y,u,v)],x*(u+v)+y*(u-v)>2)
check('singularSymmetric',sat,x==2,1-x*x/4==0,1+x*x/4>0)
check('gain',unsat,x>0,r>=5,c==Q(8,9),y>=x*r*c,y<=4*x)
check('telescope',unsat,(x-y)*v+(u-v)*x!=x*u-y*v)
check('product',unsat,x>=0,y>=0,(1+x/4)*(1+y/4)<1+(x+y)/4)
check('angularTwin',sat,x>0,y>0,x!=y,x*y==1,x==4)
check('singleton',unsat,x>0,x<=1, y==2*x*x, y>2*x)
check('rowWidth',sat,v>0,v<1,b==1/(4*v),v+b>1)
check('massShift',unsat,r>0,v>0,2*r*v==1,r*v!=Q(1,2))
check('geometryWitness',sat,r==1,t==0,x==1,y==0,x*(1+t)/2+y*(1-t)/2!=r)
# Enumerate actual histories. Detect equal-count and equal-degree counterexamples to one variance.
from records import D,I,Q as fq,fmpq_mat,permutations
from fractions import Fraction as Fr
def real(z):return RealVal(str(z))
for n in [1,2,3,4]:
    table=[]
    for p in permutations(range(n)):
        G=D(p).inv();H=[]
        for j in range(n+1):
            A=D([x+(x>=j) for x in p]+[j]);H.append(fmpq_mat([[-A[n,i] for i in range(n)]])*G)
        dot=lambda h,k:(h*k.transpose())[0,0]/2
        for j in range(n):
            for l in range(j+1,n+1):
                d=H[j]-H[l];e=H[j]+H[l];V=dot(d,d);B=dot(e,e);T=dot(d,e)
                table.append((V,(1+5*V/8+(V*B-T*T)/16)**2+T*T/4))
    choose=lambda z,i:Or(*[And(i==idx,v==real(m),z==real(k)) for idx,(m,k) in enumerate(table)])
    check('sameVariance'+str(n),unsat if n==1 else sat,choose(x,a),choose(y,b),x<y,logic='QF_LRA')
# Quantum-measure tests. x,y contracted coherent real and imaginary parts,
# u the classical diagonal sum. Independent of class count.
check('coarsePSD',unsat,r>=0,r<=1,u>=0,r*(x*x+y*y)+(1-r)*u<0)
check('forbiddenTag',sat,r>1,x==0,y==0,u>0,r*(x*x+y*y)+(1-r)*u<0)
# Actual three-class test with an arbitrary contracted complex amplitude per class.
check('threeClassPSD',unsat,r>=0,r<=1,(a+c+x)**2+(b+g+y)**2>=0,a*a+b*b+c*c+g*g+x*x+y*y>=0,
   r*((a+c+x)**2+(b+g+y)**2)+(1-r)*(a*a+b*b+c*c+g*g+x*x+y*y)<0)
check('junctionPower',unsat,x>=2*y,t>=2*y,u>=2*y,w>=3,x+t+u+w<6*y+3)
check('contact',sat,x!=0,y==0,x+y!=0,y*y==0)
