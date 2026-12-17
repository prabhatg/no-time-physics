import z3 as z
from itertools import combinations

def check(name,*p,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*p)
    a=s.check()
    print(name,a)
    assert a==expect
I=list(range(4))
swaps=[[j if k==i else i if k==j else k for k in I] for i,j in combinations(I,2)]
def sign(b,m):
    return -1 if b in m else 1
def wedge(p,m):
    return (-1)**sum(p[i]>p[j] for i,j in combinations(m,2))
def mono(name,rows,cols):
    # Entries Q[J,L] multiply two antisymmetric characters. On the right
    # a Dirac monomial transforms as a wedge, including permutation parity.
    table={(i,j):z.Real(name+str((i,j))) for i in rows for j in cols}
    conditions=[]
    for (i,j),entry in table.items():
        for b in I:
            conditions.append(entry==entry*sign(b,i)*sign(b,j))
        for p in swaps:
            pair=tuple(sorted(p[t] for t in i)),tuple(sorted(p[t] for t in j))
            conditions.append(entry==wedge(p,i)*wedge(p,j)*table[pair])
    target=table[rows[0],rows[0]]
    mismatch=z.Or([x!=(target if i==j else 0) for (i,j),x in table.items()])
    check(name,*conditions,mismatch)
    check(name+'_nonzero',*conditions,target!=0,expect=z.sat)
v=list(combinations(I,1))
f=list(combinations(I,2))
mono('scalar',v,v)
mono('maxwell',f,f)
mono('dirac',v,[m for k in range(5) for m in combinations(I,k)])
# The quartet's simultaneous permutation on index and spatial axis changes
# the result even in the presence of every permutation.
T={(a,b):z.Real('T%d%d'%(a,b)) for a in I for b in I}
c=[T[a,b]==T[p[a],p[b]] for a,b in T for p in swaps]+[x>0 for x in T.values()]
check('two_orbits',*c,z.Or([T[a,b]!=(T[0,0] if a==b else T[0,1]) for a,b in T]))
check('split',*c,T[0,0]*16==25,T[0,1]==1,expect=z.sat)
check('common_speed_implies_equal',*c,*[T[a,1]==T[a,0] for a in I],T[0,0]!=T[0,1])
t,x,y,w,S,P,B,m=z.Reals('t x y w S P B m')
check('contrast_sign',t>0,x>0,y>0,-x*y*(2*t+x+y)>=0)
check('time_coefficient',16*B==1,S>=0,S<=12,1-B*S<z.Q(1,4))
d=z.Reals('d1 d2 d3')
check('spatial_stiffness',16*B==1,*[z.And(v>=0,v<=4) for v in d],
      S==sum(d),P==sum(a*b for a,b in combinations(d,2)),S-B*P<3*S/4)
check('mass_shift',m>0,16*B==1,1+B*m*m<=1)
check('wilson_slope',w>1,2*w+w*w-1>=2*w*w)
check('stiffness_offset',w>0,w!=1,(2*w*w+2+w)<=5*w)
a,b,c,d=z.Reals('a b c d')
base=[a>0,b>0,c>0,d>0]
N=sum(x*x*y*y for x,y in combinations([a,b,c,d],2))
excess=N-6*a*b*c*d
gap=2*(a-b)**2*c*d
check('sharp_identity',excess-gap!=(a*b-c*d)**2+(a*a+b*b)*(c-d)**2)
check('sharp_bound',*base,(a*b-c*d)**2+(a*a+b*b)*(c-d)**2<0)
check('nontrivial_saturation',*base,excess==gap,a==4,b==1,c==2,d==2,expect=z.sat)
check('isotropy_iff',*base, a==b,c==d,a*b==c*d,z.Or(a!=b,b!=c,c!=d))
