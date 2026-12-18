"""SMT-LIB replay. SAT witnesses rechecked against input predicates."""
import sys
from pathlib import Path
import z3 as z

def check(label,assumptions,sat=False):
    S=z.Solver()
    S.add(*assumptions)
    path=Path('smt',label+'.smt2')
    if '--write' in sys.argv:path.write_text(S.to_smt2())
    else:assert path.read_text()==S.to_smt2()
    ans=S.check()
    assert ans==(z.sat if sat else z.unsat)
    if sat:
        m=S.model()
        assert all(z.is_true(m.eval(c,model_completion=True)) for c in assumptions)
        print(label,'witness',*(str(k)+'='+str(m[k]) for k in sorted(m,key=str)))
    print(label,ans)
for L in [5,8,12,16,24,32,48,64]:
    # f(x,y,z)=Jx−Jy=g(x−y). Summation of one-step recurrence.
    g=[z.Real('g%d'%i) for i in range(L)]
    eq=[g[0]==0,g[1]==1]
    check('periodic'+str(L),eq+[g[(i+1)%L]==g[i]+g[1] for i in range(L)])
    if L==8:check('no_wrap',eq+[g[i+1]==g[i]+g[1] for i in range(L-1)],True)
for L in [3,4,5]:
    # No difference-only ansatz: arbitrary f table. Swap with a
    # reference leg of separation y−x. Enforce cyclic axis identity.
    f=[[[z.Real('f%d%d%d'%(i,j,k)) for k in range(L)] for j in range(L)] for i in range(L)]
    eq=[f[1][0][0]==1]
    for i in range(L):
        for j in range(L):
            for k in range(L):
                eq.extend([f[i][j][k]+f[0][(i-j)%L][0]==0,
                           f[i][j][k]+f[j][k][i]+f[k][i][j]==0])
    check('full'+str(L),eq)
a,b,c,d,e,f,g,x,y,l=z.Reals('a b c d e f g x y l')
check('rank',[a+b+c==0,a*b==d*d,b*c==e*e,c*a==f*f,z.Or(*[t!=0 for t in (a,b,c,d,e,f)])])
check('resonant',[a!=b,c!=0,c*(a-b)+(e-e)*d==0])
check('silent',[a==2,b==1,c==0,d==0,c*(a-b)==0],True)
check('speed',[x>=0,x<=1,g>=3,g/12<=x*(1-x),z.Or(2*x!=1,g!=3)])
check('light',[x==1,g>0,g/12<=x*(1-x)])
check('small_gap',[x==z.Q(3,4),g==1,g/12<x*(1-x)],True)
check('luminal_free',[x==1,g==3,a==0,g*a<=x*(1-x)],True)
check('ghost',[x==1,g==z.Q(1,2),a==2,b==1,x-2*g*a*b<0],True)
check('inertia',[a==1,b==2,l==1,0<l,l<b,a+l!=a],True)
check('recoil',[a>0,b>0,x==a*b,l>0,l*x!=l*a*b])
check('clock',[a>0,b>0,a*b!=(2*a)*(b/2)])
check('rod',[a>0,b>0,a*b!=(a/3)*(3*b)])
