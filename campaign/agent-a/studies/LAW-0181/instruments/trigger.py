import numpy as np
from math import pi
rng=np.random.default_rng(1814051)
def matter(p):
    mass=.1+1-np.cos(p)
    return 2*np.arcsinh(np.sqrt((np.sin(p)**2+mass**2)/(4*(1+mass))))
def light(p):
    return 2*np.arcsinh(np.sin(p/2))
k=2*pi/64
G=matter(2*k)-matter(k)
W=light(2*k)-light(k)
print('carrier %.10f photon %.10f'%(G,W))
def transform(g,rate,loss,nu):
    s=loss-1j*nu
    if g==0 and s==0:return 0j
    formula=rate*g*g/((2*s+rate)*(g*g+rate*s+s*s))
    A=np.array([[0,-.5j*g],[-.5j*g,-rate/2]])
    R=np.kron(A,np.eye(2))+np.kron(np.eye(2),A.conj())
    z=rate*np.linalg.solve(s*np.eye(4)-R,[1,0,0,0])[3]
    assert abs(z-formula)<1e-10
    return z
for name,carrier,photon,meter,lamp,loss in [
        ('flat',1,1,1,0,.005),('uniform',1,1,1,.04,.005),('common',.9,.9,.9,.04,.005),
        ('lab-rate',.9,.9,1,.04,.005),('photon-free',.9,1,.9,.04,.005),
        ('ideal',1,1,1,0,0),('null',0,1,1,0,.005)]:
    # Hole is common to both arms. Equal carrier potential shifts cancel.
    g=(carrier*matter(2*k)+lamp)-(carrier*matter(k)+lamp)
    response=lambda nu:transform(g,.08*meter,loss*meter,nu)
    success=response(0).real
    if name=='null':
        assert success==0
        print('null no hits, all lost')
        continue
    if name=='ideal':assert abs(success-1)<1e-10
    mu=response(photon*W)/success
    if name=='flat': ref=mu; eta=success
    if name in ['common','uniform']:assert abs(mu-ref)+abs(success-eta)<1e-10
    if name=='lab-rate':delta=abs(mu-ref)
    if name=='photon-free':assert max(delta,abs(mu-ref))>.005
    print(name,'hit %.8f X %.8f Y %.8f'%(success,mu.real,mu.imag))
    for beta in (mu.real,mu.imag):
        p=success*(1+beta)/2
        a,b,c=rng.multinomial(100000,[p,success-p,1-success])
        assert abs((a-b)/(a+b)-beta)<.02
        print('plus minus lost',a,b,c)
def arrival(L,axis):
    w=np.indices((L,)*3).reshape(3,-1)
    key=np.sort(np.minimum(w,L-w),axis=0)
    _,idx,back=np.unique(key[0]+L*(key[1]+L*key[2]),return_index=True,return_inverse=True)
    x=w*(2*pi/L)
    E=2*np.arcsinh(np.linalg.norm(np.sin(x[:,idx]/2),axis=0))
    p=np.prod(1+2*np.cos(x-axis[:,None]*pi/24),axis=0)**2
    p[0]=0
    p/=sum(p)
    f=p*np.exp(1j*(axis@x))
    amp=np.bincount(back,weights=f.real)+1j*np.bincount(back,weights=f.imag)
    broad=abs(np.exp(-1j*np.outer(np.arange(81),E))@amp)**2
    fine=np.arange(200,481)/40
    values=np.concatenate([abs(np.exp(-1j*np.outer(t,E))@amp)**2 for t in np.array_split(fine,6)])
    return broad,fine[np.argmax(values)]
hats=np.loadtxt('ticks.tsv')[:,-1]
for L in [64,96]:
    (a,f1),(b,f2),(c,f3)=[arrival(L,np.array(v)) for v in [(6,0,0),(4,4,2),(4,-4,2)]]
    assert max(abs(b-c))<1e-10
    i,j=np.argmax(a),np.argmax(b)
    span=6*hats[j-1]/hats[i-1]
    print('L',L,'photon peak',i,j,'P %.8f %.8f initial %.8g span %.7f passes'%(a[i],b[j],b[0],span),abs(span/6-1)<.1)
    assert f2==f3
    print('exploratory fine',L,'%.3f %.3f span %.8f'%(f1,f2,6*f2/f1))
