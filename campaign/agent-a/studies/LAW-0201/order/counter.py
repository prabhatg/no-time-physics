from z3 import *
m,c,x,y,t,h,i,j,p,a,q=Reals('m c x y t h i j p a q')
def solve(name,terms,flag=unsat):
 s=SolverFor('QF_NRA');s.add(*terms)
 assert s.check()==flag
 print(name,flag)
solve('positive tag', [x>0,m>0,m<=1.99,t>3,x*x<=m*m+12*(8/t)**2,x>=12])
solve('clock alias',[t>0,c>0,t!=c,a>=0,a<1,q>=0,q<1,(1-a)*t==(1-q)*c],sat)
solve('coherent motion', [a==q,x!=y,a*x+q*(12-x)!=a*y+q*(12-y)])
solve('cancel by storage',[t>0,x!=y,p==-t/2,(t/2+p)*(x-y)!=0])
solve('silent erasure',[m>0,p==0,x==p*m,x==0],sat)
solve('gram bound',[x>=0,y>=0,p>=0,p*(x*x+y*y)<2*p*x*y])
solve('binary relation',[p>=0,p<=1,q>=0,q*q<=1-p*p,100*p*p>19,q>=.9])
for r in open('packing.log'):
    w,m,*d=map(int,r.split())
    assert min(d)>10**7
rows=[r.split() for r in open('capacity.log') if 'excluded' in r]
assert len(rows)==24 and all(int(r[-1])<int(r[4]) for r in rows)
print('packing failures',*[sum(int(r[6]) for r in rows[i:i+8]) for i in (0,8,16)])
