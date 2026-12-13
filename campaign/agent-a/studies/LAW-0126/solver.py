"""Independent polynomial exclusions and constructive attacks. All units exact."""
import z3 as z
from collections import Counter
out=[];statuses=[];satmodels={}
def query(name,*constraints,want='unsat'):
    solver=z.Solver()
    solver.set(timeout=15000)
    solver.add(*constraints)
    ans=str(solver.check())
    out.append('; '+name+'\n'+solver.sexpr()+'(check-sat)\n(reset)\n')
    statuses.append(ans)
    print(name,ans,flush=True)
    if ans=='sat':
        model=solver.model()
        print(' '.join(sorted(str(k)+'='+str(model[k]) for k in model)))
        satmodels[name]=model
    assert ans==want,name
def proof(name,goal,*hyps):query(name,*hyps,z.Not(goal))
def witness(name,*c):query(name,*c,want='sat')
q=z.Q
E,g,x,y,u,v,a,b,c,d,t,D,X,Y,U,V,N,L,e,n,w,h,s=z.Reals('E g x y u v a b c d t D X Y U V N L e n w h s')
sq=lambda x:x*x
band=[5*E>=-7,5*E<=7]
for side in [-1,1]:
    proof('tail-band-'+str(side),1-sq((E+q(side,2))/2)>=q(9,100),*band)
proof('stem-band',1-E*E/4>=q(4,9),*band)
proof('slope-gap',2*(x-y)==-1,2*x==-E-q(1,2),2*y==-E+q(1,2))
proof('flux-cancellation',x*(b*y-v)-(a*x-u)*y-(u*y-x*v)==(b-a)*x*y)
proof('cross-terms',2*x*y<=x*x+y*y)
proof('endpoint-sine',sq(x*u+y*v)<=sq(u)+sq(v),sq(x)+sq(y)==1)
proof('pair-average',sq(E+x)+1-sq(x)+sq(E+y)+1-sq(y)==2, x+y==-E)
proof('map-norm',4+q(1,4)-sq(E)/2<=q(13,2)*(1-sq(E)/4),*band)
proof('homogeneous-tail',L/4-q(11,6)>=5*n/8,n>=11,L>=3*n+2)
proof('homogeneous-total',q(13,2)*(n/2+q(3,4))+1+2*n+q(5,3)<=6*n,n>=11)
proof('eigenvector-ratio',48*Y>=5*X,8*Y>=5*N,X<=6*N)
proof('moment-mass',49*y>=24*x,x==y+u,49*u<=25*x)
proof('dephased',98*Y>=5*X,49*y>=24*X,48*Y>=5*y)
proof('ghost-impulses',4*n<=sq(q(20,3))*sq(q(3,10))*n,n>=0)
proof('prefix-amplitude',sq(q(193,100))*n>=q(13,2)*(n/2+q(3,4)),n>=11)
proof('prefix-forcing',u*(v*q(20,3)+w)+q(3,2)<=16,
      u>=0,sq(u)<=q(1,2)+q(3,44),v>=0,sq(v)<=q(13,2),w>=0,11*sq(w)<=9)
