from flint import arb as A,ctx
import numpy as np,csv,sys
from sprinkle import draw
ctx.prec=172
D=10**7;B=32768
def radii(q):
    p,_,marks=draw(q['d'],q['n'],q['r'],q['mode'])
    groups=[[],[]]
    for pt in np.rint(p[marks==5]*D).astype('int64'):
        t,x,*z=map(int,pt)
        t-=D;x+=3*D//4
        if 4*abs(t)>=x or any(abs(a)>=D//4 for a in z):continue
        u=x*x-t*t
        for i,(l,r) in enumerate([(2,6),(6,10)]):
            if (l*D)**2<64*u<(r*D)**2:
                groups[i].append(A(u).sqrt()/D)
    assert list(map(len,groups))==[q['near'],q['far']]
    return groups
def tick(x):return int((x*10**10).floor().unique_fmpz())
def read(G):
    inv=[];readable=A(1)
    for E in (1,2,3):
        v=[(2*A.pi()*r*E).exp() for r in G]
        up=sum(1/(w-1) for w in v)
        down=len(G)+up
        inv.append((down/up).log()/E)
        # probability that at least one thermalized detector was excited
        # across all sites, ignoring other reconstruction requirements
        no=sum((w/(w+1)).log() for w in v)
        readable*=1-(B*no).exp()
    return inv,sum(G)/len(G),readable
def compare(n,f):
    x,a,p=read(n)
    y,b,q=read(f)
    ratios=[j/i for i,j in zip(x,y)]
    err=max(abs(t/2-1) for t in ratios)
    spread=max(ratios)/min(ratios)-1
    e=abs(b/a/2-1)
    assert err<A('.1') or err>A('.1')
    assert spread<A('.01') or spread>A('.01')
    assert e<A('.1') or e>A('.1')
    return [*map(tick,ratios),int(err<A('.1')),int(spread<A('.01')),tick(b/a),int(e<A('.1')),int((p*q*10**10).upper().ceil().unique_fmpz())]
if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('d n r mode near far priorLapse priorAgree ratio1 ratio2 ratio3 pooledLapse pooledAgree localRatio localLapse readUpper'.split())
    for row in csv.DictReader(open('original.csv')):
        q={k:v if k=='mode' else int(v) for k,v in row.items()}
        n,f=radii(q)
        out=compare(n,f) if n and f else [-1]*7+[0]
        w.writerow([q[k] for k in 'd n r mode near far lapse agree'.split()]+out)
