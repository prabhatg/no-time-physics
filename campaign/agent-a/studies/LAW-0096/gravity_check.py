import numpy as np,json
from scipy.optimize import brentq
from scipy.integrate import quad
from apparatus import rows
A,B=24.,64.
def f(m,r): return 1-2*m/r
def root(m,r): return np.sqrt(f(m,r))
def rest(i,o,r): return r*(root(i,r)-root(o,r))
def solve(i,mu,r):
    return brentq(lambda m:rest(i,m,r)-mu,i,r/2,xtol=1.e-14)
def observe(m,adm):
    b=root(m,B)
    center=np.exp(-quad(lambda r:m/(r*r*f(m,r)),A,B)[0])*root(adm,B)
    # radial derivative in the proper frame of log lapse
    grav=(np.log(root(m,40.001))-np.log(root(m,39.999)))*root(m,40)/.002
    radar=2*b*(quad(lambda r:1/f(m,r),A,B)[0]+quad(lambda r:1/root(m,A),0,A)[0])
    return np.array([center,grav,radar,root(adm,128)])
def pulse(m,h,adm,D):
    def mass(z): return m+(h-m)*z*z*(3-2*z)
    def rate(z): return (h-m)*6*z*(1-z)/D
    def flux(r): return quad(lambda z:-rate(z)*D/root(mass(z),r),0.,1.)[0]
    z=np.linspace(0,1,1025)
    def jump(i,o,di,do,r):
        def side(w,dw):
            v=root(w,r)
            return (w/r**2-dw/(r*v*v))/v+v/r
        p=(side(o,do)-side(i,di))/(8*np.pi)
        density=rest(i,o,r)/(4*np.pi*r*r)
        return [p.min(),p.max(),np.max(abs(p)/density)]
    return dict(D=D,loss=flux(A),gain=flux(B),inner=jump(0,mass(z),0,rate(z),A),
                outer=jump(mass(z),adm,rate(z),0,B),peakLum=-(h-m)*1.5/D)
T=json.load(open('timed.json'))
L=json.load(open('gr_lock.json'));results={}
for i,(name,M,*_) in enumerate(rows):
    P=np.load('m_%d_320.npz'%i)['power']
    q=np.sum(2*np.sin(np.arange(320)*np.pi/320)**2*P.sum(1))/M
    E=T[name]['0']['E']
    m=solve(0,3+E,A);adm=solve(m,3,B)
    h=solve(0,3+E-q,A)
    outer=rest(h,adm,B)
    before=observe(m,adm); after=observe(h,solve(h,outer,B))
    delta=after-before
    tests=[pulse(m,h,adm,d) for d in (8,24)]
    residual=max(abs(adm-solve(h,outer,B)),*(max(abs(t['loss']-q),abs(t['gain']+3-outer)) for t in tests))
    assert 0<q<E and residual<1e-10 and abs(delta[3])<1e-11 and delta[0]>0 and max(delta[1:3])<0
    err=abs(np.array(L[name]['delta'])[:3]/delta[:3]-1)
    results[name]=dict(E=E,q=q,m=m,h=h,adm=adm,dm=m-h,outer=outer,binding_change=outer-3-q,
                transfer=tests,errors=err.tolist(),residual=residual,initial=before.tolist(),delta=delta.tolist())
    print(name,'q',round(q,8),'delta',delta,'err%',np.round(err*100,5))
def contrast(data):return data['sign']['delta'][0]-data['force']['delta'][0]
print('sign minus force lapse',contrast(L),contrast(results),'relative error',abs(contrast(L)/contrast(results)-1))
err=np.array([v['errors'] for v in results.values()])
print('max',err.max(),'fails',(err>.02).sum(),'of',err.size,'residual',max(v['residual'] for v in results.values()),
      'max |p|/sigma',max(t[k][-1] for v in results.values() for t in v['transfer'] for k in ['inner','outer']))
json.dump(results,open('gravity.json','w'),indent=2)
