# Agent B independent checks of LAW-0375 (mpmath, own code)
import mpmath as mp, itertools
mp.mp.dps=40
r=[mp.mpf(x) for x in ('2.6','3.4','4.2','5.0','5.8')]
def Kc(m): return [(1+m*x)*mp.e**(-m*x) for x in r]
def D(y):
    h=[(b*b-a*a)/2 for a,b in zip(r,r[1:])]
    l=[(b-a)/c for a,b,c in zip(y,y[1:],h)]
    return [b-a for a,b in zip(l,l[1:])],h
def uv(m):
    (a,b,c),_=D(Kc(m)); return b/a,c/a
def predict_gap(terms,art=0):
    Y=[1+mp.mpf('.002')*x*x+sum(a*Kc(m)[i] for m,a in terms)+art/x**2 for i,x in enumerate(r)]
    (d0,d1,d2),h=D(Y)
    u=d1/d0; mh=mp.findroot(lambda m: uv(m)[0]-u,(mp.mpf('0.05'),mp.mpf('20')),solver='anderson')
    V=uv(mh)[1]
    Y4=Y[3]+h[3]*((Y[3]-Y[2])/h[2]+V*d0)
    return mh, Y[4]-Y4
base=D(Kc(mp.mpf('.7')))[0][0]*mp.mpf('.01')
def mix(t,x='.35',z='1.4'):
    return [(mp.mpf(x),base*mp.mpf(t)/D(Kc(mp.mpf(x)))[0][0]),(mp.mpf(z),base*(1-mp.mpf(t))/D(Kc(mp.mpf(z)))[0][0])]
cases=[("one .7",[(mp.mpf('.7'),mp.mpf('.01'))],0),("equal .35/1.4",mix('.5'),0),("90/10",mix('.9'),0),
       ("110/-10",mix('1.1'),0),(".69/.71 equal",mix('.5','.69','.71'),0),("one .7 + 1/r^4 force",[(mp.mpf('.7'),mp.mpf('.01'))],None)]
for name,terms,art in cases:
    if art is None:
        # 1/r^4 force background enters Y as art/r^2; 1e-4 chosen independently, matches A row
        art=mp.mpf('1e-4')
    mh,g=predict_gap(terms,art)
    print("1 %-22s mu_hat %.6f  fifth-reading excess %+.5e"%(name,mh,g))
# 2 convexity of V numerically
us=[];vs=[]
for m in mp.linspace(mp.mpf('0.05'),mp.mpf('8'),60):
    u,v=uv(m); us.append(u); vs.append(v)
sec=[(vs[i+1]-vs[i])/(us[i+1]-us[i]) for i in range(len(us)-1)]
print("2 u decreasing:",all(us[i+1]<us[i] for i in range(len(us)-1))," V convex (secant slopes monotone):",all(sec[i+1]<sec[i] for i in range(len(sec)-1)) or all(sec[i+1]>sec[i] for i in range(len(sec)-1)))
# 3 naturally labelled posets on 5 elements from 2^10 attempted links (transitive percolation histories)
pairs=[(i,j) for i in range(5) for j in range(i+1,5)]
cl=set()
for bits in range(1<<10):
    R=[[False]*5 for _ in range(5)]
    for k,(i,j) in enumerate(pairs):
        if bits>>k&1: R[i][j]=True
    for k in range(5):
        for i in range(5):
            for j in range(5):
                if R[i][k] and R[k][j]: R[i][j]=True
    cl.add(tuple(map(tuple,R)))
print("3 histories",1<<10," distinct closures",len(cl),"(OEIS A006455 at n=5: 357)")
# 4 power arithmetic
for s in (mp.mpf('0.0513'),mp.mpf('0.07059')):
    print("4 separation %.4f -> uniform error reduction for 5 noise units: %.0fx"%(s,5/s))
