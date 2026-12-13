"""Exact event probabilities. ? denotes a missing tag in the evaluation distribution.
No event or elapsed-time rule is used to turn absence into a local observation.
"""
import csv,itertools
from fractions import Fraction as Q
def prob(a,b):return Q(b*b,a*a+b*b)
p=prob(14,16);q=prob(8,4); rival=prob(14,12)
assert (p,q,rival)==(Q(64,113),Q(1,5),Q(36,85))
print('origin hyper',p,'offset',q,'origin rival',rival)
assert Q(9,16)*p/(1-p)==rival/(1-rival)
def product(a,b,h):
    left=[a*h,(1-a)*h,1-h];right=[b*h,(1-b)*h,1-h]
    return [[x*y for y in right] for x in left]
def sumrows(M):return list(map(sum,M))
def margins(M):return sumrows(M),sumrows(zip(*M))
def accounting(M):
    x,y=M[0][1],M[1][0]
    same=M[0][0]+M[1][1]
    lost=1-x-y-same
    assert min(sum(M,[]))>=0 and sum(sumrows(M))==1
    assert lost==sumrows(M)[2]+M[0][2]+M[1][2]
    return [x,y,same,lost,x+y,Q(x,x+y) if x+y else 'NA']
def extreme(rows,cols):
    # First exhaust the incorrect tag, then avoid a correct tag if possible.
    a,b,m=rows;c,d,l=cols
    y=min(b,c)
    x=max(0,a+d+y-1)
    M=[[min(a,c-y),x,0],[y,min(b-y,d-x),0],[0,0,0]]
    for i in [0,1]:
        M[i][2]=rows[i]-sum(M[i])
        M[2][i]=cols[i]-M[0][i]-M[1][i]
    M[2][2]=m-sum(M[2])
    assert margins(M)==(rows,cols) and min(sum(M,[]))>=0
    assert x-y==max(-min(b,c),a+d-1)
    return M
# Test sharp constructions for every marginal table in eighths.
simplex=[[Q(i,8),Q(j,8),Q(8-i-j,8)] for i in range(9) for j in range(9-i)]
for left,right in itertools.product(simplex,repeat=2):
    accounting(extreme(left,right))
print('exact marginal pairs',len(simplex)**2)
with open('events.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('acceptance rule RR RD Rmiss DR DD Dmiss missR missD missmiss success error concordant missing retained conditional'.split())
    for h in (Q(1),Q(4,5),Q(1,1+p-q),Q(1,2),Q(0)):
        ref=product(p,q,h)
        for label,M in [('independent',ref),('adversarial',extreme(*margins(ref)))]:
            r=accounting(M)
            w.writerow([h,label,*sum(M,[]),*r])
            print(h,label,'s e equal missing retained cond',*r)
assert accounting(product(p,q,1))[-1]==Q(256,305)
assert accounting(extreme(*margins(product(p,q,1))))[-1]==Q(320,433)
assert accounting(extreme(*margins(product(p,q,Q(1,2)))))[:2]==[0,Q(1,10)]
assert Q(1,1+p-q)==Q(565,772)
# Factorization test with unequal source and tag weights and complete phase-space cuts.
for r0,r1,a,b in itertools.product([Q(1),Q(1,3),Q(1,8)],repeat=4):
    x=r0*a*p*r1*b*(1-q)
    y=r0*b*(1-p)*r1*a*q
    assert x/y==Q(256,49)
print('81 independent separable examples. Efficiency ratio 9/16 impersonates the origin rival.')
# Post-freeze cross-sector consequence. Use ONLY N=1 photon readings.
ph={}
with open('photons.csv') as f:
    for row in csv.DictReader(f):
        if row['sector'] in ('1_bound','1_large'):
            ph[Q(row['t'])]=Q(row['A'])
e=Q(1,1000)
a0=ph[0]; h=Q(1,32); s=Q(1,2)
b0low=(a0-ph[h]-2*e)/(2*h)
b1up=(a0-ph[s]+2*e)/(2*s)
pmin=prob(a0+e,b0low)
qmax=prob(ph[s]-e,b1up)
rmin=pmin*(1-qmax)/(qmax*(1-pmin))
assert b0low>a0+e and b1up<ph[s]-e and pmin>qmax
for name,val in [('origin B lower',b0low),('offset B upper',b1up),('origin P lower',pmin),
                 ('offset P upper',qmax),('double odds lower',rmin),
                 ('independent conditional lower',rmin/(1+rmin)),
                 ('sufficient acceptance',1/(1+pmin-qmax))]:
    print(name,val,'%.9f'%val)
# No incoming time variable. Both allowed orders of storing the photon
# records, forward and reversed here, use exactly the same inequalities.
from itertools import permutations
def policy(items):
    if len(items)!=3:return None
    A=dict(items)
    if set(A)!={0,h,s}:return None
    lo=(A[0]-A[h]-2*e)/(2*h)
    hi=(A[0]-A[s]+2*e)/(2*s)
    return 'origin' if lo>A[0]+e and 0<=hi<A[s]-e else None
data=[(u,ph[u]) for u in (0,h,s)]
for perm in permutations(data):
    assert policy(perm)=='origin' and policy(perm[:-1]) is None
    assert policy((*perm[:-1],perm[0])) is None
print('Three-record policy commits on all six orders. Absent and duplicate keys abstain.')
