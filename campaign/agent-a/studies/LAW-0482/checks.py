"""Exact rational obstructions, bounded histories and cyclic phase labels."""
from z3 import Real, Int, Solver, sat, unsat, Distinct, Or, And, If, Q, Sum
def run(name,expect,*fs):
    s=Solver()
    s.set(timeout=12000)
    s.add(*fs)
    ans=s.check()
    print(name,ans)
    assert ans==expect
    if ans==sat:
        m=s.model()
        assert all(bool(m.eval(f,model_completion=True)) for f in fs)
k,x,y,u,v,a,b,c,e=map(Real,'k x y u v a b c e'.split())
run('line invariant',unsat,(x*x+y*y)*(u*u+v*v)!=(x*u+y*v)**2+(x*v-y*u)**2)
run('rank contradiction',unsat,k>=2,2*(k-1)*k==(k-1)**2)
run('normalized bound',unsat,k>=2,2*(k-1)**2>=2*(k-1)*k)
run('robust obstruction',unsat,e>=0,e<=Q(14,100),a>=1-e,b>=1-e,c>=0,c<=Q(71,100)+e,c*c==a*b)
run('looser tolerance',sat,e==Q(16,100),a==1-e,b==a,c==a,c<=Q(71,100)+e,c*c==a*b)
# Conditional sign product for changes of basis. Binary signs use 0/1 exponents.
h,d,t=map(Int,['h','d','t'])
run('conjugation fixes swap',unsat,h>=0,h<=1,d==(h+1+h)%2,d!=1)
run('planar counterexample',sat,d==2,t==1,t%2==1,d<3)
run('reversed spectator',sat,t==1,1-2*t==-1)
run('commutator calibrated',unsat,t==0,1-2*t!=1)
# Enumerate all orders of the three hops h->b, a->h, h->c.
r=[Int('step'+str(i)) for i in range(3)]
pos=[(1,1,0,0)]
constraints=[Distinct(r)]
for j,op in enumerate(r):
    prev=pos[-1]
    constraints.extend([op>=0,op<=2])
    nxt=tuple(Int('n%d%d'%(j,i)) for i in range(4))
    for i in range(4):
        change=[(-1,0,1,0),(1,-1,0,0),(-1,0,0,1)]
        constraints.extend([nxt[i]==prev[i]+Sum([If(op==p,change[p][i],0) for p in range(3)]),
                            nxt[i]>=0,nxt[i]<=1])
    pos.append(nxt)
for i in range(4):constraints.append(pos[-1][i]==(0,0,1,1)[i])
direct=And(*[a==b for a,b in zip(r,[0,1,2])])
crossed=And(*[a==b for a,b in zip(r,[2,1,0])])
run('direct admissible',sat,*constraints,direct)
run('crossed admissible',sat,*constraints,crossed)
run('no third sequence',unsat,*constraints,~Or(direct,crossed))
for p,q,m in [(1,3,1),(2,5,3),(3,7,5)]:
    cond=[t>=0,t<q,(p*t)%q==1]
    run('cyclic %d/%d'%(p,q),sat,*cond,t==m)
    run('unique %d/%d'%(p,q),unsat,*cond,t!=m)
run('ordinary winding cannot fit third at 99pct',unsat,x==0,x>=Q(31,100)-Q(258,100)*Q(4,100))
