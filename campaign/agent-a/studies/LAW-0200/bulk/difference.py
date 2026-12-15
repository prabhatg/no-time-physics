from running import *
from z3 import Real,Solver,unsat
def ticks(x):
 def lo(y):return int((10**11*y).lower().floor().unique_fmpz())
 return lo(x),-lo(-x)
K={}
for row in csv.reader(open('cert.csv')):
 W,L,b,q,*n=map(int,row)
 if L==4*W and q==8:K[W]=interval(*n[12:14])
for row in csv.reader(open('near.csv')):
 W,p,*n=map(int,row)
 a,l,b,h=map(interval,n[::2],n[1::2])
 m=Real('m');s=Solver()
 bounds=[]
 for q,t in [(A(1)/4,a),(A(1)/2,b)]:
  u=q*q
  width=u*prediction(q)/100
  center=u*K[W]-100*width+(p*p-u)*t
  low=ticks(center-width)[0];high=ticks(center+width)[1]
  s.add(m>=low,m<=high);bounds.extend([low,high])
 assert s.check()==unsat
 r=Solver();h=Real('h')
 r.add(m>=bounds[0],m<=bounds[1],h>=bounds[2],h<=bounds[3],m<=h)
 assert r.check()==unsat
 print(W,*bounds,s.check(),r.check())
