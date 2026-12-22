"""SM running through two loops. EH one-loop critical surface above K.
Buttazzo et al. 1307.3536 App B. Q=200 GeV coupled inverse match.
"""
from weak import weak
import numpy as np
h=1/(16*np.pi**2)

def sm(a,two):
    # GUT x, w and z are gauge squares, t and b are Yukawa squares.
    x,w,z,t,b,l=a
    X,W,Z=4.1*x,-19/6*w,-7*z
    T=4.5*t+1.5*b-8*z-2.25*w-17/20*x
    B=4.5*b+1.5*t-8*z-2.25*w-x/4
    L=l*(12*l+6*(t+b)-4.5*w-.9*x)-3*(t*t+b*b)+9/16*w*w+27/400*x*x+9/40*w*x
    if two:
        X=X+h*x*(199/50*x+27/10*w+44/5*z-17/10*t-b/2)
        W=W+h*w*(.9*x+35/6*w+12*z-1.5*(t+b))
        Z=Z+h*z*(1.1*x+4.5*w-26*z-2*(t+b))
        S=6*l*l-108*z*z-23/4*w*w+9*z*w
        T=T+h*(S+1187/600*x*x+19/15*z*x-9/20*w*x+
            t*(-12*t-11/4*b-12*l+36*z+225/16*w+393/80*x)+
            b*(-b/4+4*z+99/16*w+7/80*x))
        B=B+h*(S-127/600*x*x+31/15*z*x-27/20*w*x+
            b*(-12*b-11/4*t-12*l+36*z+225/16*w+237/80*x)+
            t*(-t/4+4*z+99/16*w+91/80*x))
        L=L+h*(l*l*(-156*l-72*(t+b)+54*w+54/5*x)
          +l*t*(-1.5*t-21*b+40*z+45/4*w+17/4*x)
          +l*b*(-1.5*b+40*z+45/4*w+5/4*x)
          +l*(-73/16*w*w+1887/400*x*x+117/40*w*x)
          +t*t*(15*t-3*b-16*z-4/5*x)+t*(-9/8*w*w-171/200*x*x+63/20*w*x)
          +b*b*(15*b-3*t-16*z+2/5*x)+b*(-9/8*w*w+9/40*x*x+27/20*w*x)
          +305/32*w**3-3411/4000*x**3-289/160*w*w*x-1677/800*w*x*x)
    return 2*h*np.array([x*X,w*W,z*Z,t*T,b*B,L])

def rk(y,step,n,start,f):
    for i in range(n):
        u=start+i*step
        a=f(y,u)
        b=f(y+a*(step/2),u+step/2)
        c=f(y+b*(step/2),u+step/2)
        d=f(y+c*step,u+step)
        y=y+(a+2*(b+c)+d)*(step/6)
    return y

def solve(data,two=True,fine=1,tangent=False):
    k=10.**(19+data[:,4])
    alpha=.118+.0009*data[:,2]
    bottom=4.183+.007/1.645*data[:,3]
    def wire(m):
        if tangent:
            a=np.array(weak(m*0+172.5,alpha,bottom))
            d=np.array(weak(m*0+173.5,alpha,bottom))-np.array(weak(m*0+171.5,alpha,bottom))
            return a+d*((m-172.5)/2)
        return weak(m,alpha,bottom)
    def residual(m,B):
        y,w,z,t,b,l=wire(m)
        a=np.array([5/3*y*y,w*w,z*z,t*t,b*b,l])
        n=100*fine
        x,w,z,t,b,l=rk(a,np.log(k/200)/n,n,0,lambda y,_:sm(y,two))
        X=.6*x
        fg=41/6*h*X
        F=6*B+X/12
        def uv(a,s):
            j=20*np.exp(s)
            e=np.exp(-2*fg*(j-20))
            gauge=e*(2.25/(1/w+19/6*h/fg*(1-e))+8/(1/z+7*h/fg*(1-e)))
            T,U=np.exp(2*a)
            return h*j*np.array([4.5*T+1.5*U-17*X/12-gauge-F,
                                 4.5*U+1.5*T-5*X/12-gauge-F])
        start=np.log(1+(1400 if fine==1 else 1800)/20)
        p=rk(.5*np.log([B+X/3,B]),-start/(160*fine),160*fine,start,uv)
        return .5*np.log([t,b])-p,fg,h*F,l
    m=np.full(len(k),178.)
    B=np.full(len(k),1.1e-5)
    for i in range(10):
        (r,d),fg,fy,l=residual(m,B)
        err=max(abs(r).max(),abs(d).max())
        if err<1e-9:break
        if i==0:
            slope=(residual(m+.1,B)[0][0]-r)/.1
        else:
            active=abs(m-last)>1e-6
            slope[active]=(r[active]-old[active])/(m[active]-last[active])
        last,old=m,r
        m=m-r/slope
        B=B*np.exp(2*d)
    assert err<1e-9 and np.min(B)>0 and np.isfinite(m).all()
    return m,fg,fy,l

if __name__=='__main__':
    a=np.load('locked.npz')
    d=a['d']
    central=np.zeros((1,11))
    def report(tag,x):
        print(tag,'%.6f %.6f %.6f'%tuple(np.quantile(x,[.025,.5,.975])))
    for two in (False,True):
        p=solve(central,two)[0][0]
        f=solve(central,two,2)[0][0]
        print('SMDR','two' if two else 'one','loop RG central fine shift vs 0401 partial',
              '%.7f %.7f %+.6f %+.6f'%(p,f,p-177.8980677,p-183.499532))
        assert abs(p-f)<.0001
    m,g,y,l=solve(d)
    print('draws',len(m),'failed 0, log mismatch below 1e-9')
    report('EW match and two-loop running, input and K only',m)
    print('range %.4f %.4f'%(m.min(),m.max()))
    print('median minus frozen %.6f'%(np.median(m)-np.median(a['c'][:,0])))
    report('paired displacement vs frozen noisy',m-a['c'][:,0])
    report('fg',g)
    report('fy',y)
    report('lambda at K',l)
    # Spread diagnostic only, identical trial-mass central Taylor expansion
    report('tangent shift first 256',solve(d[:256],tangent=True)[0]-m[:256])
    print('max abs refinement first 64 %.7f'%abs(solve(d[:64],fine=2)[0]-m[:64]).max())
