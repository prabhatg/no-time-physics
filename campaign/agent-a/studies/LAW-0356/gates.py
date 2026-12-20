"""Exact linear response obstructions and compact support checks."""
from z3 import Real,Reals,Or,Solver,sat,unsat
count={1:0,-1:0}
def check(name,ans,*conditions):
    s=Solver();s.add(*conditions);r=s.check()
    print(name,r)
    assert ans==r
    count[r.r]+=1
m,g,k,r,x,y,u,v,a,b,c,d=Reals('m g k r x y u v a b c d')
load=[m==-47,m+g+k==0]
check('no-reaction',unsat,*load,g==0,k==0)
check('gauge-only',sat,*load,k==0)
check('spring-only',sat,*load,g==0)
check('gauge+spring',sat,*load,k>0,g>0)
check('negative-share',sat,*load,g<0)
check('external',sat,*load,k==r,g==0)
check('two-phases-no-spring',unsat,47*x==47,46*x==47)
check('two-phases-spring',sat,47*x+y==47,46*x+u==47,x>0,x<1)
check('free-reference',unsat,a+b==0,b==0,a!=0)
check('pinned-reference',sat,a+b==0,b==c,a!=0)
check('parity-mixture',sat,a==-b,a>0,c==-d,c>0)
check('one-frequency',unsat,x+y==0,4*x+4*y!=0)
check('two-opposite-lines',sat,x+2*y==0,x+8*y==-1)
check('positive-cross',unsat,x+2*y==0,x>=0,y>0)
check('finite-band-alias',sat,x+2*y==0,x+8*y==-1,x>0)
check('relative-inertia-node',sat,a>0,a-b==0,b>0)
check('same-kinetic-factor',unsat,a>0,b>0,a-b==a)
check('same-clamped-spectra',sat,a==b,x!=y)
check('same-energy-gap-different-derivative',sat,a==b,c!=d)
check('support-stress-trace',sat,a==b,b==c,c==d,a!=0)
check('variance-gap',unsat,3*x> -8,4+3*x/2<=0)
check('extra-contact',sat,3*x> -8,4+3*x/2+6*b==0)
check('independent-moment',unsat,x+2*y==0,x+8*y==0,x!=0)
check('two-clock-rescalings',sat,x>0,y>0,x+y==1,x!=y)
def compact(n):
    grid=[(i,j) for i in range(n) for j in range(n)]
    halo=[(i,j) for i in range(n+1) for j in range(n+1)]
    def array(prefix):
        t={p:Real(prefix+'%d_%d'%p) for p in grid}
        return lambda i,j:t.get((i,j),0)
    A,B,C,D=map(array,'ABCD')
    def balance(f,h,T):
        return [f(i,j)-f(i-1,j)+h(i,j)-h(i,j-1)==0 for i,j in T]
    full=balance(A,B,halo)+balance(C,D,halo)
    totals=[sum(f(*p) for p in grid) for f in (A,B,C,D)]
    def cse(name,*args):check(name+'-'+str(n),*args)
    cse('all-components',unsat,*full,Or(*[s!=0 for s in totals]))
    cse('nonempty',sat,*full,A(0,0)==1)
    cse('missing-face',sat,*balance(A,B,grid),totals[0]!=0)
    # Unit isolated load in A at origin. Correcting channel has same profile
    # and optionally a conserved compact redistribution on other edges.
    add=[totals[0]==1+g+k]
    cse('matter',unsat,*full,*add,k==0,g==0)
    cse('elastic',sat,*full,*add,k==-1,g==0,A(0,0)!=0)
    cse('gauge',sat,*full,*add,k==0,g==-1)
    cse('both',sat,*full,*add,k<0,g<0)
    cse('insufficient',unsat,*full,*add,g<0,g> -1,k==0)
    cse('offdiagonal-only',unsat,*full,totals[0]==1)
for n in [2,3,5]:compact(n)
print('totals',count[-1],'UNSAT',count[1],'SAT')
