import numpy as np, csv
from numpy import pi,cos,sin,sqrt,exp
from itertools import product
from functools import lru_cache
rho=1e-7;A=.001;kap=pi/2;hbar=.0001
gaps=np.array([.00015624694812288453,.00042603428175664107])
speeds=(.05,.1,.2,.4,.8,1.2)
def table(file,names):
    f=open(file+'.csv','w',newline='')
    w=csv.writer(f,lineterminator='\n');w.writerow(names.split())
    return f,lambda *x:w.writerow(x)
def data(file):
    with open(file+'.csv') as f:return list(csv.DictReader(f))
def arms(name):
    basis=np.eye(3)
    if name=='x':return basis[:1],np.ones(1),np.ones(1)
    if name=='shear':return basis[:2],np.ones(2),np.array([1.,-1.])
    if name=='three':return basis,np.ones(3),np.ones(3)
    body=np.array([[1,i,j] for i,j in product([1,-1],repeat=2)])/sqrt(3)
    if name=='seven':return np.vstack([basis,body]),np.repeat([.4,.45],[3,4]),np.ones(7)
    assert name=='thirteen'
    face=np.array([basis[i]+s*basis[j] for i,j in [(0,1),(0,2),(1,2)] for s in [-1,1]])/sqrt(2)
    return np.vstack([basis,body,face]),np.repeat([2/7,27/140,8/35],[3,4,6]),np.ones(13)
@lru_cache(None)
def sky(n):
    z,w=np.polynomial.legendre.leggauss(n)
    z=np.repeat(z,2*n)
    a=np.tile(np.arange(2*n)*pi/n,n)
    r=sqrt(1-z*z)
    v=np.array([r*cos(a),r*sin(a),z]).T
    b=np.array([z*cos(a),z*sin(a),-r]).T
    c=np.array([-sin(a),cos(a),0*z]).T
    return v,b,c,np.repeat(w,2*n)/(4*n)
def project(e,V):
    n,b,c,w=V
    B=b@e.T;C=c@e.T
    return n@e.T,np.stack([B*B-C*C,2*B*C,B*B+C*C],axis=1)
def F(x):return cos(x)/(1-(x/kap)**2)
def response(name,chi,n=32,err=0.,scale=1.):
    e,w,d=arms(name);d=d.astype(complex)*scale;d[0]*=1+err
    V=sky(n)
    mu,pol=project(e,V)
    amp=np.einsum('dpa,da->dp',pol,F(mu*chi)*(w*d))
    I=abs(amp)**2;T=I[:,0]+I[:,1];B=I[:,2]
    # Kinematic energy-momentum symmetry, independent angular weighted vector.
    T0,B0=V[3]@T,V[3]@B
    recoil=max(np.linalg.norm((V[3]*t)@V[0])/max(1e-18,val) for t,val in [(T,T0),(B,B0)])
    return T0,B0,recoil
def angular():
    f,w=table('sky','case chi polar tensor scalar tensorOverShear recoil')
    g,u=table('signals','case chi q error tensor scalar power logRateScaled ratio apparentQ scalarOnlyFraction')
    for chi in speeds:
        for n in [16,32,64]:
            ref=response('shear',chi,n)
            for name in ('x','shear','three','seven','thirteen'):
                T,B,R=response(name,chi,n)
                w(name,chi,n,T,B,T/ref[0],R)
                if n!=64 or name in ['x','shear']:continue
                print(name,chi,'T/shear',T/ref[0],'q bias',6*T/(15*ref[0]+5*T))
                for label,x in [('ideal',0),('permille',.001),('percent',.01),('lag',exp(-.01j)-1)]:
                    t,b,r=response(name,chi,n,x)
                    for q in [0.,1e-5,.01]:
                        d=(1-q)*t+q*b
                        ratio=d/((1-q)*ref[0]+q*ref[1])
                        power=(2*rho*(chi/kap)**2*A)**2*chi**2*d/2
                        u(name,chi,q,label,t,b,power,power/(2*hbar*1e-20*chi),ratio,6*ratio/(15+5*ratio),q*b/d)
    f.close();g.close()
def optical():
    f,w=table('optics','case chi view q plus cross common armX armY')
    g,u=table('clocks','chi tipSpeed pairStock phaseA phaseB meanLag')
    for chi in speeds:
        # proper times over one period. Both clocks sample the same trajectory.
        t=np.arange(4096)*2*pi/4096
        v=A*chi*sin(t)
        diff=np.mean(-v*v/(1+sqrt(1-v*v)))
        u(chi,A*chi,rho*A*A*chi*chi/2,*(gaps*diff*(2*pi/chi)/hbar),diff)
        for name in ('x','shear','three','seven','thirteen'):
            e,W,d=arms(name)
            for label,a,z in [('pole',0.,1.),('tilt',.31,.63),('edge',pi/4,0.)]:
                r=sqrt(1-z*z)
                V=[np.array([row]) for row in [[r*cos(a),r*sin(a),z],[z*cos(a),z*sin(a),-r],[-sin(a),cos(a),0]]]+[None]
                mu,pol=project(e,V)
                def strain(s):
                    return (-2*rho*(chi/kap)**2*A/1000)*np.einsum('dpa,da->p',pol,F(mu*chi)*(W*d*s))
                raw=strain(1)
                assert np.all(strain(0)==0) and np.all(strain(-1)==-raw)
                for q in [0.,1e-5,.01]:
                    p,c,b=raw*np.array([1-q,1-q,q])
                    w(name,chi,label,q,p,c,b,(p+b)/2,(b-p)/2)
    f.close();g.close()
if __name__=='__main__':angular();optical()
