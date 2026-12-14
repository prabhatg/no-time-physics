"""Stratify by six active coordinates, then undo the torus slice."""
import sympy as s,csv,os,re,subprocess as sp
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
X=s.symbols('a:26')
W=sum(s.Rational(c)*s.prod(X[int(i)] for i in r) for *r,c in csv.reader(open('quartic0111.csv')))
W=s.expand(W.subs({X[3]:X[3]+X[5],X[5]:X[3]-X[5],X[9]:X[9]+X[11],X[11]:X[9]-X[11]},simultaneous=True))
Y=[X[i] for i in (16,23,17,22,24,25)]
V=[X[i] for i in (1,3,5,13,7,9,11,19,15,21)]+Y
wt=s.Matrix([[1,i,j] for i,j in [(1,2),(-1,0),(2,3),(-1,2),(-1,-2),(1,0),(-2,-3),(1,-2),(0,1),(0,-1),(-1,0),(1,0),(-2,-1),(2,1),(0,-1),(0,1)]])
assert all(list((s.Matrix([m])*wt))==[4,0,0] for m in s.Poly(W,V).monoms())
def chart(n):
    sub={Y[i]:0 for i in range(6) if not (n>>i)&1}
    rows=[i for i in [4,5,0,1,2,3] if (n>>i)&1]
    piv=wt[[10+i for i in rows],:].T.rref()[1]
    sub.update({Y[rows[i]]:1 for i in piv})
    return sub
def form(p):return str(p).replace('**','^').replace(' ','')
def make(n):
    sub=chart(n)
    eq=[s.expand(6*W.diff(v).xreplace(sub)) for v in sorted(W.free_symbols,key=str)]
    act=[u for u in V if u not in sub]
    nz=s.prod(u for u in Y if u not in sub)
    vs=','.join(map(str,act))
    src='LIB "primdec.lib";\nring R=0,('+vs+'),dp;\noption(redSB);ideal I='+','.join(map(form,eq))+';\n'
    src+='ideal G=std(I);list L=minAssGTZ(G);int i;ideal J;for(i=1;i<=size(L);i++){J=std(L[i]);if(reduce(poly('+str(nz)+'),J)!=0){"COMP";dim(J);J;}};"done";quit;\n'
    return src,vs+'\n0\n'+',\n'.join(map(form,eq))+'\n'
def run(n):
    src,m=make(n)
    if n in (26,37):
        from incidence import special
        eq,cols,det=special(n,W,X,V,chart,form)
        def block(gens):
            return "COMP\n5\n"+''.join(f'J[{i+1}]='+form(s.Poly(g,V).clear_denoms()[1].as_expr())+'\n' for i,g in enumerate(gens))
        return block(eq+cols)+block(eq+[det])+"done\n"
    if n==63:
        Path('torus.in').write_text(m)
        sp.run(['msolve','-f','torus.in','-g','2','-t','2','-o','torus.out'],check=True)
        assert '[1\n]:' in Path('torus.out').read_text()
        return 'done\n'
    r=sp.run(['Singular','-q'],input=src,text=True,capture_output=True,check=True)
    assert 'done' in r.stdout and '?' not in r.stdout,(n,r.stdout[-900:])
    return ''.join(l+'\n' for l in r.stdout.splitlines() if not l.startswith('//'))
if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:
        for n,r in enumerate(pool.map(run,range(64))):
            Path('slices/'+str(n)).write_text(r)
            print(n,chart(n),r.count('COMP'),flush=True)
