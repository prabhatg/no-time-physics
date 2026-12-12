import numpy as np,json
from cases import cases
def optics(a):
    # Piecewise mid-point prediction using only speed and origin lapse
    r=np.arange(161)/20
    h=1/80
    t=x=age=0.
    for i in range(len(a)-1):
        speed=(a[i,20:]+a[i+1,20:])/2
        def c(z): return np.interp(8-abs(8-z),r,speed)
        step=h*c(x+.5*h*c(x))
        tick=h*(a[i,5]+a[i+1,5])/2
        if x+step>=16: return age+tick*(16-x)/step
        x+=step
        age+=tick
    raise ValueError('no return')
def mode(d,g,mu,p):
    # exact constant-frequency step applied to a normalized complex solution
    w=np.sqrt(p*p+mu*mu*g)
    q=1/np.sqrt(2*w[0]);v=-1j*q*w[0]
    phase=0.
    for dt,k in zip((d[:-1]+d[1:])/160,(w[:-1]+w[1:])*.5):
        angle=k*dt
        phase+=angle
        C,S=np.cos(angle),np.sin(angle)
        q,v=C*q+S*v/k,C*v-S*q*k
    return [phase-24*np.hypot(mu,p),abs(w[-1]*q-1j*v)**2/(2*w[-1])]
out={}
for name in cases:
    a=np.fromfile(name+'20.bin').reshape(-1,181)
    out[name]=[optics(a)-16,*mode(a[:,6],a[:,7],.65,0.),*mode(a[:,6],a[:,7],1.3,.8)]
    print(name,*np.array(out[name]).round(9))
json.dump(out,open('forecast.json','w'),indent=2)
