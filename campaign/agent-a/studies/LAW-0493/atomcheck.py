"""LAW-0493 independent atom replay. Standard library and two CSV files."""
import ast, cmath, csv, math as m, itertools
from pathlib import Path
base=Path(__file__).resolve().parent
F=2.207e-25*9.8
h=6.62607015e-34
hb=h/(2*m.pi)
B=2.588572455e9
alpha=.0125

def components(k,phi):
    # Inverse DFT of periodic, detrended conditional gain (triangular kernel).
    for j in range(k):
        theta=(phi+2*m.pi*j)/k
        amp=(m.sin(phi/2)/(k*m.sin(theta/2)))**2 if theta else 1.
        yield theta,amp

def exact(k,phi,mu):
    return sum(a*cmath.exp(complex(-2*mu*m.sin(u/2)**2,mu*m.sin(u))) for u,a in components(k,phi))
def direct(k,phi,mu):
    x=cmath.exp(1j*phi)
    p=m.exp(-mu)
    s=0j
    for n in range(150):
        q,r=divmod(n,k)
        s+=p*x**q*((k-r+r*x)/k)
        p*=mu/(n+1)
    return s
err=max(abs(exact(k,phi,mu)-direct(k,phi,mu))
        for k in range(1,11) for phi in (.0001,1.,m.pi/2,m.pi,4.)
        for mu in (.01,.5,1.,3.,13.,20.))
assert err<1e-12
print('DFT vs direct Poisson sum 300 cases error below 1e-12')
def damping(k,phi,rate):
    return 2*rate*k*m.sin(phi/(2*k))**2

# Fit offset plus two templates via twice reorthogonalized normalization.
def inner(x,y):
    return m.fsum(a*b for a,b in zip(x,y))
def test(data,w,wt,cap):
    ts,ys,es=zip(*data)
    weights=[1/e if wt else 1. for e in es]
    ws=[(t-min(ts))*w for t in ts]
    q=[]
    values=[]
    for col in [[1.]*len(ts),list(map(m.sin,ws)),list(map(m.cos,ws)),ys]:
        v=[a*b for a,b in zip(col,weights)]
        for _ in range(2):
            for u in q:
                d=inner(v,u)
                v=[x-d*y for x,y in zip(v,u)]
        norm=m.hypot(*v)
        u=[x/norm for x in v]
        q.append(u)
        values.append(inner(u,[a*b for a,b in zip(ys,weights)]))
    A=m.hypot(*values[1:3]); L=norm
    W=m.hypot(*weights); e=W*cap
    v=len(ts)-3
    crit=m.sqrt(alpha**(-2/v)-1)
    flo=max(0,A-crit*L)/(W*(1+crit))
    return (1+(max(0,A-e)/(L+e))**2)**(-v/2),flo

with open(base/'Xu2a.csv') as stream:
    X=[(float(t)*.001,float(a),float(s)) for t,a,s in list(csv.reader(stream))[1:] if float(t)>20000]
with open(base/'Panda2.csv') as stream:
    Y=sorted(ast.literal_eval(list(csv.reader(stream))[-1][0].replace('{','[').replace('}',']')))
assert len(X)==25 and len(Y)==20
P=F*299792458/2
print('output energy %.8g J, frequency per single quantum %.8g Hz'%(P/B,P/(B*h)))
for tag,d,w,data in [('Xu',3.9e-6,2*m.pi*12700,X),('Panda',1.9e-6,38700,Y)]:
    phi=F*d/(B*hb)
    a=min(x[0] for x in data)
    D=damping(2,phi,B)
    cap=m.exp(-a*D)
    print('%s phi %.10g D %.10g Omega/Omega0 %.12g cap %.10g exact %.10g'%
          (tag,phi,D,2*m.sin(phi/2)/phi,cap,abs(exact(2,phi,2*B*a))))
    for wt in (False,True):
        p,c=test(data,w,wt,cap)
        print('%s w%d upper p %.9g lower amplitude %.9g'%(tag,wt,p,c))
        if c>0:
            for charge in (False,True):
                for k in range(2,501):
                    s=m.log2(k) if charge else 1.
                    if m.exp(-a*damping(k,phi*s,B/s))>=c:
                        print('k threshold charged%d %d'%(charge,k))
                        break
    if tag=='Xu':
        print('Xu .5/e crossing at most %.9gs'%(m.log(2*m.e)/D))
        for k in [2,4,8,16,32,64]:
            s=m.log2(k)
            print('k %d uncharged and charged D %.8g %.8g /s'%(k,damping(k,phi,B),damping(k,phi*s,B/s)))
# Two fair bits cycled versus independent fair bits.
for repeat in (False,True):
    gs=[]
    for a,b,c in itertools.product(range(2),repeat=3):
        if repeat: c=a
        gs.append((2+b-a,2+c-b))
    print('repeat%d leading gap counts'%repeat,[sum(g==i for g,t in gs) for i in (1,2,3)],'two gaps sum to 4',sum(g+t==4 for g,t in gs)/len(gs))
