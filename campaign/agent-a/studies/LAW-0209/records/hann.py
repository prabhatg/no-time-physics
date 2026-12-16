from thermal import *
from scipy.integrate import quad
from collections import Counter
def shape(z,weighted):
    y=np.sinc(z/(2*np.pi))**2
    if weighted:y*=2/3/(1-(z/(2*np.pi))**2)**2
    return y
def field(R,tag,N,weighted,rwa):
    E,w,g2=prep(tag,N);m=tag/100
    r=np.array([float(x) for x in R])[:,None]
    t=eta*r
    b=1/np.expm1(2*np.pi*r*E)
    D=shape((E-m)*t,weighted)
    H=shape((E+m)*t,weighted) if not rwa else 0
    up=g2*t[:,0]**2*((b*D+(1+b)*H)@w)
    down=g2*t[:,0]**2*(((1+b)*D+b*H)@w)
    ready=np.prod([-np.expm1(32768*np.log1p(-z).sum()) for z in [up,down]])
    return np.log(down.sum()/up.sum())/m,ready
def evaluate(G,weighted,rwa,N):
    v=[];P=1.
    for tag in [199,150]:
        (a,x),(b,y)=[field(g,tag,N,weighted,rwa) for g in G]
        v.append(b/a);P*=x*y
    return [*v,P]
def calc():
    sampled=rows('original.csv')
    source=rows('old154.csv')
    old=[q['key'] for q in source if q['truth']==0 and q['agree']==1]
    assert len(old)==21
    for i in old+[-1]:
        G=radii(sampled[i]) if i>=0 else [[A('.5')],[A(1)]]
        for gate in [0,1]:
            for rwa in [0,1]:
                x=evaluate(G,gate,rwa,128)
                y=evaluate(G,gate,rwa,192)
                assert max(abs(a/b-1) for a,b in zip(x,y))<1e-7
                a,b,p=y
                err=max(abs(a/2-1),abs(b/2-1))
                mismatch=max(a,b)/min(a,b)-1
                assert abs(err-.10)>1e-7 and abs(mismatch-.01)>1e-7
                yield [i,gate,rwa,format(a,'.7g'),format(b,'.7g'),format(p,'.6g'),int(err<.10),int(mismatch<.01)]
if __name__=='__main__':
    for z in [0,.001,.5,1.5,2.6]:
        ref=quad(lambda u:np.cos(z*(u-.5))*np.sin(np.pi*u)**2*(8/3)**.5,0,1)[0]**2
        assert abs(ref-shape(z,1))<1e-12
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('key hann rotatingOnly ratio199 ratio150 pReadable lapse agree'.split())
    out.writerows(calc())
