"""Two material surfaces. Only the initial shot and the optional waits are prescribed."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from math import sqrt,log,pi
import csv
a,b,D,m0,M=4.,10.,18.,.95,1.3
def f(R,m):return 1-2*m/R
def s(R,m):return sqrt(f(R,m))
def rest(R,i,j):return R*(s(R,i)-s(R,j))
def equilibrium(R,i,j):return .25*(1/(s(R,i)*s(R,j))-1)
def light(x,y,m):return y-x+2*m*log((y-2*m)/(x-2*m))
def N(x,y,m):return s(x,m)*s(y,M)/s(y,m)
def radar(x,y,m):return 2*s(D,M)*(light(y,D,M)+(light(x,y,m)+x/s(x,m))*s(y,m)/s(y,M))
N0=N(a,b,m0)
A0,B0=rest(a,0,m0),rest(b,m0,M)
limit=.5*A0*s(a,m0)
def writer(fp,names):
    obj=csv.writer(fp,lineterminator='\n');obj.writerow(names.split());return obj
def kick(R,u,v,inner,send,q,m):
    # inner surface has common flat side, outer surface common external side.
    # m is pre-kick annulus mass. d is radial direction of the quantum.
    d=1 if inner==send else -1
    sign=-1 if send else 1
    beta=sqrt(v*v+f(R,m))
    E=q/(beta+d*v)
    h=u*u+2*sign*u*E
    if h<=0:raise ValueError("no timelike remnant")
    w=sqrt(h)
    common=sqrt(v*v+f(R,0 if inner else M))
    z=((u+sign*E)*v+sign*d*E*common)/w
    return w,z,E
class Surface:
    def __init__(self,inner,c,q):
        self.inner=inner;self.c=c;self.q=q;self.m=m0-q
        self.R,self.initial,self.i,self.j=(a,A0,0,self.m) if inner else (b,B0,self.m,M)
        self.U,self.V,self.E=kick(self.R,self.initial,0,inner,inner,q,m0)
        self.w=equilibrium(self.R,self.i,self.j)
    def material(self,R):
        x=R/self.R;c=self.c
        u=self.U*(1+self.w)/(1+c)*x**(-2*c)
        z=self.U*(c-self.w)/(1+c)*x**2
        return u+z,2*(z-c*u)/R
    def rhs(self,t,h):
        R,v=h[:2];u,g=self.material(R);l=(self.j-self.i)/u
        h0=l+u/(2*R)
        acc=h0*(-l*g/u+g/(2*R)-u/(2*R**2))-self.i/R**2
        return [v,acc,sqrt(v*v+f(R,self.m))/f(R,self.m),
                sqrt(1+v*v) if self.inner else sqrt(v*v+f(R,M))/f(R,M)]
    def solve(self,fine=True):
        def turn(t,h):return h[1]
        turn.terminal=True
        def guard(t,h):return h[0]-2*max(self.i,self.j)-.01
        guard.terminal=True
        opts=dict(method='DOP853' if fine else 'RK45',dense_output=True,rtol=2.e-12 if fine else 2e-10,atol=1.e-14 if fine else 5e-13,max_step=.08 if fine else .17)
        def run(y,events):
            events.terminal=True
            sol=solve_ivp(self.rhs,[0,200],y,events=[events,guard],**opts)
            if not sol.success or not len(sol.t_events[0]):raise ValueError('missing turn or approach to horizon')
            return sol
        self.out=run([self.R,self.V,0,0],turn)
        self.r,self.v,self.t,self.ext=self.out.y[:,-1]
        self.ratio=equilibrium(self.r,self.i,self.j)
        self.factor=s(self.r,self.m) if self.inner else s(self.r,self.m)/s(self.r,M)
        # Let the equation of motion pass through the zero of v without flipping v.
        self.back=run(self.out.y[:,-1],lambda t,h:h[0]-self.R)
        self.last=self.back.y[:,-1]
        self.grid=[]
        for leg,sol in enumerate([self.out,self.back]):
            t=np.linspace(0,sol.t[-1],513)
            r,v,x,y=sol.sol(t);u,g=self.material(r)
            w=-r*g/(2*u)
            left=np.sqrt(v*v+f(r,self.i));right=np.sqrt(v*v+f(r,self.j))
            err=left-right-u/r
            self.grid.append(np.column_stack([leg+0*t,t,r,v,x,y,u,w,err]))
        data=np.vstack(self.grid)
        self.dec=max(max(abs(data[:,7])),abs(self.ratio))
        self.error=max(abs(data[:,8]))
        self.work=quad(lambda R:self.material(R)[1],self.R,self.r)[0]
        self.firstlaw=abs(self.work+self.U-self.material(self.r)[0])
        # Store and pulse are in opposite roles on the second passage.
        u,z,E=kick(self.R,self.U,self.last[1],self.inner,not self.inner,self.q,self.m)
        self.reset=max(abs(u-self.initial),abs(z),abs(self.last[0]-self.R),abs(E-self.E*self.initial/self.U))
        self.raw=abs(E-self.E)
        return self
    def receive(self,late):
        # A time shifted null front u_in=t+r*(r) intersects a continued material trajectory.
        # At an off-design hit the state stays in the excited store, no cost-free reset.
        def state(t):
            if t<=0:return self.back.sol(self.back.t[-1]+t)
            return solve_ivp(self.rhs,[0,t],self.last,method='DOP853',rtol=1.e-12,atol=1.e-14).y[:,-1]
        def diff(t):
            R,v,T,Y=state(t)
            return T-self.last[2]+light(self.R,R,self.m)-late
        root=brentq(diff,-.02,.02,xtol=1e-14)
        R,v,T,Y=state(root)
        u,z,E=kick(R,self.material(R)[0],v,True,False,self.q,self.m)
        return root,R-self.R,z,u-self.initial,E,abs(u*sqrt(1+z*z)-u*u/(2*R)-m0)
def insert(x,y,m,e):
    # Finite test energy stored on an auxiliary shell at R=2.
    mass=e-e*e/4
    for R,u in [(x,rest(x,0,m)),(y,rest(y,m,M))]:
        mass+=u*s(R,mass)-u*u/(2*R)
    return mass
def cycle(q,c1,c2,fine=True):
    i=Surface(True,c1,q).solve(fine);o=Surface(False,c2,q).solve(fine)
    L=light(a,b,i.m);L0=light(a,b,m0)
    delta=i.last[2]-o.last[2]-2*L
    wi,wo=max(0.,-delta),max(0.,delta)
    def clocks(hold):
        ann=hold/o.factor
        C=i.last[3]+i.factor*(wi+ann)
        T=o.last[3]+o.factor*(wo+ann)+2*L0*s(b,m0)/s(b,M)
        return C,T
    C,T=clocks(0)
    lapse=N(i.r,o.r,i.m)
    delayed=clocks(100.)
    err=abs((delayed[0]-C)/(delayed[1]-T)-lapse)
    diff=(i.last[2]+wi)-(o.last[2]+wo+2*L)
    return i,o,delta,wi,wo,C,T,lapse,max(abs(diff),err,i.error,o.error,i.reset,o.reset,i.firstlaw,o.firstlaw)
def main():
    import contextlib
    with contextlib.ExitStack() as stack:
        def table(name,labels):return writer(stack.enter_context(open(name+'.csv','w')),'id q '+labels)
        summary=table('cycles','ci co status inner outer radial_speed_i radial_speed_o stress_i stress_o mismatch wait_i wait_o C T offset N deltaN radar deltaRadar emitted received work_i work_o closure refine raw_i raw_o')
        events=table('histories','shell leg proper R v annulus other mu pressure_ratio jump_error')
        miss=table('miss','shift dproper dR v du E budget')
        hold=table('clocks','e motion fixed finite phase0 tpi')
        print('single launch upper bound',limit,'C/D initial',N0/s(D,M),'radar',radar(a,b,m0))
        print('null',N(a,b,m0)-N0,radar(a,b,m0)-radar(a,b,.95))
        print('LAW106 fixed q=.45 mixed',insert(4,10,.50,.02)-insert(4,10,.95,.02))
        for k,(ci,co) in enumerate([(.45,.55),(.25,.8),(.8,.25)]):
            for j,q in enumerate([.02,.05,.10,.15,.20,.30,.45]):
                ix=k*7+j
                try:
                    i,o,delta,wi,wo,C,T,n,err=cycle(q,ci,co)
                    alt=cycle(q,ci,co,False)
                except ValueError as exc:
                    summary.writerow([ix,q,ci,co,str(exc)]+['']*22)
                    print(ix,q,exc);continue
                refine=max(abs(alt[0].r-i.r),abs(alt[1].r-o.r),abs(alt[2]-delta),abs(alt[5]-C),abs(alt[6]-T))
                status='ok' if max(i.dec,o.dec)<=1 else 'stress'
                if min(i.r,a)<=2 or max(o.r,b)>=D:status='probe crossing'
                if max(i.r,a)>=min(o.r,b):status='shell crossing'
                rr=radar(i.r,o.r,i.m);offset=C-N0*T
                print(ix,q,status,'R',i.r,o.r,'DEC',i.dec,o.dec,'slip',delta,'phase time',offset,'dN',n-N0,'radar change',rr-radar(a,b,m0),'reset',err,refine)
                summary.writerow([ix,q,ci,co,status,i.r,o.r,i.V,o.V,i.dec,o.dec,delta,wi,wo,C,T,offset,n,n-N0,rr,rr-radar(a,b,m0),i.E,o.E,i.work,o.work,err,refine,i.raw,o.raw])
                for h,z in enumerate([i,o]):
                    for rows in z.grid:
                        for row in rows[::8]:events.writerow([ix,q,h,*row])
                for shift in [-.001,.001]:miss.writerow([ix,q,shift,*i.receive(shift)])
                if status!="ok":continue
                for e in [.02,.034]:
                    hold.writerow([ix,q,e,e*(n-N0),e*(N(a,b,i.m)-N0),insert(i.r,o.r,i.m,e)-insert(a,b,m0,e),e*offset,pi/abs(e*(n-N0))])
if __name__=='__main__':main()
