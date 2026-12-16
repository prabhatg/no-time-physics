from spectrum import grid,line
from sites import radii
from trials import *
from functools import lru_cache
ctx.prec=170
eta=2*np.arctanh(.25)
@lru_cache(None)
def prep(tag,N):
    s,w=grid(tag,'.02',N)
    m=tag/100
    I=w.sum()
    M=line(tag)
    g2=float(dict(cases)[tag])*I*float(sum(z.rho(M.n) for z in M.channels))/(4*m)
    # Im(-1/F)(m²)=1/(π sumρ), so g²=Γ/(2π density per energy at m).
    return np.sqrt(s),w/I,g2
def stats(R,tag,N,rwa):
    E,w,g2=prep(tag,N);m=tag/100
    r=np.array([float(x) for x in R])[:,None]
    t=eta*r
    b=1/np.expm1(2*np.pi*r*E)
    D=np.sinc((E-m)*t/(2*np.pi))**2
    H=np.sinc((E+m)*t/(2*np.pi))**2 if not rwa else 0
    up=g2*t[:,0]**2*((b*D+(1+b)*H)@w)
    down=g2*t[:,0]**2*(((1+b)*D+b*H)@w)
    assert (down>up).all() and (up>0).all()
    ready=np.prod([-np.expm1(32768*np.log1p(-z).sum()) for z in [up,down]])
    return np.log(down.sum()/up.sum())/m,ready
def compare(G,N,rwa):
    y=[];p=1.
    for tag in [199,150]:
        (a,x),(b,z)=[stats(g,tag,N,rwa) for g in G]
        y.append(b/a)
        p*=x*z
    err=max(abs(v/2-1) for v in y)
    gap=max(y)/min(y)-1
    return [*y,p,err,gap]
if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('key d mode r oldwrong rwa ratio199 ratio150 probability lapse agree'.split())
    for i,q in enumerate(rows('original.csv')):
        G=radii(q)
        for c in (0,1):
            out=[-1,-1,0,-1,-1]
            if all(G):
                a=compare(G,128,c);b=compare(G,192,c)
                assert max(abs(x/y-1) if abs(y)>1e-19 else abs(x-y) for x,y in zip(a[:3],b[:3]))<1e-8
                assert abs(b[3]-.10)>1e-8 and abs(b[4]-.01)>1e-8
                out=[*(format(x,'.6g') for x in b[:3]),int(b[3]<.10),int(b[4]<.01)]
            w.writerow([i,q['d'],q['mode'],q['r'],int(q['agree']==1 and q['lapse']==0),c,*out])
