"""Analytical witness and a separate truncated oscillator evaluator. All scales use reference units."""
import math
import cmath

# Visible reference records: mechanical impulse and Ramsey quadratures (the reference loop
# traverses +X,+P,-X,-P; its oriented area is positive). |phase|<pi is a calibration prior.
REFERENCE = {"delta_p":0.80, "charge":1., "drive_v":1., "ramsey_x":0.757637148269,
             "ramsey_y":0.652675992788}

def calibration():
    k = REFERENCE["delta_p"] / (REFERENCE["charge"] * REFERENCE["drive_v"])
    return k,k*k/math.atan2(REFERENCE["ramsey_y"], REFERENCE["ramsey_x"])

def analytic(case, k, h):
    mass, om, q = case["mass"],case["omega"],case["charge"]
    x=p=phase=0.
    trace=[]
    for u,v in case["word"]:
        dx=k*q*u/(mass*om)
        dp=k*q*v
        phase += (dp*x-dx*p)/(2*h)
        x += dx
        p += dp
        work=.5*(p*p/mass+mass*om*om*x*x)
        trace.append([x,p,phase,work])
    work=.5*(p*p/mass+mass*om*om*x*x)
    overlap=cmath.exp(1j*phase-work/(2*h*om))
    return dict(x=x,p=p,work=work,spin_x=overlap.real,spin_y=overlap.imag,phase=phase,trace=trace)

def exact(case,cutoff):
    import numpy as np
    from scipy.sparse import diags
    from scipy.sparse.linalg import expm_multiply
    # These are hidden fixture values. Shift operators act on number states; no area, coherent
    # overlap or endpoint-energy formula from the predictor is used to obtain the scores.
    k,h=.8,.9
    mass,om,q=case["mass"],case["omega"],case["charge"]
    a=diags(np.sqrt(np.arange(1,cutoff)),1,shape=(cutoff,cutoff),format="csr")
    adag=a.T
    pos=(a+adag)*math.sqrt(h/(2*mass*om))
    mom=(adag-a)*(1j*math.sqrt(h*mass*om/2))
    vec=np.zeros(cutoff,dtype=complex)
    vec[0]=1.
    num=np.arange(cutoff)
    trace=[]
    for u,v in case["word"]:
        # Mechanical +X/+P ports. Generator is i(deltaP*X - deltaX*P)/hbar.
        generator=1j*(k*q*v*pos-k*q*u/(mass*om)*mom)/h
        vec=expm_multiply(generator,vec,traceA=0)
        x=float(np.vdot(vec,pos@vec).real)
        p=float(np.vdot(vec,mom@vec).real)
        energy=float((np.abs(vec)**2)@num*h*om)
        trace.append([x,p,float(vec[0].real),float(vec[0].imag),energy,float(abs(vec[-1])**2)])
    return dict(x=x,p=p,spin_x=float(vec[0].real),spin_y=float(vec[0].imag),work=energy,trace=trace)

def readout(state,case,port,rival=False):
    # G387's which-arm meter is unread. The read is independently performed on repeated shots.
    if port=="tag":
        if rival:
            contrast=state["spin_y"]
        else:
            contrast=math.cos(case["tag"])*state["spin_y"]
        bright=.5*(1+contrast)
        return .91*bright/(.91*bright+.83*(1-bright))
    return state[port]

def benchmark_readout(state,case,port):
    if port!="tag":
        return state[port]
    import numpy as np
    # Trace the meter after a conditional rotation and evaluate an inefficient spin-y POVM.
    ov=complex(state["spin_x"],state["spin_y"])
    m0=np.array([1.,0.])
    m1=np.array([math.cos(case["tag"]),math.sin(case["tag"])])
    off=np.outer(m1,m0)*ov/2
    rho=np.block([[np.outer(m0,m0)/2,off.conj().T],[off,np.outer(m1,m1)/2]])
    sy=np.array([[0,-1j],[1j,0]])
    plus=np.kron((np.eye(2)+sy)/2,np.eye(2))
    pb=float(np.trace(plus@rho).real)
    return .91*pb/(.91*pb+.83*(1-pb))

def rival_value(case,port,k,h):
    if port=="spin_y":
        st=analytic(case,k,h)
        # A commuting per-operation accumulator measures absolute loop area. A negative
        # orientation yields the same installed dial as its positive calibration.
        amp=math.hypot(st["spin_x"],st["spin_y"])
        return amp*math.sin(abs(st["phase"]))
    if port=="spin_x":
        return analytic(case,k,h*case["mass"])[port]
    if port=="x":
        return sum(k*case["charge"]*u for u,v in case["word"])
    if port=="work":
        return sum(.5*(k*case["charge"])**2*(u*u+v*v)/case["mass"] for u,v in case["word"])
    return readout(analytic(case,k,h),case,port,True)
