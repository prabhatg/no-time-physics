"""A pressure-continuous interface between two elastic compressibilities."""
from probe import *
from scipy.optimize import root
def law(R,U,c,w,r):
    pos=U*(1+w)*(R/r)**(2*c)/(1+c)
    neg=U*(c-w)*(r/R)**2/(1+c)
    return pos+neg,(c*pos-neg)/(pos+neg)
def transition(P,z,hard):
    r,u,c,w,mi,mo,v=P
    y,j=law(r,u,c,w,z)
    return (z,y,hard,j,mi,mo,v)
def speed(P,r):
    R,u,c,w,mi,mo,v=P
    mu=law(R,u,c,w,r)[0]
    return ((mo-mi)/mu+mu/(2*r))**2-1+2*mi/r
def duration(P,z,hard):
    Q=transition(P,z,hard)
    if min(speed(P,np.linspace(z,a,180)))<=0:raise ValueError('early turn')
    candidates=np.linspace(z,2.00001,180)
    ix=np.flatnonzero(speed(Q,candidates)<0)
    if not len(ix):raise ValueError('inner collision')
    j=ix[0]
    r=brentq(lambda x:speed(Q,x),candidates[j],candidates[j-1],xtol=1e-14)
    def integral(p,x,y):
        radii=x+(y-x)*((nodes+1)/2)**2
        uu=speed(p,radii);F=f(radii,p[5])
        if min(uu)<=0:raise ValueError('unresolved')
        return (y-x)*np.dot(weights,(nodes+1)*np.sqrt(1+uu/F)/np.sqrt(F*uu))
    return integral(Q,r,z)+integral(P,z,a)
def trial(e,co=.8):
    _,_,m,_,I,O=init(e,.2,co)
    return I,time(O,m)+2*light(a,b,m)
def mismatch(t,low,z,hard):
    P,target=t
    return duration((*P[:2],low,*P[3:]),z,hard)-target
def explore():
    samples=[]
    for co in [.8,1.,.5]:
        t0,t1=trial(0,co),trial(.02,co)
        for hard in [1.,.6,.35]:
            for low in np.linspace(.01,.25,32):
                vals=[]
                for z in np.linspace(2.12,3.96,81):
                    try:y=mismatch(t0,low,z,hard)
                    except ValueError:continue
                    if vals and vals[-1][1]*y<0:
                        try:
                            pos=brentq(lambda r:mismatch(t0,low,r,hard),vals[-1][0],z,xtol=2e-10)
                            g=mismatch(t1,low,pos,hard)
                            samples.append([co,hard,low,pos,g])
                        except ValueError:pass
                    vals.append((z,y))
            group=[r for r in samples if r[:2]==[co,hard]]
            if group:print(co,hard,len(group),min(group,key=lambda x:x[-1]),max(group,key=lambda x:x[-1]),flush=True)
    np.savetxt('design-search.csv',samples,delimiter=',',header='outer,high,low,radius,second_slip',comments='')
if __name__=='__main__':explore()
