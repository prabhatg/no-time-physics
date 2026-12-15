import csv,subprocess,sys
from z3 import *
from itertools import combinations
data=list(csv.DictReader(open(sys.argv[1])))
for n in (128,256,512,1024):
    r={(int(d['u']),int(d['v'])):int(d['lower1e4'])>0 for d in data if int(d['N'])==n}
    assert all(int(d['lower1e4'])>0 or int(d['upper1e4'])<0 for d in data)
    s=Solver()
    lines=[]
    for (u,v),p in r.items():
        a,b=u+1,v+n+1
        s.add((Bool(str(a))==Bool(str(b)))==p)
        if p:b=-b
        lines.extend([f'{a} {b} 0',f'{-a} {-b} 0'])
    cs=f'p cnf {2*n} {len(lines)}\n'+'\n'.join(lines)+'\n'
    run=subprocess.run(['cadical','-q'],input=cs,capture_output=True,text=True)
    q=s.check()
    assert run.returncode=={sat.r:10,unsat.r:20}[q.r]
    print(n,len(r),'Z3',q,'CaDiCaL',run.returncode)
    if q==sat:
        b=s.model()
        for (u,v),p in r.items():
            assert is_true(b.eval(Bool(str(u+1))==Bool(str(v+n+1))))==p
    else:
        U=sorted(set(i for i,j in r))
        adj={i:{j for a,j in r if a==i} for i in U}
        def witnesses():
            for i,k in combinations(U,2):
                for j,l in combinations(sorted(adj[i]&adj[k]),2):
                    z=[r[i,j],r[i,l],r[k,j],r[k,l]]
                    if sum(z)%2:yield i,k,j,l,[1 if t else -1 for t in z]
        print('rectangle',next(witnesses()))
