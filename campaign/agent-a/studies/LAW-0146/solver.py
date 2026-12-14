import csv, z3 as z, sympy as s
from collections import Counter
rows=list(csv.DictReader(open('couplings.csv')))
queries=open('queries.smt2','w');results=open('expected.log','w')
stats=Counter()
def test(name,expect,*conditions):
    t=z.Solver()
    t.add(*conditions)
    result=t.check()
    assert str(result)==expect
    stats[expect]+=1
    print(name,result)
    print('; '+name+'\n(reset)\n'+t.to_smt2(),file=queries)
    print(expect,file=results)
    return t.model() if result==z.sat else None
def rank(R,ix):
    m=s.zeros(14,23)
    for r in R:
        if int(r['eta']) in ix:m[int(r['row']),int(r['col'])]+=int(r['entry'])
    return m.rank()
cases={'1111':[12,14],'2211':[12,14],'1110':[12,16,17,21,22,23],'0111':[13,17,19,22,24,25]}
for f,ix in cases.items():
    target=[2,0,0] if '0' not in f else [5,2,2]
    for h,n in enumerate(target):
        R=[r for r in rows if r['f']==f and r['sector']==str(h)]
        edges=sorted({(r['row'],r['col']) for r in R})
        X={e:z.Bool('edge_'+e[0]+'_'+e[1]) for e in edges}
        cond=[]
        for k in [0,1]:
            for a in sorted({e[k] for e in X}):
                cond.append(z.Sum([z.If(v,1,0) for e,v in X.items() if e[k]==a])<=1)
        total=z.IntVal(0)+sum(z.If(v,1,0) for v in X.values())
        name=f+' sector '+str(h)
        test(name+' forbid larger minor','unsat',*cond,total>n)
        md=test(name+' matching','sat',*cond,total==n)
        print('support witness',sorted(e for e,v in X.items() if z.is_true(md[v])))
        assert rank(R,ix)==n and rank(R,[])==0
        # One common choice of singlet coefficients for all sectors.
        print('exact attained',n,'coordinates',ix)
    l,q,r=z.Ints('l q r')
    test(f+' full lift','unsat',l<=target[0],q<=target[1],r<=target[2],l+q+r==14)
    h=z.Int('h')
    out={'1111':352,'2211':352,'1110':344,'0111':342}[f]
    test(f+' twenty','unsat',458==90+out+h,h==20)
    p=[a-b for a,b in zip([6,4,4],target)]
    print('leading remaining',p,'conditional b',[3*(p[i]+p[j]) for i,j in [(1,2),(0,1),(0,2)]])
a,b,c=z.Ints('a b c')
test('gauge only rival','sat',a==6,b==4,c==4,a+b+c==14)
test('blind relative running','sat',a==4,b==4,c==4,a+b==b+c,a+c==b+c)
test('absolute slopes','unsat',a+b==8,b+c==8,a+c==8,z.Or(a!=4,b!=4,c!=4))
test('wrong column counts','unsat',a==458-90-352,a==20)
print(stats)
