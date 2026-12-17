"""Additional diagnostic using a conditional remapping of stored energy."""
from flint import arb as A,ctx
from pathlib import Path
ctx.prec=160

def read(tag):
    raw=Path('fine'+tag+'.dat').read_text().splitlines()[1:]
    rows=[list(map(A,row.split()[:3])) for row in raw]
    total=sum(a+r for k,a,r in rows)
    assert rows[0][0]==0 and all(k>0 for k,a,r in rows[1:])
    c=2*A.pi()/32
    # First shell is angular reference. Under the Galerkin map we use
    # c|j| as mode energy and keep every positive angular energy fraction.
    return [(k/rows[1][0],a/total/c) for k,a,r in rows[1:]]
a,b=read('640'),read('4800')
def report(*args):print(*[x.str(10) if isinstance(x,A) else x for x in args])
report('first shell angular counts mapped at 640,4800',a[0][1],b[0][1])
def bucket(x,J):
    tol=A('.00002')
    for j in range(1,J):
        lower=(A.pi()*j/48).sin()/(A.pi()/48).sin()
        if not (x<lower-tol or x>j+tol):return j
    return J
for J in [4,8,12,16]:
    upper=sum(w/bucket(x,J) for x,w in a)
    floor=b[0][1]-upper
    report('J initial integer upper bridge required',J,upper,floor)
assert upper<A('.260054') and b[0][1]>A('.670597')
