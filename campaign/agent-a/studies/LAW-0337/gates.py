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
a,b,c,d,e,f,x,y,z,r,s,t,u,v,p,q=Reals('a b c d e f x y z r s t u v p q')
D=x*z-y*y
I=2*x+y-z
check('conformal',unsat,a==c,2*(a+c)!=4*a)
check('matrix',unsat,3*b*(a+c)**2/4+2*u*(c*c-a*a)+v*(c-a)**2 !=
      (3*b/4-2*u+v)*a*a+2*(3*b/4-v)*a*c+(3*b/4+2*u+v)*c*c)
check('volumeOnly',sat,a==c,a!=0,4*a==2*(a+c))
check('badTransform',sat,3*(a+c)**2/4!=3*a*a)
check('eh',unsat,c==u,a+c==v,Or(a!=v-u,c-a!=2*u-v))
check('solved',unsat,x*a+y*c==u,y*a+z*c==v,D*(c-a)!=(x+y)*v-(y+z)*u)
check('nullD',unsat,x*a+y*c==1,y*a+z*c==2,D!=0,(c==a)!=(I==0))
check('radiation',unsat,x*a+y*c==1,y*a+z*c==0,x*r+y*s==1,y*r+z*s==-1,r!=a-c)
check('pressureblind',sat,x==0,y==1,z==1,a+c==1,c==1)
check('nonreciprocal',sat,x==0,y==1,z==1,y*c==1,2*a+z*c==0,y*r==1,2*t+z*r==-1,t!=a-c)
check('singular',sat,D==0,I==0,x*a+y*c==1,y*a+z*c==2,a!=c)
check('twoProjectors',unsat,3*x==b-a,3*y==2*b+a,3*z==4*b-a,Or(D!=-a*b,I!=0))
check('sameTrace',sat,x+2*y+z==3,D<0,I!=0)
check('sameDelay',sat,z==1,y==1,x<0,D<0,x*a+y*c==1,y*a+z*c==0,a!= -1,c-a>0)
check('blindOptics',unsat,34*(u+t)+31*(v+2*t)-28*(u+t)-34*(v+2*t)!=6*u-3*v)
check('surface',unsat,x==3*t-31*s,y==1+t-65*s,z==1-t-127*s,I!=8*t)
check('waveWard',unsat,x==a+b+c,r+s==1,2*c*s+(x-a-b)*r-c*s!=c)
check('traceFree',unsat,6*t==1,b+2*c-8*t*c!=b+4*t*c)
check('energyNeutral',unsat,c>0,t!=0,u==4*t*c,v==8*t*c,Or(v!=2*u,u==0))
check('pressureAlias',sat,b+c>0,a>0,c>0,b+a==b+2*c)
check('sameRecords',sat,t>0,s>0,t*s==1,t!=1,r>0,p>0,r*t**4*(p*s)**4==r*p**4)
check('rankBlind',sat,t>1,a<b,b<c,t*a<t*b,t*b<t*c,b-a!=t*(b-a))
check('clockBlind',sat,a!=b,c!=d,a-c==b-d)
check('pulseMirror',unsat,a*100==56,b*100==144,t==1,a+b!=2*t)
check('sameMean',sat,a>0,b>0,a!=b,x>0,y>0,a*x==b*y)
check('positivePole',unsat,a>0,b>a,t>0,r>0,u*(a+t)==a*r,v*(b+t)==b*r,u>=v)
check('contactSwap',sat,a==1,b==4,t==1,r==1,u*(a+t)==a*r,v*(b+t)==b*r,u+a*x>v+b*x)
# Exact rational boxes for every primary high-density entry of the improved rule.
# The width is a sensitivity hypothesis, not a validated quadrature bound.
for row in Path('matrix792.dat').read_text().splitlines():
    d0,n,k,_,_,xx,yy,zz=row.split()
    if d0!='262144' or n!='192':continue
    tol=RealVal('1/100000')
    box=[Abs(v-RealVal(q))<=tol for v,q in zip((x,y,z),(xx,yy,zz))]
    check('window'+k,unsat,*box,Or(D>=0,Abs(x)>=.05,Abs(y-1)>=.05,Abs(z-1)>=.05,
          Abs(I)>=-D*RealVal('1/200'),Abs(z+D)>=-D/20,Abs(y+D)>=-D/20,Abs(x)>=-D/20))
from itertools import permutations
# A nonempty proper invariant set containing identity is equivalent to disconnection.
for n in (3,4,5):
    states=list(permutations(range(n)))
    mark={t:Bool('b'+str(i)) for i,t in enumerate(states)}
    for restricted in (0,1):
        edges=[]
        for st in states:
            for j in range(n-1-restricted):
                dest=list(st)
                dest[j],dest[j+1]=dest[j+1],dest[j]
                edges.append(mark[st]==mark[tuple(dest)])
        check('cut%d_%d'%(n,restricted),sat if restricted else unsat,mark[states[0]],Not(And(*mark.values())),*edges,logic='QF_FD')
m=Real("m")
check('variance',unsat,t>0,m>0,(t*m)**2*a==t*x,m*m*b==x,t*a!=b)
check('correlated',sat,a>0,x==a,y==a,z==a,x+y+2*z!=x+y)
check('gaugeTwin',unsat,a>0,b>a,x*(2+a)==2,y*(2+b)==2,x<=y)
check('volumeFree',unsat,t>0,x>0,y>0,a*(x+y)==x,b*(t*x+t*y)==t*x,a!=b)
check('pairedTwo',unsat,t>0,4*x==t,6*y==t,2*x!=3*y)
check('treeContact',sat,t==1,4*x==4*t,6*y==6*t,x==y)
check('forestBound',unsat,t>0,y>=0,2*y<=x,a*(t+y)==t,b*(2*t+x)==2*t,a<b)
