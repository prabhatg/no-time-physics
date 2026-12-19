from z3 import *
from pathlib import Path
import sys
def check(name,want,*args,logic='QF_NRA'):
    s=SolverFor(logic);s.set(timeout=20000);s.add(*args)
    f=Path('smt',name+'.smt2')
    if '--write' in sys.argv:f.write_text(s.to_smt2())
    # SMT parser expands let binders. Names of printer-generated temporaries are immaterial.
    old=parse_smt2_string(f.read_text())
    new=parse_smt2_string(s.to_smt2())
    assert len(old)==len(new) and all(eq(x,y) for x,y in zip(old,new)),name
    out=s.check()
    print(name,out)
    assert out==want
    if out==sat:
        m=s.model()
        assert all(is_true(m.eval(a,model_completion=True)) for a in [*args,*old])
        if '--write' in sys.argv:Path('smt',name+'.model').write_text(m.sexpr()+'\n')
a,b,c,d,e,f,g,h,k,m,p,q,r,s,t,u,v,w,x,y,z=Reals('a b c d e f g h k m p q r s t u v w x y z')
def linear(name,out,*args):check(name,out,*args,logic='QF_LIA')
i,j,l,n,o,ph,ch,dq,flux,ii,jj=Ints('i j l n o ph ch dq flux ii jj')
linear('edgeCharge',unsat,i-dq+j+dq!=i+j)
linear('source',unsat,flux-dq-(i-dq)!=flux-i)
linear('sink',unsat,-(flux-dq)-(j+dq)!=-flux-j)
linear('offEdge',unsat,ii==i-If(o==1,dq,0)+If(o==2,dq,0),jj==j-If(o==1,dq,0)+If(o==2,dq,0),ii-jj!=i-j)
linear('shiftGauss',unsat,i-j==l-n,(ii+i-l)-(jj+j-n)!=ii-jj)
linear('shiftField',unsat,flux+i-j+j!=flux+i)
linear('cutChanged',sat,flux==-1,i==0,j==1,flux+i-j< -1)
linear('skip',sat,i==0,j==i+1,l==i+1,n==l+1,o==n+1,o-j>1)
linear('oddCycle',unsat,*[And(x>=0,x<2) for x in [i,j,l,n,o]],i!=j,j!=l,l!=n,n!=o,o!=i)
linear('triality',unsat,(j-i+l-j)%3!=(l-i)%3)
# Enumerate symbolic forward DAGs. Guard i→j by the longest-path recurrence.
for N in range(2,9):
    E={(i,j):Bool(f'e{i}_{j}') for j in range(1,N) for i in range(j)}
    H=[Int(f'h{i}') for i in range(N)]
    A=[H[0]==0]
    for j in range(1,N):
        A.extend(Implies(E[i,j],H[j]>H[i]) for i in range(j))
        A.append(Or(*[And(E[i,j],H[j]==H[i]+1) for i in range(j)]))
    linear('layer'+str(N),unsat,*A,Or(*[And(e,H[i]==H[j]) for (i,j),e in E.items()]))
    if N>=3:linear('branch'+str(N),sat,*A,H[1]==H[2],E[0,1],E[0,2])
check('pairWork',unsat,a*(q-Q(1,2))==2*m,a*q**2/2!=a*(q-1)**2/2+2*m)
check('resonance',sat,a==4,q==1,m==1,a*q*q/2==a*(q-1)**2/2+2*m)
check('detune',unsat,m>0,a<4*m,k!=0,a*k==4*m*k)
check('totalButBlocked',sat,m==1,a==1,5*a>4*m,a<4*m)
check('twoLevel',unsat,p*p+q*q==1,a==b+2*m,p*p*a+q*q*(b+2*m)!=a)
check('gain',unsat,x*y>=c*c+t*t,x==0,t!=0)
check('gainSlack',sat,x==1,y==1,t>0,x*y>c*c+t*t)
check('spectralTail',unsat,b>=0,t>=0,b+t>=a,a>=t,b*b<(a-t)**2)
check('heavy',unsat,m>0,2*m*p<=e+k,p*2*m>e+k)
check('bound',unsat,m>0,p>=d,q>=d,f>=r,f+m*(p+q)<r+2*m*d)
check('balance',unsat,p>q+1,p*p+p*q+q*q<=(p-1)**2+(p-1)*(q+1)+(q+1)**2)
check('adjoint',sat,x==Q(3,2),3<9*x/4,3<x+2)
check('quarticSign',unsat,(-k*d+k*k)**2-(-k*d-k*k)**2!=-4*d*k**3)
check('first3',unsat,x>=0,x<=2,Or(x>2,x>1*x+2,x>9*x/4+2))
check('first8',unsat,x>=Q(8,5),x<=2,Or(x+2>9*x/4,x+2>4))
check('first6',unsat,x>=Q(4,3),x<=2,Or(x+2>5*x/2,x+2>4))
check('insert',unsat,c>0,e>=0,r*c==1,(e+c)*s==1+e*r,s!=r)
check('tree',unsat,a>0,b>0,a*p==1,b*q==1,a*b*(p+q)!=a+b)
check('split',unsat,k>0,m>0,a*b==k*m/2,a*b==3*k*m/8)
check('nonunique',sat,u==Q(1,2),v==Q(1,4),u*(1-u)!=v*(1-v))
check('turn',unsat,f>0,f*r==m,2*m*r-f*r*r!=m*r)
check('speedCost',sat,m==1,f==1,u==1,v==Q(1,2),u!=v)
check('boost',unsat,b>0,p==b*x,b*q==y,p*q!=x*y)
check('loss',sat,t==1,u==2,p==4,q==1,t*t*p==u*u*q)
check('ruler',unsat,d==a+b-2*c,2*c!=a+b-d)
