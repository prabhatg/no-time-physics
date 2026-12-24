"""Earth gap scores and prospective projection for synchronous mean data.
Optional input JSON: mean[3] nHz, cov[3,3] nHz^2, bias (total projected nHz).
No inference here validates the instrumental assumptions.
"""
import math,sys,json
import numpy as np
from scipy.stats import norm
F=9.80665/(math.pi*299792458)*1e9
h,y,z=-11.777/42.577,11.777/32.434,.337/3.24
w=np.array([1.,-1.,-(y-h)/(1-z)])
def predict(p,n,Y=-.030,N=.196,X=.020,T=.658):
    xe=X*p+T*n
    he=Y*p+.87*n
    return F*np.array([xe-h*p,xe-y*he,.013*p+N*n-z*he])
def report(d,S,b):
    d,S=np.asarray(d,float),np.asarray(S,float)
    if (d.shape!=(3,) or S.shape!=(3,3) or not np.isfinite(d).all()
        or not np.isfinite(S).all() or not np.allclose(S,S.T,atol=1e-15,rtol=0)
        or np.linalg.eigvalsh(S).min()<0 or not math.isfinite(b) or b<0):
        raise ValueError('invalid summary')
    c=w@d
    se=math.sqrt(w@S@w)
    if se>.004 or b>.003:
        print('inconclusive: precision or bias');return
    print('C, SE, lower, upper',*(round(float(v),8) for v in (c,se,c-cut,c+cut)),
          'reject zero',bool(abs(c)>cut),'reject fixed',bool(abs(c-C)>cut))
k=.6377
a=predict(k,-k)
C=w@a
cut=.003+2.576*.004
t=1-np.array([h,y,z])
assert abs(w@t)<1e-14
print('weights',w,'rms',round(np.linalg.norm(w),7))
print('kp kn He_p Xe/H Xe/He Ne/He D C C_lowN C_highN')
for p,n in [(k,-k),(.638,-.583),(.6445,-.6045),(.5,.5),(1/3,-1/3)]:
    for Y in [-.03,-.027]:
        d=predict(p,n,Y)
        print(*['%.7f'%v for v in [p,n,Y,*d,d[0]-d[1],w@d,
                                     w@predict(p,n,Y,.176),w@predict(p,n,Y,.216)]])
        assert abs(w@(d-predict(p,n,Y,X=0,T=1)))<1e-13
P=w@predict(1,0)
Q=w@predict(0,1)
print('response p,n, N sign flip, dC/dN, dC/dHe_p',
      *['%.8g'%v for v in [P,Q,.196-C/(-k*F*w[2]),-k*F*w[2],k*F*(y-z*w[2])]])
print('cut, size upper, worst miss upper, hours Ne alone forbids faster',
      '%.6g %.7g %.5g %.8g'%(cut,2*norm.sf(2.576),norm.cdf((cut+.003-C)/.004),6*(w[2]*.58/.004)**2))
print('synthetic injection with common rotation')
S=1e-6*np.eye(3)+.0001*np.outer(t,t)
report(a+100*t,S,.003)
report(100*t,S,.003)
report(a,np.eye(3),.003)
gap=F*k*4.135667696e-24
print('eV per gap %.8g'%gap)
for label,v in [('Xe',5.3e-22/gap),('Hg recast',9.1e-21/gap),
                ('Hg combination',2.2e-21/(gap*(1-.369139)/3)),('Rb',3.4e-18/gap),
                ('Sr 1 sigma',1.1e-7/(1.7e-25*k)),('static EDM limit/one',1.8/17),
                ('annual guide/six',6.8/23.76),('D-wave widths',21.5/.66),
                ('SK ideal count ceiling/prediction',-math.log(.1)/(8.72e-15*541.7/365.25))]:
    print(label,'%.7g'%v)
if len(sys.argv)>1:
    with open(sys.argv[1]) as f: data=json.load(f)
    report(data['mean'],data['cov'],data['bias'])
