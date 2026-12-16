import io,contextlib
capture=io.StringIO()
with contextlib.redirect_stdout(capture):
    import sprinkle as s
import numpy as np, ctypes as c, math
assert open('sprinkle.csv').read()==capture.getvalue()
s.rng=np.random.Generator(np.random.PCG64(222012))
f=s.f._objects['0'].paths
f.argtypes=[c.c_void_p,c.c_int,c.c_double,c.c_void_p]
f.restype=None
def evaluate(x,q):
    y=c.c_double()
    f(x.ctypes.data,len(x),1/(math.pi*math.sqrt(6*q)),c.byref(y))
    return float(y.value)*2*math.pi*q
def stat(x):
    return f'{np.mean(x):.8g} ± {np.std(x,ddof=1)/math.sqrt(len(x)):.6g}'
print('normalized to H²/(4π), mean ± sample SEM, 1% and 10% sample gates')
for q,trials in [(100,256),(10000,32)]:
    for t in (1,3,6):
        d=math.expm1(t)
        p=[];g=[];a=[];worst=0
        for _ in range(trials):
            v=s.sample(q,t)
            x=v[np.linalg.norm(v[:,1:],axis=1)+v[:,0]<d]
            r=-x[::-1].copy()
            r[:,0]+=d
            k=np.sum((s.run(x)==0)&(s.run(r)[::-1]==0))
            p.append(k/(3*math.pi))
            l=np.sum(s.run(v)==0)
            assert l>0
            a.append(math.pi*math.sqrt(6*q)/l)
            if q==100:
                def tips(x):return np.vstack(([0]*4,x,[d,0,0,0]))
                forward,reverse=evaluate(tips(x),q),evaluate(tips(r),q)
                worst=max(worst,abs(forward-reverse))
                assert forward+1e-12>=p[-1] and worst<1e-10
                g.append(forward)
        p=np.array(p)
        a=np.array(a)
        print(q,t,'two',stat(p),'limit',round(1-math.tanh(t/2)**2,8),'same',stat(a*p),'rotated',stat(np.roll(a,1)*p),'silent pairs',sum(p==0))
        if g:print('all',stat(g),'passes',abs(np.mean(g)-1)<.01,abs(np.mean(g)-1)<.1,'reversed max',format(worst,'.3g'))
