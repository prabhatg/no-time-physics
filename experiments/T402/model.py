"""Registered active feedback experiment on two-body recoil in dimensionless units."""
import math
import numpy as np

WIDTH = .16
WEIGHT = .64
ANALYZER = .59


def line_center(parent, daughter, mass):
    return math.sqrt((parent**2 - (daughter+mass)**2)*(parent**2 - (daughter-mass)**2))/(2*parent)


def reduced(eid, case, rival=False):
    # An unconditioned probability difference for two analyzer phases: base minus base+pi.
    p1,p2=[line_center(case["M"],case["R"],case[key]) for key in ["m1","m2"]]
    gap=(p1-p2)/WIDTH
    gain_in,gain_out=case["source_shear"],case["feedback_gain"]
    offset,noise,phase=case["offset_in_widths"],case["meter_noise_in_widths"],case["phase"]
    overlap=math.exp(-gap**2/8)
    if rival:
        # Open-loop rival replaces each returning momentum record with its *actual ensemble mean*.
        mean_from_mid=(WEIGHT-.5)*gap
        transfer=math.exp(-gain_in**2/2)*math.cos(phase - gain_out*(mean_from_mid-offset))
    else:
        transfer=math.exp(-((gain_in-gain_out)**2+(gain_out*noise)**2)/2)*math.cos(phase+gain_out*offset)
    return 4*math.sqrt(WEIGHT*(1-WEIGHT))*math.sin(ANALYZER)*math.cos(ANALYZER)*overlap*transfer


def records(eid, case, fineness):
    # Solve the branch momenta without the invariant two-body expression.
    def root(m):
        lo,hi=0,case["M"]
        for _ in range(65):
            mid=(lo+hi)/2
            if math.hypot(mid,m)+math.hypot(mid,case["R"]) > case["M"]:
                hi=mid
            else:
                lo=mid
        return (hi+lo)/2
    x,y=root(case["m1"]),root(case["m2"])
    mid=(x+y)/2
    q=np.linspace(min(x,y)-10*WIDTH,max(x,y)+10*WIDTH,fineness+1)
    def packet(p):
        return np.exp(-((q-p)/WIDTH)**2/4)/(2*math.pi*WIDTH**2)**.25
    stat1=math.sqrt(WEIGHT)*math.cos(ANALYZER)*packet(x)
    stat2=math.sqrt(1-WEIGHT)*math.sin(ANALYZER)*packet(y)
    # Explicit physical read -> phase kick -> analyzer. Noise integration is independent
    # of the analytical characteristic function used by the forecaster.
    nodes,weights=np.polynomial.hermite.hermgauss(24 if fineness>1024 else 10)
    incoming=case["source_shear"]*(q-mid)/WIDTH
    result=[]
    for phi in (case["phase"],case["phase"]+math.pi):
        density=np.zeros_like(q)
        for node,weight in zip(nodes,weights,strict=True):
            reported=(q-mid)/WIDTH-case["offset_in_widths"]+math.sqrt(2)*node*case["meter_noise_in_widths"]
            local_phase=phi+incoming-case["feedback_gain"]*reported
            density+=weight/math.sqrt(math.pi)*abs(stat1+np.exp(1j*local_phase)*stat2)**2
        probability=float(np.trapezoid(density,q))
        result.append((probability,1.0))
    return result
