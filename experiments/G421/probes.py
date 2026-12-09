import math, numpy as np
from functools import lru_cache
from scipy.linalg import expm
from collision import comb,comb_records

OMEGA=.74
GAIN=.29
K=7.
X=np.array([[0.,1.],[1.,0.]],complex)
Y=np.array([[0.,-1j],[1j,0.]],complex)
Z=np.diag([1.,-1.])

def rotate(v,a,t):
    c=math.cos(t);s=math.sin(t);a=np.asarray(a)
    return c*v+s*np.cross(a,v)+(1-c)*a*np.dot(a,v)

def spin(tau,commands,mode):
    # Free x precession on each inertial segment; local impulses occur at boundaries.
    if mode=="forecast":
        v=np.array([0.,0.,1.])
        for i,t in enumerate(tau):
            v=rotate(v,(1.,0.,0.),OMEGA*t)
            if i<len(commands):
                for axis,angle in commands[i]:
                    v=rotate(v,axis,angle)
        return v
    p=np.array([1.,0.],complex)
    for i,t in enumerate(tau):
        p=expm(-.5j*OMEGA*t*X)@p
        if i<len(commands):
            for axis,angle in commands[i]:
                p=expm(-.5j*angle*(axis[0]*X+axis[1]*Y+axis[2]*Z))@p
    return np.array([np.vdot(p,op@p).real for op in (X,Y,Z)])

def loading(j):
    # Held elastic strain witness in a quasi-static test jig; supplied transduction from stored impulse.
    return [p/K for p in j]

