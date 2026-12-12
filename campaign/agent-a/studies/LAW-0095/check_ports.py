import numpy as np,json,math
from scipy.integrate import solve_ivp
from scipy.optimize import bisect
from functools import lru_cache
from design import cases
from coupled import sector
@lru_cache(None)
def paths(M,k,same):
    # Solve Hamilton's equations for each ray and integrate rest-energy variations.
    # Fixed Q, first find the velocity of the ground sector by bisection.
    t=2 if same else 0
    def balance(p):
        return math.sqrt(25+p*p)+math.sqrt(49+p*p)+math.sqrt(M*M+t*t*p*p)-M-14
    p0=bisect(balance,.01,10,xtol=1e-14)
    A=[]; pg=[]; energy=[]
    for i in range(2):
        for j in range(3):
            a=.21*i+k*i*j
            b=[0.,.135,.246][j]
            def deriv(z,y):
                p=y[0]
                x=5+a*z; v=7+b*z
                E=math.sqrt(x*x+p*p); F=math.sqrt(v*v+p*p)
                W=math.sqrt(M*M+(t*p)**2)
                dt=1/(p/E+p/F+t*t*p/W)
                ta=x*dt/E; tb=v*dt/F
                return [-a*ta-b*tb,ta,tb]
            sol=solve_ivp(deriv,[0,1],[p0,0,0],method='DOP853',rtol=1e-12,atol=1e-13)
            p,ta,tb=sol.y[:,-1]
            A.append(-a*ta-b*tb)
            pg.append(p)
            E=math.sqrt(M*M+(t*p)**2)
            energy.append(E-M)
            assert abs(math.hypot(5+a,p)+math.hypot(7+b,p)+E-M-14)<1e-10
            assert abs(A[-1]-(p-p0))<1e-10
    return np.array(A),np.mean(pg),np.mean(energy)
@lru_cache(None)
def checks(M,L,k,same):
    action,p,e=paths(M,k,same)
    z=np.exp(1j*L*action).reshape(2,3)/math.sqrt(6)
    a=sum(abs(z[0,:]+z[1,:])**2)/2
    b=sum(abs(z.sum(1))**2)/3
    joint=abs(z.sum())**2/6
    rho=z@z.conj().T
    witness=(1-(rho@rho).trace().real)/2
    return np.array([a,b,joint,e,p,witness])
def shell(R):
    def field(mu):
        target=mu/(4*math.pi*R**2)
        f=lambda m: math.sqrt(1-2*m/R)
        m=bisect(lambda v:(1-f(v))/(4*math.pi*R)-target,0,.49*R,xtol=1e-13)
        pressure=((f(m)-1)/R+m/(R**2*f(m)))/(8*math.pi)
        assert 0<pressure<target
        # radial static observer follows a Killing orbit. sqrt(g_rr) a^r.
        r=2*R
        gtt=1-2*m/r
        gamma=.5*gtt*(2*m/r**2)
        accel=gamma/gtt/math.sqrt(gtt)
        return np.array([math.exp(.5*math.log(1-2*m/R)),accel,m,pressure,mu-m])
    return field(6)-field(4)
v=json.load(open('propagation.json'))
data,grav=json.load(open('ports.json'))
def counted(label):
    i=next(i for i,c in enumerate(cases) if c[0]==label)
    name=label+'_8' if label+'_8' in v else label+'_4'
    return np.array(v[name][1])[:,3:,:].sum((0,1)),cases[i][-1]
maxcond=0; actual={}; diffs=[]; rival=[]
for (label,M,L,k),kernel,target,base in data:
    w,o=counted(label)
    sums=np.zeros(6)
    for j,port in enumerate(w):
        u=1 if j&2 else -1
        r=1 if j&1 else -1
        same=u==r
        z=checks(M,L,k,same).copy()
        maxcond=max(maxcond,max(abs(z-kernel[int(same)])))
        z[4]*=-o*(u+r)
        for p in paths(M,k,same)[1:2]:
            assert abs(o*u*p+o*r*p-o*(u+r)*p)<1e-12
        sums+=port*z
    actual[(label,M,L,k)]=sums
    diffs.append(abs(sums-target))
    if k==0:rival.append((abs(sums[2]-base[2]),label,M,L,sums[2],base[2]))
print('coupled rows',len(data),'max conditional',maxcond,'max transfer by metric',np.max(diffs,0),'misses',sum(max(r[:5])>.01 for r in diffs))
print('separable joint rival misses',sum(x[0]>.01 for x in rival),'of',len(rival),'worst',max(rival))
print('witness max per port',max((checks(M,L,0,d)[-1],M,L,d) for M in [10,30] for L in [7,19,43] for d in [0,1]))
print('hidden extra energy max change',max((abs(a[2]-actual[(c,m,l,0)][2]),c,m,l,a[2],actual[(c,m,l,0)][2]) for (c,m,l,k),a in actual.items() if k))
for c in ['replay','defect','A','B','early','late']:
    for L in [7,19,43]:print(c,10,L,'no extra',actual[c,10,L,0])
for s in [1,.5,.25,.125,.0625,.03125]:
    print('gap factor',s,'antisymmetric opposite and same',sector(10,43,0,scale=s)[:,-1])
a=b=d=0
for label,R,ref,forecast in grav:
    ans=shell(R)
    hit=counted(label)[0].sum()
    a=max(a,max(abs(ans-ref)))
    b=max(b,max(abs(hit*ans-forecast)))
    d=max(d,max(abs(hit-np.array(forecast)/ans)))
    if label=='replay':
        print('R',R,'mass rival excess fraction',2/ans[2]-1,'conditional',ans,'per launch',ans*hit)
print('GR rows',len(grav),'max conditional, absolute, scaled',a,b,d)
assert a<1e-9 and maxcond<1e-8
json.dump([[list(k),a.round(12).tolist()] for k,a in actual.items()],open('matter.json','w'))
