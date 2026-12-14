"""Algebraic checks and finite receiver searches. Data comparisons use exact tuples."""
from readers import rows,sign,defaultdict,table
from z3 import *
from itertools import combinations
set_param('smt.random_seed',0)
def verify(title,cs,expected,vs=()):
    solver=Solver()
    solver.set(timeout=30000)
    solver.add(*cs)
    result=solver.check()
    print(title,result)
    assert result==expected
    if result==sat:
        m=solver.model()
        vals=[m.eval(v,model_completion=True).as_long() for v in vs]
        print('witness',*vals)
        return vals
u,v,b,a,x,y,z,e,m,q,k,w=Reals('u v b a x y z e m q k w')
verify('01 line feedback work',[b==a*(1-u*v),b*(2*x+a)+v*u*a*(2*x+a)!=(x+a)**2-x*x],unsat)
verify('02 projected recoil',[x>=0,y>=0,u>=-1,u<=1,Abs(u*(x-y))>x+y],unsat)
verify('03 emission',[m>0,u*u==1,2*m*(e-u*e*v)+e**2!=2*m*e+(m*v-u*e)**2-(m*v)**2],unsat)
verify('04 reflection',[m>0,u*u==1,q**2+2*m*(1+u*v)*q==4*m*e,(m*v+u*q)**2-(m*v)**2!=2*m*(2*e-q)],unsat)
verify('05 absorption',[m>0,u*u==1,2*m*(e-u*e*v)-e**2+(m*v+u*e)**2-(m*v)**2!=2*m*e],unsat)
verify('06 hidden force',[k*(x-y)+k*(-x+y)!=0],unsat)
verify('07 midpoint denominator',[Abs(u)<=1,Abs(v)<1,1-u*v<=0],unsat)
verify('08 edge subdivision',[(a-x)*(w-y)==(b-y)*(z-x),x*b-y*a+a*w-b*z!=x*w-y*z],unsat)
verify('09 common random guess',[x>=0,x<=1,x>1/2,1-x>1/2],unsat)
verify('10 remove hidden symmetry',[x==1,k==1,w==2,k*x-w*x!=0],sat,[x,k,w])
assert 1*1-2*1!=0
def readlog(name):
    groups=defaultdict(list)
    for r in rows(name):groups[r['case']].append(tuple(int(x) for x in list(r.values())[2:]))
    return groups
main=readlog('records')
extra=readlog('extra')
lbl={r['case']:int(r['sign']) for r in rows('scores') if r['n']=='16'}
pred={r['case']:sign(float(r['measured'])) for r in rows('predictions')}
assert len(pred)==40
def durations(name):
    return tuple(next(r[4]-r[2] for r in extra[name] if r[0]==s) for s in (2,-2))
def alias(title,keys,labels,projection,expected,error=None):
    # Enumerate one integer per distinct exact tuple in encounter order, no digest.
    ids={}
    def identifier(name):
        t=tuple(projection(name))
        return ids.setdefault(t,len(ids))
    i,j,X,Y,Z=Ints('i j X Y Z')
    def row(name,index,indexvar):
        cs=[indexvar==index,Z==identifier(name)]
        if error is not None:
            right,left=durations(name)
            cs.extend([Abs(X-right)<=error,Abs(Y-left)<=error])
        return And(cs)
    clauses=[Or([row(s,h,var) for h,s in enumerate(keys) if labels[s]==lab]) for var,lab in [(i,1),(j,-1)]]
    result=verify(title,clauses,expected,[i,j,X,Y] if error is not None else [i,j])
    if result:
        p,r=keys[result[0]],keys[result[1]]
        assert labels[p]==1 and labels[r]==-1 and projection(p)==projection(r)
        if error is not None:
            assert all(abs(a-b)<=error for key in (p,r) for a,b in zip(durations(key),result[2:]))
        print('replayed',p,r)
alias('11 primary collision',sorted(k for k in main if k.startswith('H')),lbl,main.get,sat)
keys=sorted(extra)
alias('12 reception order',keys,pred,lambda k:[r[0] for r in extra[k]],sat)
for j,h in enumerate((-2,2)):
    alias(str(13+j)+' omit '+str(h),keys,pred,lambda k:[r for r in extra[k] if r[0]!=h],sat)
alias('15 all fields',keys,pred,extra.get,unsat)
alias('16 duration radius 76',keys,pred,lambda k:k[-2:],unsat,76)
alias('17 duration radius 77',keys,pred,lambda k:k[-2:],sat,77)
pairs=[(a,b) for a in keys for b in keys if pred[a]>0>pred[b] and a[-2:]==b[-2:]]
gap=lambda a,b:max(abs(x-y) for x,y in zip(durations(a),durations(b)))
assert len(pairs)==200 and min(gap(a,b) for a,b in pairs)==153
# Fixed scalar thresholds, shared between arms. A threshold fires only above its count.
ticks=sorted(set(t for name in keys for t in durations(name)))[:-1]
bits=[Bool('b'+str(t)) for t in ticks]
def separates(t,a,b):
    return any((x>t)!=(y>t) for x,y in zip(durations(a),durations(b)))
covers=[Or([v for v,t in zip(bits,ticks) if separates(t,a,b)]) for a,b in pairs]
for budget in range(len(bits)+1):
    S=Solver()
    S.add(*covers,Sum([If(bit,1,0) for bit in bits])<=budget)
    state=S.check()
    print('threshold budget',budget,state)
    assert state!=unknown
    if state==sat:
        chosen=[t for t,bit in zip(ticks,bits) if is_true(S.model().eval(bit))]
        assert all(any(separates(t,a,b) for t in chosen) for a,b in pairs)
        print('thresholds',chosen)
        break
table('counts','case first right left sign',[[s,s[-2:],*durations(s),pred[s]] for s in keys])