def quantities(t,c,mode,stage):
    j=t["j"];tau=t["tau"];legs=t["legs"];strain=loading(j)
    # Held-out B128/B133 predictors can access only integer counterpropagating front
    # crossings plus the actuator record for clock propagation. The independently
    # propagated benchmark continues to use metric proper time.
    metric_tau=sum(tau)
    if stage>=128 and mode=="forecast":
        tau=[math.sqrt(nu*nv)/1024 for nu,nv in comb_records(legs,1/1024)]
    fit=math.atan2(math.sin(GAIN),math.cos(GAIN))  # +x reference receives one unit impulse around z
    angles=[fit*u if mode=="forecast" else GAIN*w for u,w in zip(t["rest_impulse_from_actuator"],j)]
    z=(0.,0.,1.);y=(0.,1.,0.)
    simple=spin(tau,[[(z,q)] for q in angles],mode)
    free=spin(tau,[[],[]],mode)
    # A second material matches the zero-impulse and +unit calibration. Only held loads expose curvature.
    other_angles=[GAIN*q+.17*q*(q-1.) for q in j]
    other=spin(tau,[[(z,q)] for q in other_angles],mode)
    phase=OMEGA*sum(tau)
    out=dict(tau=metric_tau,pulse_interval_used=sum(tau),home=sum(dt for dt,chi in legs),phase=phase,free_y=free[1],
             other_bare_z=other[2],other_bare_gap=max(abs(other-simple)),free_z=free[2],bare_x=simple[0],bare_y=simple[1],bare_z=simple[2],
             phase_error=max(abs(simple-free)),strain1=strain[0],strain2=strain[1],
             fine_comb=comb(legs,1/1024),coarse_comb=comb(legs,1/8),
             radar=t["x2"],turnaround=c[6],exchange1=j[0],exchange2=j[1],
             local_from_actuator=t["rest_impulse_from_actuator"][1],lab_impulse=t["lab_impulse"][1],
             radar_via_pulses=((sum(dt for dt,_ in legs[:2])+t["x2"])-(sum(dt for dt,_ in legs[:2])-t["x2"]))/2,
             balanced_E=max(abs(t["ledger"][0]+t["ledger"][1]),abs(t["ledger"][2]+t["ledger"][3])),
             count_est=comb(legs,1/1024),sum_drifts=t["positions"][-1])
    # Stopped mechanical witness retained on the inspector's bench after the second collision.
    # A holding clamp stores signed force proportional to J2; cap keeps the spring model elastic.
    force=.60*math.tanh(j[1]); length=1+force/K; density=1.12; tension=1.8+force
    echo=2*length/math.sqrt(tension/density)
    out.update(loaded_inferred=echo*math.sqrt(tension/density)/2,length=length,echo=echo,empty_echo_length=echo/(2/math.sqrt(1.8/density)),
               tension=tension,clamp_energy=.5*K*(length-1)**2)
    if stage>=128:
        # Feed-forward with an explicitly separate drive, local sign and finite timing lag.
        for tag,lag in (("instant",0.),("lag",.19),("short",.095)):
            ts=list(tau);cs=[];adjust=[]
            for idx,q in enumerate(angles):
                adjust.append(ts[idx]);cs.append([(z,q)])
                adjust.append(lag);cs.append([(z,-q)])
                ts[idx+1]-=lag
            adjust.append(ts[-1])
            if min(adjust)<0:raise ValueError("lag exceeds inertial dwell")
            state=spin(adjust,cs,mode)
            out.update({tag+"_"+k:float(v) for k,v in zip("xyz",state)})
            out[tag+"_error"]=float(max(abs(state-free)))
        other_instant=spin(tau,[[(z,q),(z,-corr)] for q,corr in zip(other_angles,angles)],mode)
        out["other_instant_z"]=other_instant[2]
        out["other_instant_error"]=float(max(abs(other_instant-free)))
        stress=.27*sum(q*q for q in strain)
        out["controller_energy"]=stress
        # speed and strain as functions of the same hold-force; independent optical baseline c=1.
        out["optical_echo"]=2*length
        out["elastic_work"]=.5*force*(length-1)
        out["linear_work"]=force*(length-1)
        out["optical_length"]=out["optical_echo"]/2
        out["meter_length"]=1+force/K if mode=="forecast" else float(np.linalg.solve([[K]],[K+force])[0])
    if stage>=133:
        # Two independent local stress axes. Both polarities of the hardware steering are indexed.
        for name,seq in (("zy",[(z,1.),(y,1.),(z,-1.),(y,-1.)]),
                         ("yz",[(y,1.),(z,1.),(y,-1.),(z,-1.)])):
            for tag,gain in (("full",1.),("half",.5),("zero",0.)):
                cmds=[[(a,s*q*gain) for a,s in seq] for q in angles]
                state=spin(tau,cmds,mode)
                out.update({name+"_"+tag+"_"+k:float(v) for k,v in zip("xyz",state)})
                out[name+"_"+tag+"_error"]=float(max(abs(state-free)))
        # Same strength read independently by a spring impulse transducer calibrated on one axis.
        out["stress_invariant"]=sum(q*q for q in angles)
        # An independent marked sheet: reversible area-preserving shear actuators.
        # The mechanical response is read from coordinates of two distinct corners.
        for name,axes in (("zy",(0,1,0,1)),("yz",(1,0,1,0))):
            corners=np.eye(2)
            for q in angles:
                for axis,sign in zip(axes,(1.,1.,-1.,-1.)):
                    k=sign*q
                    if mode=="forecast":
                        shear=np.array([[1.,k],[0.,1.]]) if axis==0 else np.array([[1.,0.],[k,1.]])
                        corners=shear@corners
                    elif axis==0:corners[0]+=k*corners[1]
                    else:corners[1]+=k*corners[0]
            out[name+"_span"]=float(np.linalg.norm(corners[:,0]))
            out[name+"_area"]=float(np.linalg.det(corners))
            out[name+"_skew"]=float(corners[0,1]+corners[1,0])
        a,b=angles
        # M(q)=[[1-q^2,-q^3],[q^3,1+q^2+q^4]] follows by multiplying four 2x2 shears.
        # The off-diagonal sum of M(b)M(a) factors into this signed polynomial.
        out["closed_corner"]=-a*a*b*b*(a-b)*(a*b-2.)
        assert abs(out["closed_corner"]-out["zy_skew"])<1e-10
        if mode=="forecast":
            out["zy_skew"]=out["closed_corner"]
        out["span_split"]=out["zy_span"]-out["yz_span"]
        out["spin_split"]=out["zy_full_z"]-out["yz_full_z"]
        out["spin_xy_split"]=max(abs(out["zy_full_"+k]-out["yz_full_"+k]) for k in "xyz")
        out["half_spin_split"]=max(abs(out["zy_half_"+k]-out["yz_half_"+k]) for k in "xyz")
        out["zero"]=0.;out["unit"]=1.;out["linear_half_split"]=out["spin_xy_split"]/2
        out["zero_spin_split"]=max(abs(out["zy_zero_"+k]-out["yz_zero_"+k]) for k in "xyz")
    return {k:float(v) for k,v in out.items()}
