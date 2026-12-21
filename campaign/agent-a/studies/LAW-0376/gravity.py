"""Equilibrium test of the total mechanical response. Python + Arb, SciPy check."""
from flint import arb as R, ctx
import numpy as np
from scipy.linalg import expm
ctx.prec=220
pi=R.pi()
G,m,M,f,T,kB,e,kC=map(R,['6.67430e-11','.0000907','.0001838','.00359','300','1.380649e-23','1.602176634e-19','8.98755179e9'])
w=2*pi*f
k=M*w*w
s=(kB*T/k).sqrt()
F=10*k*s
u2=(R('1e-9')/s)**2
year=R('31557600')
def out(l,*xs):print(l, *[R(x).str(10) for x in xs])
out('k, s, F, step per s',k,s,F,F/k)
out('unshielded opposite charges in e, 1 percent budget',(G*m*m/kC).sqrt()/e,(G*m*m/kC).sqrt()/(10*e))
def raw(a,b,x):
    y=(a-b*b/4).sqrt()
    return (-b*x/2).exp()*( (y*x).cos()+b/(2*y)*(y*x).sin() )/a
def direct(g,b,x):
    z=np.zeros((5,5))
    z[:2,2:4]=np.eye(2)
    z[2:4,:2]=-np.array([[1-g,g],[g,1-g]])
    z[2:4,2:4]=-b*np.eye(2)
    z[2,4]=1
    return expm(x*z)[1,4]
for gap in ['2.6','3.4','5.0']:
    r=R(gap)/1000
    C=2*G*m*m/r**3
    g=C/k
    a=1-2*g
    assert a>0
    V=(1+1/a)/2
    c=(1-1/a)/2
    out('gap mm, C N/m, static ratio, Pearson, quadratic split s^-2, f split Hz',R(gap),C,c,c/V,2*C/M,f*(1-a.sqrt()))
    out('rms m, static target m, independent equal-time N5, quench energy J',s*V.sqrt(),F*c/k,25*((V+u2)**2+c*c)/(c*c),F**2*V/(2*k))
    # A single passive shield mode with unit stiffness. Opposite signed transfer.
    h=(C*R(1)).sqrt()
    out('shield mimic h N/m and fraction of k',h,h/k)
    for Q in [R('4.9'),R(1000)]:
        b=1/Q
        gamma=b*w
        x=(int(float(2*Q/pi))+R('.5'))*pi
        t=x/w
        P=raw(1,b,x)
        D=raw(a,b,x)
        A=(P+D)/2
        L=(P-D)/2
        H=c-L
        response=F/k*H
        alt=direct(float(g),float(b),float(x))
        assert abs(float(H)-alt)<1e-8
        assert abs(direct(0.,float(b),float(x)))<1e-10
        # Gaussian observations with stationary nonoverlap blocks.
        dead=R(15)
        B=t+2*dead/gamma
        decay=(-dead).exp()
        env=(a/(a-b*b/4)).sqrt()
        y=V*env
        inflate=8*y*y*decay**2/(1-decay**2)
        varstatic=(V+u2)**2+c*c+inflate
        varlag=(V+u2)*2*(V-A+u2)+H*H+inflate
        vardrive=(V+u2+2*y*decay/(1-decay))/100
        leak=2*y*decay/(1-decay)
        Nlag=25*varlag/(H*H)
        Ndrive=25*vardrive/(H*H)
        # Fisher benchmark: perfect state path, fitted unknown common stiffness.
        Tf=25*2*gamma*w*w*(1+a)/(2*C/M)**2
        z=5*(year/Tf).sqrt()
        out('Q, t s, B s, passive ratio, driven displacement m, gain over static',Q,t,B,H,response,abs(H/c))
        out('N5 lag, drive, years lag, drive, static, bias/absH',Nlag,Ndrive,Nlag*B/year,Ndrive*B/year,25*varstatic*B/(year*c*c),leak/abs(H))
        out('ideal Fisher years for 5, one yr ideal z, sample thermal peak ASD m/sqrtHz',Tf/year,z,(4*kB*T/(M*gamma*w*w)).sqrt())
        if gap=='2.6':
            assert (z>5)==(Q==1000)
            if Q==1000:assert abs(H)>abs(c)*10
        # Rescale temperatures and physical stiffness jointly by factor 2.
        assert (F/2*c/k).overlaps(F*c/(2*k))

# Exploratory: exact Wick variance for overlapping lag estimates.
def overlap(steps,years):
    dt=t/steps
    N=int(float(years*year/dt))-steps
    assert (N+steps)*dt<=year*years and (N+steps+1)*dt>=year*years
    end=min(200*steps,N-1)
    A=[];L=[]
    for i in range(end+steps+1):
        P=raw(1,b,x*i/steps)
        D=raw(a,b,x*i/steps)
        A.append((P+D)/2+(u2 if i==0 else 0))
        L.append((P-D)/2)
    W=R(0)
    for i in range(end+1):
        j=abs(i-steps);l=i+steps
        cov=A[i]*(2*A[i]-A[l]-A[j])+(L[i]-L[l])*(L[i]-L[j])
        if i==0:assert cov.overlaps((V+u2)*2*(V+u2-(raw(1,b,x)+raw(a,b,x))/2)+H*H)
        W+=cov*(N-i)*(2 if i else 1)
    tail=16*y*y*(-gamma*dt*(end+1-steps)).exp()/(N*(1-(-gamma*dt).exp()))
    sd=(W/N**2+R(0,tail.upper())).sqrt()
    out('years, steps per t, N, sd, z',years,steps,N,sd,abs(H)/sd)
    return sd
print('exploratory overlapping records at 2.6 mm')
C=2*G*m*m/R('.0026')**3
g=C/k
a=1-2*g
V=(1+1/a)/2
c=(1-1/a)/2
for Q in [R('4.9'),R(1000)]:
    b=1/Q
    gamma=b*w
    x=(int(float(2*Q/pi))+R('.5'))*pi
    t=x/w
    H=c-(raw(1,b,x)-raw(a,b,x))/2
    y=V*(a/(a-b*b/4)).sqrt()
    out('Q, lag',Q,t)
    for steps in (4,8,16):overlap(steps,1)
    sd3=overlap(16,3)
# Last case, Q=1000, with an independent series of 16 step records
dead=R(15)
extra=2*y*(-dead).exp()/(1-(-dead).exp())
sd_joint=(sd3**2+(V+u2+extra)/1600).sqrt()
out('ideal joint z and lower incl mean bias bound',abs(H)/sd_joint,(abs(H)-extra)/sd_joint)
