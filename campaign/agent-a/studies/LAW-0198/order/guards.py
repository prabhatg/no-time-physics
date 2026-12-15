"""Exact finite checks of the collision, identifiability and energy budget."""
from z3 import *
def claim(name,terms,q=unsat):
    s=SolverFor('QF_NRA')
    s.add(*terms)
    r=s.check()
    assert r==q
    print(name,r)
a,b,t,x,y,m,n,p,z=Reals('a b t x y m n p z')
claim('resonant rotation norm',[(a-t*b)**2+(t*a+b)**2!=(1+t*t)*(a*a+b*b)])
claim('no off-resonant swap',[a!=b,a*t==t*b,t!=0])
claim('stationary two-energy effect',[a!=b,a*x==b*x,a*y==b*y,Or(x!=0,y!=0)])
claim('exhausted source',[z==1,a+b==z,a==1,b>0])
claim('equal response through linear order',[(1+x)*(1-3*x*x)!=(1+x)-3*x*x-3*x*x*x])
claim('one-record Hellinger',[n>1,(n-1+a*b)**2+(n-1)*(a-b)**2!=(n-1+a*a)*(n-1+b*b)])
claim('product success bound',[a>=0,a*a<=Q(8120,10**6),(1+a)/2>Q(546,1000)])
claim('charged triple threshold',[m>0,p>=Q(801145,10**6),p<=1,a>=m,b>=3*m,
                                  (1-p)*a+p*b<=Q(26,10)*m])
claim('passive single bypass',[m>0,p>=Q(801145,10**6),p<=1,a>=m,b>=m,
                               (1-p)*a+p*b==m],sat)
claim('incoming energy at p/m at most 2',[m>0,p*p<=4*m*m,a*a==m*m+p*p,
                                        a>=Q(26,10)*m])
for size in [20,128,256,512,1024]:
    # distinguishable occupation states with two identical bosons and one antiparticle
    k,q,l=min((k,i,k-i) for k in range(2,40) for i in range(1,k)
                 if i*(i+1)*(k-i)>=2*size)
    assert len({(i,j,h) for i in range(q) for j in range(i,q) for h in range(l)})>=size
    s=SolverFor('QF_NIA')
    u,v=Ints('u v')
    s.add(u>=1,v>=1,u+v<k,u*(u+1)*v>=2*size)
    assert s.check()==unsat
    print('orthogonal labels',size,'min modes',k,'positive',q,'negative',l)
