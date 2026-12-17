"""Unbounded index, relative determinant lines, independent rotations and rival checks."""
import z3 as z
from itertools import product
import csv
a,b,s,h,j,k,c,u,g,n,r,x,y,t=z.Ints('a b s h j k c u g n r x y t')
d=a+b
def check(label,result,*clauses):
 S=z.Solver();S.add(*clauses)
 q=S.check()
 print(label,q)
 assert q==result
no,yes=z.unsat,z.sat
def pos(x):return z.If(x>0,x,0)
def index(x):return pos(x)-pos(-x)
# Right chiral index degree+1-R, left Fermi index degree-R with opposite measure sign.
C=3*index(a+1)+3*index(b+1)-3*index(a)-3*index(b)+4*index(-d)-4*index(-d)
minimal=index(-d)+index(-2*d)-index(-3*d-1)
check('signed six surplus all flux',no,C!=6)
check('signed unit surplus all flux',no,minimal!=1)
check('rotation cone',no,h>=0,j>=0,k>=0,c>=0,C+6*h+2*j+4*k+4*c==0)
check('minimal rotation cone',no,h>=0,j>=0,minimal+h+j==0)
check('unique negative weight',no,minimal+n==0,n!=-1)
check('pole permitted if regularity lost',yes,minimal+n==0,n<0)
check('charged insertion pays index',yes,minimal+r==0,r==-1)
# Tested deformation u selects weights 2,4,4,6. E chiral identity forces charge of Sigma.
check('fixed E',no,2+s==0,s!=-2)
check('mixed gauge-C fixes hidden p',no,s==-2,3-2*(s+h)==3,h!=2)
check('minimal p and lambda',no,-c-2*c+3*u==0,u!=c)
for q in [1,2]:
 check('p scalar '+str(q),no,a>=0,b>=0,-q*d-1>=0)
for dir in (a,b):
 check('unavailable coordinate '+str(dir),no,dir<0,x>=0,x==pos(dir+1),g>=0,x-g>0)
check('spectator only stabilizer diagonal',no,x==4*s,y==4*s,x!=y)
check('positive ray',no,x+y+s>0,x>=0,y>=0,s>=0,x+4*s==0,y+4*s==0)
check('wrong sign spectator ray',yes,x+y+s>0,x>=0,y>=0,s>=0,x-4*s==0,y-4*s==0)
check('FI derivatives miss positive beta',no,a>=0,b>=0,d>0,a==0,b==0)
check('FI source all degrees',no,3*a+2+3*b+2-(3*d+1)!=3)
for i,e in enumerate((a,b)):
 vis=5*d-3*e
 hid=4*d
 top=3*(3*d+1)-3*(e+1)
 check('global determinant line '+str(i),no,vis+hid!=top)
 check('omitted hidden degree '+str(i),no,a>=0,b>=0,d>0,vis==top)
check('meromorphic rival allowed',yes,x!=0,y!=0,x+y==0)
check('supported pieces opposite',no,x+y==0,x!=0,y==0)
check('quartic singular branch',no,c==0,h==0,j==0,k!=0,k==h*h-4*c*j)
# Three families on quotient require cover index 6. Single involution has at most two eigenphases.
check('Z2 cannot carry nonzero Z3 weight',no,t%3!=0,(2*t)%3==0)
check('single family spin10 neutral epsilon',no,x!=0,g!=0,g*x==0)
check('positive D at nonzero N',no,x>=0,y>=0,t>=0,x+y+t>0,x+y+t==0)
# Gauge and auxiliary anomaly table, independently keyed by names.
rows=[
 ('X',3,1,1,0,0,1,0),('Y',3,1,0,1,0,1,0),
 ('p1',1,1,-1,-1,1,0,1),('p2',1,1,-2,-2,1,0,1),
 ('hp',2,1,-1,-1,1,2,0),('Sigma',2,1,-1,-1,1,-2,0),('S',1,1,4,4,1,0,0),
 ('GX',3,-1,1,0,0,1,0),('GY',3,-1,0,1,0,1,0),('GH',6,-1,0,0,0,0,0),
 ('Lambda',1,-1,-3,-3,1,0,1),('Xi',1,-1,-4,-4,0,0,0)]
with open('indices.csv','w',newline='') as f:
 W=csv.writer(f,lineterminator='\n')
 W.writerow('field multiplicity chirality qx qy R C6 C1 a b index excess6 excess1'.split())
 for i,j in product(range(-2,5),repeat=2):
  S=[0,0]
  for row in rows:
   _,m,sg,X,Y,R,A,B=row
   idx=sg*m*(i*X+j*Y+(sg==1)-R)
   W.writerow([*row,i,j,idx,idx*A,idx*B])
   S[0]+=idx*A; S[1]+=idx*B
  assert S==[6,1]
for i,j in product((3,4),(3,4,5,6,7)):
 total=sum(v[1]*v[2]*v[i]*(v[j]-int(j==5 and v[2]==1)) for v in rows)
 assert not total
 print('anomaly',i,j,total)
