"""Exterior harmonic solution and dynamical flux, scaling and adverse checks."""
import numpy as np,json
R=json.load(open('runs.json'))
# harmonic exterior K=1+k/u in isotropic radius u, k=3.5
k=3.5
for n in (801,1601,3201):
    u=np.linspace(.7,20,n)
    D=lambda a:np.gradient(a,u,edge_order=2)
    H=1+k/u
    r=u*H**.25
    dr=lambda a:D(a)/D(r)
    N=H**(-.25)
    f=(1-k/(4*u*H))**2
    A=(1-1/H)/2
    x=np.sqrt(3)/4*np.log(H)
    Z=np.exp(2*np.sqrt(3)*x)
    red=N/np.sqrt(f)
    Q=Z*r*r*dr(A)/red
    m=r*(1-f)/2
    e=Q**2/(r*r*Z)
    norms=[max(abs(v[5:-5])) for v in [Q+k/2,dr(m)-.5*(r*r*f*dr(x)**2+e),
        dr(np.log(red))-r*dr(x)**2,dr(r*r*red*f*dr(x))+np.sqrt(3)*red*e]]
    print('exterior',n,'residuals',norms)
    for sign in [1,-1]:
        U=N*np.exp(-np.sqrt(3)*x)+2*sign*A
        assert np.max(abs(U-(1 if sign==1 else 2/H-1)))<1.e-12
    if n==3201: assert max(norms)<.0001
print('pp test energy',U[0],U[-1],'same sign = 1')
for key in ['drift','flux']:
    print('max',key,np.max([v[-1][key] for v in R.values()],0))
for n,rows in R.items():
    raw=np.array([v['output'] for v in rows])
    if n!='vacuum':
        d=np.max(abs(np.diff(raw,axis=0)),axis=1)
        print(n,'refinement ratio',d[0]/d[1])
        assert d[1]<d[0]
    assert max(rows[-1]['drift']+rows[-1]['flux'])<.001
read=lambda n:np.array(R[n][-1]['output'])
print('like minus unlike',read('like')-read('unlike'))
print('weak*100 vs unlike (time and phases)',100*read('weak')[[0,1,3]],read('unlike')[[0,1,3]])
print('strong signal over original occupation tolerance',read('strong')[[2,4]]/1.e-4)
print('strong probe details',R['strong'][-1]['probes'])
# Replay solver witnesses, including actual vector embedding for the relaxed tower.
v=2.
print('H=2 same and opposite energies',1/v+(1-1/v),1/v-(1-1/v))
m,t=206.7682827,3477.23
a=84/5
w=((a*m)**2+(a-1)**2-t*t)/(2*a*(a-1)*m)
print('nonadjacent dot cosine',w)
assert -1<=w<=1
e=np.array([1.,0.])
mu=m*np.array([w,np.sqrt(1-w*w)])
step=(mu-e)/5
tower=lambda j:np.linalg.norm(e+j*step)
print('tower 0,1,5,84 masses at one common independent charge',[tower(j) for j in (0,1,5,84)])
assert abs(tower(84)-t)<1.e-9
# Effective potential witness. This is not an embedding of the required stress.
for x in [.5,1,1.5]:
    print('restoring potential',x,x-2*x*x+x*x*x)
    assert abs(x-2*x*x+x*x*x-x*(1-x)**2)<1.e-12
