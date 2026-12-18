from itertools import product,permutations
import z3 as z
from fractions import Fraction as F
def test(name,*args,yes=False):
    m=z.Solver()
    m.add(*args)
    assert m.check()==(z.sat if yes else z.unsat)
    print(name,m.check())
    if yes:print(' ',sorted((str(x),str(m.model()[x])) for x in m.model()))
# Symmetric square of a transformed diagonal is invisible off-diagonal iff a_i b_j+a_j b_i=0.
# For a common real leaf change a=b all columns must be one-sparse.
a,b,c,d,u,v=z.Reals('a b c d u v')
test('diagonal leakage',a!=0,b!=0,a*b+b*a==0)
test('two independent changes escape common condition',a==1,b==1,c==1,d==-1,a*d+b*c==0,yes=True)
test('repeated class pair obstruction',u>0,a==0,b==u,c==0,a*c>=b*b)
# Uniform and uniform-times-axis controls with a common coefficient.
test('same calibration implies unequal responses',u>0,24*u==24*v,-8*u==8*v)
test('no common positive relative signs',u>0,v>0,a>=0,b>=0,a+b==-16*u*v)
test('one sign alone inconclusive',u==1,v==1,a>=0,a+b==-16*u*v,a==0,yes=True)
test('filter positivity',z.Or(a!=0,b!=0),(a**4-2*a*a*b*b+2*b**4)**2<=0)
test('unremoved rate ambiguity',a==3,b==10,c==6,d==5,a*b==c*d,b!=d,yes=True)
test('same length hidden resolution',a>0,c==3*a,b>0,d==b/3,a*b!=c*d)
# Multiplication of disjoint pair labels would need to agree on all regroupings.
P=[(0,1,2,3),(0,2,1,3),(0,3,1,2)]
def outputs(i,j,k,l):
    return {tuple(dict(zip((i,j,k,l),x+y))[m] for m in range(4))
            for x in permutations([k,l]) for y in permutations([i,j])}
groups=[outputs(*t) for t in P]
assert len(set.intersection(*groups))==0
print('possible oriented transformed labels',*[sorted(g) for g in groups])
# Calibration-normalized tensor limits from explicit symmetric amplitudes.
s=[(-1,-1,-1),(-1,1,1),(1,-1,1),(1,1,-1)]
for name,w in [('scalar',lambda x,y:1),('mixed',lambda x,y:y[0]),
               ('plus',lambda x,y:x[0]*y[0]-x[1]*y[1]),('cross',lambda x,y:x[0]*y[1]+x[1]*y[0])]:
    T={(i,j):w(s[i],s[j]) for i,j in product(range(4),repeat=2)}
    raw=sum(T[i,j]*T[k,l] for i,j,k,l in permutations(range(4)))
    pos=sum((T[i,j]+T[j,i])**2 for i in range(4) for j in range(i+1,4))
    print(name,'original',F(raw,24),'primitive pairs',F(pos,24))
    assert (raw,pos)==dict(scalar=(24,24),mixed=(-8,8),plus=(64,64),cross=(-32,32))[name]
# Independent invertible maps. Put A=I by a common input basis change for antisymmetric tensors.
# For each k!=l output, its bilinear coefficient matrix must be symmetric.
H=[[z.Real('H%d%d'%(i,j)) for j in range(4)] for i in range(4)]
eq=[]
for k,l in product(range(4),repeat=2):
    if k==l:continue
    def entry(i,j):return int(k==i)*H[l][j]+int(l==i)*H[k][j]
    for i,j in product(range(4),repeat=2):eq.append(entry(i,j)==entry(j,i))
test('two-time antisymmetry forces proportional maps',*eq,z.Or(*[H[i][j]!=(H[0][0] if i==j else 0) for i,j in product(range(4),repeat=2)]))
