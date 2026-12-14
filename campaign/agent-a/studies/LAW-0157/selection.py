"""Necessary chiral selection rules and an EFT discriminator. No geometric inputs."""
from itertools import product
import z3 as z
names="QudLeNUD"
q,u,d,l,e,n,a,b=v=z.Ints(" ".join(names))
B=q-u-d
BL=B-3*l+3*e+3*n
Y=q-4*u+2*d-3*l+6*e+3*a-3*b
s=z.Solver()
s.add(*(x>=0 for x in v),sum(v)<=4,z.Or(B==3,B==-3),BL==0,Y==0)
labels=[]
while True:
    status=s.check()
    if status==z.unsat: break
    assert status==z.sat
    m=s.model()
    labels.append("".join(c*m[x].as_long() for c,x in zip(names,v)))
    s.add(z.Or(*(x!=m[x] for x in v)))
assert sorted(labels)==['QQQL','uddN','uude']
print("visible |ΔB|=1 Y=B−L=0 through degree four",sorted(labels))
# Check spinor weights derived from even exterior powers of the vector five.
# Q: color+weak, u: two color, e: two weak, d: two color+two weak,
# L: three color+weak, N: none. All shifted by -(3t+2h)/2.
independent=0
for x,y,k,r in product(range(3),repeat=4):
    if not (x*r-y*k)%3:continue
    independent+=1
    for t,h in ((x,k),(y,r)):
        spin=[(i*t+j*h-2*(3*t+2*h))%3 for i,j in
              [(1,1),(2,0),(2,2),(3,1),(0,2),(0,0)]]
        w=dict(zip(names+"TA",spin+[h,-h,t,-t]))
        ops=labels+"QuU QdD LeD LNU QQT ueT dNT QLA udA".split()
        assert all(sum(w[f] for f in op)%3==0 for op in ops)
assert independent==48
print("invariant quartics, Yukawas and triplet vertices for",independent,"independent embeddings")
# Can a discrete R charge allow both sources and a direct mass, but ban their product?
# General additive argument below applies for fixed modulus. Allow each source a distinct charge.
i,j,t,a,w=z.Ints("i j t a w")
for p in range(2,101):
    s=z.Solver()
    s.add((i+t-w)%p==0,(j+a-w)%p==0,(t+a-w)%p==0,(i+j-w)%p!=0)
    assert s.check()==z.unsat
print("single-pair symmetry protection impossible with both sources and mass for cyclic orders 2 through 100")
# Explicit two-pair EFT, matter has charge 1, Higgs 0, W 2, triplets and antitriplets 0 or 2.
ok=lambda *xs:sum(xs)%4==2
assert ok(1,1,0) and not ok(1,1,2) and not ok(1,1,1,1) and not ok(1,1,1)
mass=[[ok(x,y) for y in [0,2]] for x in [0,2]]
assert mass==[[False,True],[True,False]]
# The (1,1) inverse entry is zero for arbitrary nonzero off-diagonal masses.
b,c,u,v=z.Reals("b c u v")
s=z.Solver()
s.add(b!=0,c!=0,b*v==1,c*u==0,u!=0)
assert s.check()==z.unsat
print("two-pair Z4R case: off-diagonal mass, inverse 11 zero, ΔB quartics forbidden")
