"""Independent post-score single-mode check of the B157 reference values, with no detector trials added."""
import cmath
import math


def read(theta, velocity, leg_steps):
    def mode(q):
        right,left=cmath.exp(-1j*q),cmath.exp(1j*q)
        co,si=math.cos(theta),-1j*math.sin(theta)
        a,b,d=right*co,right*si,left*co
        trace=(a+d).real
        eigen=(trace-1j*math.sqrt(4-trace*trace))/2
        s=(b,eigen-a)
        norm=math.hypot(abs(s[0]),abs(s[1]))
        s=tuple(p/norm for p in s)
        coin=(co*s[0]+si*s[1],si*s[0]+co*s[1])
        return s,abs(coin[0])**2-abs(coin[1])**2
    lo,hi=0.,math.pi/2
    for _ in range(70):
        middle=(lo+hi)/2
        if mode(middle)[1]<velocity:lo=middle
        else:hi=middle
    q=(lo+hi)/2;state,_=mode(q);advance=0
    for sign in (1,-1):
        if sign==-1:state=state[::-1]
        phi=sign*q; r,l=cmath.exp(-1j*phi),cmath.exp(1j*phi)
        co,si=math.cos(theta),-1j*math.sin(theta)
        for j in range(leg_steps):
            new=(r*(co*state[0]+si*state[1]),l*(si*state[0]+co*state[1]))
            overlap=sum(p.conjugate()*z for p,z in zip(state,new))
            # Motion of the local phase reference over the signed net leg displacement.
            advance+=-cmath.phase(overlap)-phi*(sign*velocity)
            state=new
    return advance/(2*leg_steps*theta)


def ideal_rates(scale):
    return [read(scale*rest,.6,round(40/scale)) for rest in (.25,.8)]
