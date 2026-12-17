import numpy as np
def run(n,delta,v=.5,X=52):
    g=1/np.sqrt(1-v*v)
    x=(np.arange(-X*n,X*n)+.5)/n
    dx=1/n
    def S(t):return np.where(t<0,0.,1.)-.5*np.sign(t)*np.exp(-abs(t))+.5*(t==0)
    a=g*(x+10);b=g*(x-10)
    q=-S(a)+S(b)
    u=.5*g*v*(np.exp(-abs(a))+np.exp(-abs(b)))
    dt=dx/2
    steps=round(10/v/dt)
    outside=np.cos(delta)
    dist=n*abs(x)
    def fr(t):return np.clip(-n*v*t-dist+.5,0.,1.)
    def acc(t):
        I=fr(t)
        lap=(np.roll(q,1)-2*q+np.roll(q,-1))*n**2
        if delta==0:return lap-q-I
        return lap-(outside*I*np.sin(delta*(q+1))+(1-I)*np.sin(delta*q))/delta
    u+=.5*dt*acc(-steps*dt)
    for j in range(1,steps+1):
        q+=dt*u
        u+=dt*(.5 if j==steps else 1)*acc((j-steps)*dt)
    a0=dx*(u@u+q@q+n**2*np.sum((q-np.roll(q,1))**2))
    a1=a0+dx*(np.sum((2*np.sin(delta*q/2)/delta)**2-q*q) if delta else 0.)
    k=2*np.pi*np.fft.fftfreq(len(q))
    w=np.sqrt(1+4*n**2*np.sin(.5*k)**2)
    spec=(abs(np.fft.fft(u))**2/w+w*abs(np.fft.fft(q))**2)
    y=dx*spec.sum()/len(q)
    print(n,delta,*['%.12g'%x for x in [a1,a1/(g*v**2)-1,y/a0,max(abs(q)),max(abs(u))]])
print('n delta contactEnergy2 relativeEnergyError linearRestFraction maxQ maxU')
for n in [10,20,40,80,160]:
    for d in [0.,.005]:run(n,d)
