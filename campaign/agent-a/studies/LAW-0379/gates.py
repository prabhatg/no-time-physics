from z3 import *
from collections import Counter
stats=Counter()
def check(key,expected,*conds):
 s=Solver()
 s.set(timeout=10000,random_seed=4)
 s.add(*conds)
 r=s.check()
 assert r==expected,(key,r)
 stats[str(r)]+=1
 print(key,r,end=' ')
 if r==sat:
  m=s.model()
  assert all(is_true(m.eval(c,model_completion=True)) for c in conds)
  print(*[str(k)+'='+str(m[k]) for k in sorted(m.decls(),key=str)])
 else:print()
g,m,h,c,k,r,t,n,f=Reals("g m h c k r t n f")
obs=[g+m+2*t+k+n-2*r,k+r,h+2*k+t-m,c+k+t,n]
target=g+2*m-h-c
for i,key in enumerate("FXPWN"):
 check("drop-"+key,sat,*[z==0 for j,z in enumerate(obs) if i!=j],target==1)
check("closure",unsat,*[z==0 for z in obs],target!=0)
check("unknown-force-gain",sat,obs[0]+f==0,*[z==0 for z in obs[1:]],target==1)
for y in [c,h,g,r,t]:
 check("unit-"+str(y),sat,*[z==0 for z in obs],y==1)
x,y,a,b,u,v=Reals("x y a b u v")
check("dark-tracer",sat,x+y==0,x==1)
check("bare-offset",sat,x+y==1,x==-2)
check("two-branches",sat,x==4,y*y==4,y>0,x!=y)
check("known-mark",unsat,x>0,y>0,x*(1+y)==y*(1+x),x!=y)
check("one-route",sat,x==8,x+y==5)
check("swap",unsat,x+y==3,x-y==1,x!=2)
check("switched-gains",sat,x+y==3,x-v==1,x==3)
check("cold",unsat,a>=0,a<=0,a!=0)
check("with-stiffness",sat,b*25==1,a*100==-1,b+a>0,a<0)
check("passive-port",unsat,u>0,v>u,a!=0,a*v==a*u)
check("separate-ports",sat,v==1000,u==1,a*v==b*u,b*250==-1)
check("matched-zero",unsat,10*x<=41,10*x>=37,10*x>=43,10*x<=47)
check("beam-offset",sat,10*x==39,10*(x+y)==45)
check("proper-duration",sat,x>0,y>0,x==2,x*y==1)
check("proper-span",sat,x>0,y>0,x==3,x*y==1)
check("common-density",unsat,x>0,y>0,a>0,a*x==a*y,x!=y)
check("contact",sat,x==1,y+x==0)
check("rank-one",unsat,x*y==a,b==x*x,u==y*y,a*a!=b*u)
check("tag-loss",unsat,60*x>=17,3*x<=1,60*y>=37,3*y<=2,x==y)
check("pressure-loop",unsat,a-b==x-y,x!=y,a==b)
print(dict(stats))
