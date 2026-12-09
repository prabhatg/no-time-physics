"""Local linear differential detector in two pieces of an external tidal drive."""
import math
from integrals import rk,simpson

def read(key,c,mode,n):
    w=c['w'];L=.21;delta=3e-6 if mode=='rival' else 0.
    def trial(pieces):
        x,v=.006,0.;aging=0.
        for g,K,h in pieces:
            W=math.sqrt(w*w-K);Q=(K*L+delta*g)/(W*W)
            if mode=='measured':
                x,v,aging=rk(lambda t,s:[s[1],-(w*w-K)*s[0]+K*L+delta*g,-.5*(K*(L+s[0])**2+s[1]**2)],0,h,[x,v,aging],n)
            else:
                def state(t):
                    return Q+(x-Q)*math.cos(W*t)+v*math.sin(W*t)/W,-(x-Q)*W*math.sin(W*t)+v*math.cos(W*t)
                def shift(t):
                    z,u=state(t);return -.5*(K*(L+z)**2+u*u)
                aging+=simpson(shift,0,h,40)
                x,v=state(h)
        return x,v,aging
    pieces=c['pulses'];base=[(0,0,h) for g,K,h in pieces]
    x,v,age=trial(pieces)
    x0,v0,age0=trial(base)
    if key=='age':return age-age0,dict(age_correction=age,flat=age0)
    if key=='peak':
        # After the gate the drive ceases: time to next positive peak of the displacement.
        def nextpeak(x,v):return (math.atan2(v/w,x)%(2*math.pi))/w
        return nextpeak(x,v)-nextpeak(x0,v0),dict(position=x,velocity=v)
    if key=='flip':
        xm,_,_=trial([(-g,K,h) for g,K,h in pieces])
        return (x-xm)/2,dict(positive_drive_span=L+x,reversed_drive_span=L+xm)
    def work(x,v):return .5*(v*v+w*w*x*x)
    xx,vv,_=trial(list(reversed(pieces)))
    return work(x,v)-work(xx,vv),dict(forward_stored=work(x,v),reverse_stored=work(xx,vv))
