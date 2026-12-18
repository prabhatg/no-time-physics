"""Z3 proofs by refutation and replayed witnesses. Pass --write for SMT-LIB."""
import sys
import z3 as z
from pathlib import Path
def query(name,conditions,sat=False):
    s=z.Solver()
    s.add(*conditions)
    if '--write' in sys.argv:Path('smt',name+'.smt2').write_text(s.to_smt2())
    else:assert s.to_smt2()==Path('smt',name+'.smt2').read_text()
    result=s.check()
    assert result==(z.sat if sat else z.unsat)
    if sat:
        m=s.model()
        assert all(z.is_true(m.eval(c,model_completion=True)) for c in conditions)
        print(name,'witness',*(str(k)+'='+str(m[k]) for k in sorted(m,key=str)))
    print(name,result)

u,v,w,n,p=z.Ints('u v w n p')
query('plane',[u-v==0,n+u+v+2*w==2*p,n%2==1])
query('parallel',[u+v==0,(u+v)%2==1])
query('split',[u+v==0,u==1,u%2==1],True)
query('center_swap',[u+v==0,u==1,(u+v)%2==0],True)
a,b,c=z.Reals('a b c')
query('dipole',[a+b==0,a+c==0,b+c==0,z.Or(a!=0,b!=0,c!=0)])
query('drop_symmetry',[a+b==0,a+c==0,b+c!=0,a==1],True)
# K4 reconstruction, no small-integer bound on admissible tensions.
sides=z.Ints('lower upper left right pos neg')
l,t,x,y,d,e=sides
force=[l+d==0,x+d==0,-l-e==0,y+e==0,t+e==0,-x-e==0,-t-d==0,-y-d==0]
query('K4',[*force,l==1],True)
query('K4_unique',[*force,z.Or(t!=l,x!=l,y!=l,d!=-l,e!=-l)])
query('K4_pair_only',[*force,(x+l+d)%2==1,(t+x+e)%2==0])
# Exact cut sums including negative traversals. Odd a winding set to +1
# for the shortest path search. Both signs of reference allowed.
for L in [5,6,8,12]:
    A,B,C,D=[[z.Int(f'{p}{i}') for i in range(L)] for p in 'ABCD']
    net=z.Int('net')
    base=[q>=0 for q in A+B+C+D]
    for i in range(L):
        base.extend([A[i]-B[i]==1,C[i]-D[i]==net,(A[i]+B[i]+C[i]+D[i])%2==0])
    query('length'+str(L),base+[sum(A+B+C+D)<2*L])
    query('pinned'+str(L),base+[net==0])
    query('equal'+str(L),base+[(1+net)%2==1])
    query('bound'+str(L),base+[net==-1,sum(A+B+C+D)==2*L],True)
# A relative and a common charge count, both arbitrary.
query('any_equal',[(u+v+w+n)%2==0,(u-v+w-n)%2==1])
# Energy calibration and independent count ambiguity.
t,h,J,y=z.Reals('time h J rod')
query('clock',[t>0,h>0,J>0,z.Or((t/2)*(2*h)!=t*h,(t/2)*(2*J)!=t*J)])
query('rod',[y==1,3*y!=y],True)
