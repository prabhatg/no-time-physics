"""Exact arithmetic challenges. A SAT witness is fixed when its numerical value matters."""
from z3 import *
from collections import Counter
print('z3',get_version_string())
count=Counter()
def check(name,want,*conds):
    s=Solver()
    s.set(timeout=15000)
    s.add(*conds)
    result=s.check()
    assert result==want,(name,result,s.reason_unknown())
    if result==sat:
        m=s.model()
        assert all(is_true(simplify(m.eval(f,model_completion=True))) for f in conds)
    count[str(result)]+=1
    print(result,name)

c,d,e=Reals("C D E")
r=Q(1,2)
x=r+3+9*c+d+3*e
y=c+e/2
h=r+3*c+e
z=x+2*h+y
ps=[x>=0,y>=0,x*y>=h*h,d+2*e>=0,e>=0]
other=Or(c!=-r,d!=-2,e!=1)
check('reconstruction',unsat,2*(d+2)!=5*x-3*z+3*y)
check('two quiet PSD',unsat,*ps,x==0,y==0,other)
check('sum third without PSD',unsat,x==0,y==0,z==0,other)
check('negative interference no PSD',sat,x==0,y==0,c==0,d==-7*r,e==0,h==r)
check('only H quiet',sat,*ps,y==0,c==-r,e==1,d==0,x==2)
check('only F quiet',sat,*ps,x==0,y==r,c==-Q(3,2),e==4,d==-2)
check('isotropic scalar',sat,*ps,c==r,d==0,e==0,x==8,y==r,z==25*r)
check('Einstein residue',sat,*ps,c==-r,d==-2,e==1,x==0,y==0,z==0)
check('quiet current cannot be zero',unsat,*ps,x==0,y==0,d==0)
check('finite power bound',unsat,*ps,(d+2-x)**2>9*x*y)
check('finite near silence',unsat,*ps,x<=Q(1,100),y<=Q(1,100),Abs(d+2)>Q(4,100))
check('tensor equality',unsat,*ps,x==0,y==0,d+2*e!=0)
p,m,k,err,M=Reals('p m k err M')
check('Gram obstruction',unsat,p+m>=2*k,p<=err,m<=err,4-k<=err,err<2)
check('sharp',sat,p==2,m==2,k==2,p+m>=2*k)
check('contact',unsat,p+m>=2*k-2*M,p<=err,m<=err,4-k<=err,err<2-M/2)
a,b=Reals('a b')
def quiet(w,a,b,c,d,e):
    return [c+e/2==0,b+c*w==0,a+(2*b+d)*w+(c+e)*w*w==0,e>=0,d+2*w*e>=0]
check('single slow',unsat,*quiet(r,a,b,c,d,e),a==r,b==r)
check('fast loophole',sat,*quiet(2,a,b,c,d,e),a==r,b==r,c==-r/2,d==-7*r/2,e==r)
aa,bb,cc,dd,ee=Reals('aa bb cc dd ee')
for w in (Q(1,4),Q(9,10),Q(999999,1000000)):
    pair=quiet(w,a,b,c,d,e)+quiet(1,aa,bb,cc,dd,ee)+[a+aa==r,b+bb==r]
    check('nonzero slow '+str(w),unsat,*pair,Or(e>0,d+2*w*e>0))
    check('luminal remains '+str(w),sat,*pair,e==0,d==0,ee==1,dd==-2)
# Two parallel static streams A,B at integer t. On each stream use time order.
# For off-stream events require elapsed ticks >= L. Earliest path is a generated relation.
L,dwell,ret=Ints('L dwell ret')
n=9
R=[[Bool('R%d_%d'%(i,j)) for j in range(2*n)] for i in range(2*n)]
tab=[R[i][j]==And(j%n>i%n,Or(i//n==j//n,j%n-i%n>=L)) for i in range(2*n) for j in range(2*n)]
bad=Or([And(R[i][j],R[j][k],Not(R[i][k])) for i in range(2*n) for j in range(2*n) for k in range(2*n) if i%n<j%n<k%n])
check('transitive',unsat,*tab,L>0,bad)
check('irreflexive',unsat,*tab,L>0,Or([R[i][i] for i in range(2*n)]))
for lag in (3,4):
    check('path '+str(lag),sat,*tab,L==lag,R[0][n+lag],R[n+lag][2*lag],Not(R[0][n+lag-1]))
    check('no earlier return '+str(lag),unsat,*tab,L==lag,Or([And(R[0][n+i],R[n+i][j]) for i in range(n) for j in range(2*lag)]))
    check('return identifies lag '+str(lag),unsat,ret==2*L+dwell,dwell==0,ret==2*lag,L!=lag)
check('return dwell rival',sat,ret==2*L+dwell,L==3,dwell==2,ret==8)
check('retained pair cannot change',unsat,*tab,L==3,Not(R[0][n+3]))
check('arrival can change',sat,*tab,L==4,Not(R[0][n+3]))
check('tick scaling rival',sat,L==8,ret==8,ret*2==2*L)
g,h0,y0,w,V,L=Reals('g h0 y0 w V L')
ka=lambda x:a+2*b+c+d*x+e*x*x
check('two angles',unsat,ka(-1)+2*ka(r)!=3*(a+2*b+c+e/2))
check('parallel interpolation',unsat,ka(-1)-6*ka(0)+8*ka(r)!=3*ka(1))
block=[g>=0,y0>=0,h0*h0<=g*y0,L==g+b-a+2*y0-3*h0]
check('robust inequality',unsat,*block,(g+b-a+2*y0-L)**2>9*g*y0)
check('finite bound',unsat,*block,b-a<=Q(45,10**6),g<=Q(1,10000),y0<=Q(1,10000),L>Q(645,10**6))
check('static exact',unsat,*block,a==b,y0==0,g==0,L!=0)
check('no bound without parallel',sat,*block,a==b,y0==0,g==1000,L==1000)
check('scalar m g',sat,*block,a==b,g==2,h0==1,y0==r,L==0)
print('total',sum(count.values()),'unsat',count['unsat'],'sat',count['sat'])
