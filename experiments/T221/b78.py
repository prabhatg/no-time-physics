from common import *
from scipy.linalg import expm
RULES=[('paid','free_detector'),('two_marks','fast_only'),('coherent_meter','erase_store'),('paid','assume_capture'),('paid','free_detector')]
def read(c,B,rule):
    t,p,cap,rem=flight(c,rule=='observe')
    ready=cap and (B>=.07 or rule=='free_detector')
    debit=.07 if ready else 0.
    bank=B-debit
    marks=[]
    for k in (1.2,.23):
        if bank>=.012-1e-12 and cap:
            marks.append((k,math.floor(256*math.exp(-k*t))));bank-=.012
    return t,cap,ready,debit,marks,max(0,B-bank)
def bench(theta,order,record,observe):
    # Left reference phase versus work-exchange order. Right guide is
    # unphased. Mix store and right with a pi/2 readout phase.
    phi=.83*CHI
    if observe:
        psi=np.array([1.,1.,0.],complex)/math.sqrt(2)
        M=np.zeros((3,3));M[2,0]=theta;M[0,2]=-theta
        U=expm(M);P=np.diag([np.exp(1j*phi),1,1])
        psi=(U@P if order==0 else P@U)@psi
        rho=np.outer(psi,psi.conj())
        if record:rho[2,:2]=0;rho[:2,2]=0
        mode=np.array([0,1,-1j])/math.sqrt(2)
        return float(np.vdot(mode,rho@mode).real)
    s=math.sin(theta)/math.sqrt(2)
    # |right+i store|²/2 
    return (.5+s*s)/2-(0 if record or order else math.sin(theta)*math.sin(phi)/2)
def run(i,rule):
    for c,B,order,dephase in product([(L,.09,g,bank) for L,g,bank in product((.67,2.04),(.38,.69),(.055,.19))],(.037,.095,.13),(0,1),(0,1)):
        t,cap,ready,debit,marks,spent=read(c,B,rule);theta=.72
        pc=bench(theta,order,dephase or rule=='erase_store',rule=='observe') if ready else 0.
        # Reliability of a stable classical bit: P(write|bright)=0.86;
        # P(write|dark)=0.018. The unread branch defaults to no record.
        if rule=='observe' and ready:
            # Column-stochastic detector operation on the bright/dark distribution.
            m=np.array([[.982,.14],[.018,.86]])@np.array([1-pc,pc])
            retention=np.array([[.997,.012],[.003,.988]])
            second=retention@retention@m
            click=second[1];both=m[1]*(retention@retention)[1,1]
        elif ready:
            written=.018+.842*pc;eq=.003/(.003+.012)
            click=eq+(written-eq)*(.985**2)
            both=written*(eq+(1-eq)*.985**2)
        else:click=both=0.
        a=angles(t)
        if i==1 and rule!='observe':
            lo,hi=0.,H
            for k,b in marks:
                if rule=='fast_only' and k<1:continue
                lo=max(lo,-math.log((b+1)/256)/k)
                if b:hi=min(hi,-math.log(b/256)/k)
            a=(angles(lo)+angles(hi))/2
        if i==1 and rule=='observe':
            a=advance(lambda z,_:[.73+.22*(1-math.exp(-1.2*z)),.51-.16*(1-math.exp(-1.2*z))],t,[0.,0.])
        vals=[{'ready':ready,'second_read_one':click,'both_reads_one':both},{'rotor_rad':a[0],'doublet_rad':a[1]},
              {'durable_click':click},{'independent_mark':c[0]+math.exp(-.23*(min(t,2*c[0]/(1-c[1])) if rule=='assume_capture' else t))},
              {'readout_work':spent if rule!='free_detector' else 0.,'missed_contact':1-cap}][i]
        yield from yield_values(name(*c,B,order,dephase),vals)