proof('combined-error',sq(16)+sq(q(40,3))+sq(q(20,3))/n<=441,n>=11)
proof('combined-signal',sq(q(193,100))*n+2*n+q(5,3)+1<=sq(q(5,2))*n,n>=11)
proof('quasimode',5*X<=16*Y+320*e,2*X<=5*D+42*e,300*Y>=237*D-4000*e,D>=0,e>=0)
proof('sine-window',1-25*(1+sq(v))/49>=sq(q(69,100)),v>=0,v<=q(22,14000))
proof('parseval',32*X>1,100*U>=69,5*U<=16*Y+320*v,v>=0,2000*v<=q(22,7),sq(Y)<=X)
proof('ordinary-average',64*Y>1,32*X>1,X<=2*Y)
proof('detuning',4*sq(d)*y<=49,x>=0,sq(x)==y,d>=0,d*x<=q(7,2))
proof('equal-transport',u*b==v*a,u==a*t,v==b*t)
proof('flat-advantage',100*(a-b)*t>1,1000*a>=555,16*b==5,98*t>=5)
proof('positive-ratio',a*t>b*t,t>0,a>b)
proof('failure-budget',a+b+c==u,a==(1-x)*(1-y)*u,b==(1-x)*y*u,c==x*u)
proof('noise-contraction',2*v-1==(1-2*e)*(2*u-1),v==(1-e)*u+e*(1-u))
proof('markov-product',a*b*c*d==(a*b)*(c*d))
proof('majority4',4*sq(x)*x*(1-x)+sq(sq(x))==sq(x)*x*(4-3*x))
# Independent exact isolating interval for the calibrated probability.
cal=[4*v*v==2*v+1,v>0,2*x==1+9*v/25]
proof('calibration',z.And(645623<10**6*x,10**6*x<645624),*cal)
proof('pair4',u<q(5,16),*cal,8*u==12*x*x-4*x)
# r=6 lower via 1-(K-5)(K-6)/6
proof('pair6',u>q(11,32),*cal,6*u==6-(30*x*x+6*x-66*x+30))
r,k,j,i,m,l,o=z.Ints('r k j i m l o')
proof('guard',2*k-1>=r,2*k>r)
proof('stores',(2*k-1)+(2*r-2*k)+1+r-j+j==3*r)
proof('local-reset',j>=m,j==i+1,i>=m-1)
proof('ordered-cut',i==0,i>=0,i<1,j>0,j<=i+1)
proof('minorant', (k-i)*(k-i-1)>=0)
proof('cleared-channels',i==r,j>=m,m==r+l,i==z.If(j-l>=r,r,j-l))
proof('sign-inversion',-(i-j)==j-i)
# Reproduce a disconnected mechanical counter and a walk that loses winding.
def edge(a,b,c,d,fake=False):
    gate=0 if fake else 1
    return z.Or(z.And(a==c,b!=d),z.And(z.Or(a-c==1,c-a==1),b==d,
            z.Or(z.And(a>0,c>0),b==gate)))
def walk(name,fake,seq,ans):
    xs=z.IntVector('pos',len(seq));ys=z.IntVector('hand',len(seq))
    cons=[v==n for (a,b),(x,y) in zip(seq,zip(xs,ys)) for v,n in [(x,a),(y,b)]]
    cons.extend(edge(xs[i],ys[i],xs[i+1],ys[i+1],fake) for i in range(len(seq)-1))
    query(name,*cons,want=ans)
walk('no-fake',False,[(0,0),(1,0),(2,0)],'unsat')
walk('fake',True,[(0,0),(1,0),(2,0)],'sat')
walk('restore',False,[(0,0),(0,1),(1,1),(1,0),(2,0),(2,1)],'sat')
witness('feed',i==0,j==1,k==1,l==0,i+j==k+l)
witness('readout',x==q(1,5),y==q(1,20),u==1,a==(1-x)*(1-y)*u,a<u)
witness('mixed',x==q(3,10),y==q(2,5),u==q(1,2),v==q(1,4),x<y,x*u>y*v)
witness('erased-collision',i==0,j==1,k==0,l==0,i!=j,k==l)
# Replay each witness against an independent predicate or physical data file.
from graph import graph
for name,switch in [('fake','counter'),('restore','real')]:
    H,R,S,m=graph(kind=switch,g=0 if switch=='counter' else .5)
    model=satmodels[name]
    a=[(R,S)[model[z.Int('hand__'+str(i))].as_long()][model[z.Int('pos__'+str(i))].as_long()]
       for i in range(len(model)//2)]
    assert all(H[i,j] for i,j in zip(a,a[1:]))
import csv
def rows(file):
    with open(file+'.csv') as f:return list(csv.DictReader(f))
assert any(int(row['hidden']) and float(row['dumpCharged'])>.3 for row in rows('hidden'))
assert abs(float(rows('ledger')[1]['correctRead'])/float(rows('ledger')[1]['latchAfter'])-.76)<1e-10
assert .3*.5>.4*.25 and len({(0,0),(0,1)})==2 and len({0,0})==1
print(Counter(statuses))
open('queries.smt2','w').writelines(out)
open('expected.log','w').writelines(v+'\n' for v in statuses)
