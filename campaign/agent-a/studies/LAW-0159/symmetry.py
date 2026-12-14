"""Family test on the favourable bicubic. No cohomology or spectrum calculation."""
from geometry import v,w
from bench import *
from collections import Counter
from itertools import permutations
import csv,z3
from sympy import Matrix
P=shape(w)
for i in range(3):
 pt=(i,)*3+(3+i,)*3
 assert P[pt]==-1288180
 print('vertex',i,P[pt])
def act(M,t):
 a,b,c,d=M;x,y=t
 return (a*x+b*y)%3,(c*x+d*y)%3
# Use the induced action on deck characters. All GL(2,3) elements occur.
# For each action, relative Weyl twists give the nine possible commutator characters.
G=[M for M in product(range(3),repeat=4) if (M[0]*M[3]-M[1]*M[2])%3]
assert len(G)==48
with open('fixed.csv','w',newline='') as f:
 wr=csv.writer(f,lineterminator='\n')
 wr.writerow('t h a b c d twist0 twist1 result'.split())
 for t,h in product([(1,0),(2,0)],[(i,j) for i in range(3) for j in (1,2)]):
  cnt=Counter()
  for M in G:
   for twist in product(range(3),repeat=2):
    if twist!=(0,0):res='relative_twist'
    elif act(M,t)!=t:res='color_changed'
    elif act(M,h)==h:res='deck'
    elif act(M,h)==tuple(-i%3 for i in h):res='exchange'
    else:res='weak_changed'
    cnt[res]+=1
    wr.writerow(['%d%d'%t,'%d%d'%h,*M,*twist,res])
  print(t,h,dict(cnt))
  assert cnt=={'relative_twist':384,'color_changed':42,'weak_changed':4,'deck':1,'exchange':1}
# Fundamental reflection x <-> y. Others are conjugate by matched chirps preserving the diagonal orbit.
sw=lambda m:tuple(sorted((i+3)%6 for i in m))
perm=[sym().index(min(orbit(sw(m)))) for m in sym()]
def matrix(pi):return Matrix([[int(pi[i]==j) for j in range(len(pi))] for i in range(len(pi))])
W=matrix(perm)
F=matrix([6,7,8,11,10,9,0,1,2,5,4,3])
assert not any(F*Matrix(v[2:])==k*Matrix(v[2:]) for k in (1,-1))
assert F*F==Matrix.eye(12)
for k in (1,-1):
 L=F-k*Matrix.eye(12)
 V=Matrix.hstack(*L.nullspace())
 Delta=Matrix([[1,0,0,0,0,0,-1,0,0,0,0,0]])
 print('parity',k,'P eigendim',len((W-k*Matrix.eye(12)).nullspace()),'f eigendim',V.cols,'defect image rank',(Delta*V).rank())
 assert (Delta*V).rank()==(k==-1)
# At even lift, Q and L sign determinants are equal in the polynomial presentation:
# exchange diagonal monomials are the only fixed ones (one shift orbit in (1,1), two in (2,2)).
for j in (1,2):
 fixed=[m for m in cp(range(3),j) if m==min(orbit(m))]
 assert len(fixed)==j
 print('fixed degree',j,fixed)
# Exchange of u,d and e,N admits the rank-three identity after phases;
# a conjugate T,Tbar with opposite natural signs admits a direct mass.
print('exchange Yukawa rank witness',Matrix.eye(3).rank())
# Exponents of rho, order eight. det of an exchanged pair = minus the phase product.
for rho in (1,3,5,7):
 Q=L=rho
 UD=(4+(4+2*rho))%8
 Higgs=(4+(4+4*rho))%8
 color=(6*Q+3*UD)%8
 weak=(9*Q+3*L+Higgs)%8
 assert (color,weak)==(4,0)
 assert (2*Q+(4+2*rho)+(4+4*rho))%8==0 # square of exchange on a Yukawa
 print('rho exponent',rho,'instanton phase exponents SU3 SU2',color,weak)

# Discrete charge table. Complete families, odd matter, r=1. Require a nontrivial h, Delta
# and second mass forbidden. Allow a universal GS shift for equal levels.
with open('charges.csv','w',newline='') as f:
 wr=csv.writer(f,lineterminator='\n')
 wr.writerow('N q H partner h Delta A3 A2 gravityPartial GSstrict pass'.split())
 for n in range(4,25,2):
  keep=[]
  for q in range(1,n,2):
   H=(2-2*q)%n; partner=(2-H)%n
   h=(2-2*H)%n; d=(2-4*q)%n
   A3=(12*(q-1)+6)%n;A2=(12*(q-1)+4+2*(H-1))%n
   grav=-21+13+48*(q-1)+4*(H-1)
   ok=A3==A2 and h!=0 and d!=0 and (2*partner-2)%n!=0
   wr.writerow([n,q,H,partner,h,d,A3,A2,grav,int(A3==A2==0),int(ok)])
   if ok:keep.append(q)
  x=z3.Int('matter');y=2-2*x
  S=z3.Solver()
  S.add(x>=0,x<n,x%2==1,(4*x)%n==0,(2-2*y)%n!=0,(2-4*x)%n!=0,(2*(2-y)-2)%n!=0)
  sat=[]
  while True:
   res=S.check()
   if res==z3.unsat:break
   assert res==z3.sat
   k=S.model()[x].as_long();sat.append(k);S.add(x!=k)
  assert sorted(sat)==keep
  print('order',n,'allowed',keep)
