from common import *
from scipy.integrate import quad
RULES=[('infall','final_static')]*5
# An ingoing null shell at advanced time v_shell. Match areal radius across the
# shell. At fixed radius the stationary observer's lapse changes across it.
def run(i,rule):
    for mass,gain,arrival,r in product((.32,),(.0,.43),(1.8,5.2),(4.2,5.6)):
        R=r+1.8;late=mass+gain
        before=late if rule=='final_static' else mass
        obs=rule=='observe'
        def tau(radius,start,end):
            def lapse(v):
                return math.sqrt(1-2*(before if v<arrival else late)/radius)
            if obs:return quad(lapse,start,end,points=[arrival] if start<arrival<end else [])[0]
            early=max(0.,min(arrival,end)-start)
            return early*math.sqrt(1-2*before/radius)+(end-start-early)*math.sqrt(1-2*late/radius)
        def echo(start):
            # Outgoing ray: dr/dv = (1-2m/r)/2. The ingoing return has constant v.
            def travel(a,b,m):return 2*((b-a)+2*m*math.log((b-2*m)/(a-2*m)))
            v=start;pos=r
            for stop,mass_i in [(arrival,before),(100.,late)]:
                if v>=stop:continue
                if obs:
                    def hit(t,y):return y[0]-R
                    hit.terminal=True
                    sol=solve_ivp(lambda _,y:[(1-2*mass_i/y[0])/2],(v,stop),[pos],events=hit,rtol=1e-11,atol=1e-12)
                    if sol.t_events[0].size:return sol.t_events[0][0]
                    pos=sol.y[0,-1]
                else:
                    d=travel(pos,R,mass_i)
                    if v+d<=stop:return v+d
                    a=pos;pos=brentq(lambda b:travel(a,b,mass_i)-(stop-v),a,R)
                v=stop
            raise RuntimeError('return missed')
        end=echo(.3);next_end=echo(.4)
        # Source transfer and angular sectional curvature before the shell.
        result=[{'inner_minus_flat':tau(r,0,6)-6,'outer_minus_flat':tau(R,0,6)-6},
                {'successive_echo_ratio':tau(r,end,next_end)/tau(r,.3,.4)},
                {'radar_minus_flat':tau(r,.3,end)/2-(R-r)},
                {'enclosed_energy_gain':late-before},
                {'angular_curvature_scaled':(2*before/r**3)*r*r}][i]
        for key,val in result.items():yield name(mass,gain,arrival,r),key,val,.01
