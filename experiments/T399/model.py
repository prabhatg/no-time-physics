"""Two-flavor forward scattering in a dimensionless layered medium."""
import math
import numpy as np

THETA = .36
VAC = 1.0
POT = 1.3
# Calibrate the matter coefficient with the splitting at a known density, choosing V>Omega*cos(2 theta).
GAP = math.hypot(VAC*math.sin(2*THETA), POT-VAC*math.cos(2*THETA))
ACTIONS = {
    "T398": ("A flavor-only clock under reversal of two matter layers", "The ordered and reversed stacks predict the same appearance probability for a pure flavor launch and a real two-state Hamiltonian. Test this degeneracy on unequal layers."),
    "G460": ("A transverse analyzer exposes the order of refracting matter", "Resolve a calibrated imaginary flavor quadrature at the exit of exactly the same layered medium. The rival propagates through the layers in reverse."),
    "T399": ("Layer-interface projection in a flavor appearance clock", "Compare coherent propagation to projection in the local propagation basis on entering each later slab; test whether flavor appearance resolves the interface."),
    "G461": ("A stratified medium versus its column-average potential", "Compare the final appearance count to a homogeneous medium with the same matter column and total exposure."),
    "G462": ("A matched flavor analyzer after a palindromic matter profile", "Move the same integrated high-density slab between the middle and one end. The rival predicts a column-only cross-profile difference of zero.")
}


def fixtures(eid):
    # Entries are density multipliers, respective exposures and vacuum frequency.
    return [dict(n1=a,n2=b,d1=l,d2=m,omega=o) for a,b,l,m,o in [
        (1,1,.7,.6,1),(0,2,.6,1.4,1),(2,.1,1.1,2.2,1),
        (.3,2.4,1.8,.8,1.3),(2.8,.1,1.5,2.9,.9),(.2,1.7,2.4,1.6,1.1),
        (2.2,.4,.85,1.7,1.4),(0,1.4,2.4,2.7,.7)]]


def profiles(eid, r):
    a,b,t,u = [r[key] for key in ("n1","n2","d1","d2")]
    return [[(a,t),(b,u)]] if eid!="G462" else [[(a,t/2),(b,u),(a,t/2)],[(a,t),(b,u)]]


def reduced(eid, r, rival=False):
    # Classical Bloch sphere, Rodrigues rotations; no amplitude diagonalization.
    v = VAC*math.cos(2*THETA) + math.sqrt(GAP**2-(VAC*math.sin(2*THETA))**2)
    read=[]
    for seq in profiles(eid,r):
        if rival and eid in ("T398","G460"):
            seq = list(reversed(seq))
        if rival and eid in ("G461","G462"):
            total = sum(t for n,t in seq)
            seq = [(sum(n*t for n,t in seq)/total,total)]
        pol = np.array([0.,0.,1.])
        for index,(n,t) in enumerate(seq):
            axis=np.array([r["omega"]*math.sin(2*THETA),0.,v*n-r["omega"]*math.cos(2*THETA)])
            f=np.linalg.norm(axis)
            axis/=f
            if rival and eid == "T399" and index:
                # Omit the fictitious projection for a mere division of one uniform slab.
                if seq[index-1][0] != n:
                    pol = np.dot(axis,pol)*axis
            angle=f*t
            pol = pol*math.cos(angle)+np.cross(axis,pol)*math.sin(angle)+axis*np.dot(axis,pol)*(1-math.cos(angle))
        read.append((1+pol[1])/2 if eid=="G460" else (1-pol[2])/2)
    return float(read[0] if len(read)==1 else read[0]-read[1])


def reference(eid,r):
    # Hamiltonian exponentiated by Hermitian spectral decomposition in flavor space.
    read=[]
    for seq in profiles(eid,r):
        psi = np.array([1.,0.], dtype=complex)
        for n,t in seq:
            delta = n*POT - r["omega"]*math.cos(2*THETA)
            mix = r["omega"]*math.sin(2*THETA)
            h = .5*np.array([[delta,mix],[mix,-delta]])
            eig,vec=np.linalg.eigh(h)
            psi=vec@(np.exp(-1j*t*eig)*(vec.T@psi))
        prob = abs(np.vdot(np.array([1.,1j])/math.sqrt(2),psi))**2 if eid=="G460" else abs(psi[1])**2
        read.append(prob)
    return float(read[0] if len(read)==1 else read[0]-read[1])


def calibration():
    return {"fixture":"unit density and vacuum frequency 1; spectral splitting in a single uniform slab", "datum":GAP, "branch":"positive detuning V > cos(2theta)", "fit":"V=cos(2theta)+sqrt(gap^2-sin^2(2theta)); the vacuum mixing angle 0.36 rad is prescribed.","rival_fit":"All rival interfaces/order/column rules equal the single-slab dispersive rule. For the differenced readout one uniform profile gives zero on both models."}

ASSUME = "Two flavor amplitudes, vacuum mixing angle 0.36 rad, vacuum angular frequency, coherent unitary law, potential linear in signed medium density, a piecewise-constant one-dimensional medium, externally programmed slab exposures/order, ideal detection and ℏ=1. Coordinate exposure is a supplied time or length/c at c=1. No independent ruler, synchronization procedure or active gravity (G) enters. The flavor-sector toy prescribes forward scattering; it derives neither a weak vertex nor a physical neutrino beam."
ACCESS = "The flavor detector tags the exit channel. G460 alone assumes an external coherent transverse flavor analyzer; standard charged-current flavor tagging cannot implement that measurement as specified. G462 compares two matched cohorts with different stack settings."


def records(eid,r,fineness=0):
    if eid!="G462":
        return [(reference(eid,r),1)]
    # Evaluate both cohorts separately; closing the profile uses two half slabs.
    def single(seq):
        psi=np.array([1,0], complex)
        for n,t in seq:
            z=n*POT-r["omega"]*math.cos(2*THETA)
            x=r["omega"]*math.sin(2*THETA)
            val,vec=np.linalg.eigh(.5*np.array([[z,x],[x,-z]]))
            psi=vec@(np.exp(-1j*t*val)*(vec.T@psi))
        return float(abs(psi[1])**2)
    return [(single(seq),1) for seq in profiles(eid,r)]


# Expanded prospective intervention: controlled, unread projection into the
# propagation basis on entering slab 2. Strength is an independent knob.
def fixtures(eid):
    return [dict(n1=a,n2=b,d1=t,d2=u,omega=w,strength=k) for a,b,t,u,w,k in [
        (.3,2,.8,1.8,1,0),(.1,2.5,1.4,2.1,1,1),(.4,2.1,2.5,.8,.8,.5),
        (2.6,.2,1.9,2.6,.9,.75),(.15,2.3,2.2,2.4,1.1,1),
        (2.1,.05,1.75,2.15,1.25,.35),(.5,1.9,1.2,1.6,.7,.85),(2.7,.25,2.45,1.5,1.2,.6)]]

def reduced(eid,r,rival=False):
    v=math.cos(2*THETA)+math.sqrt(GAP**2-math.sin(2*THETA)**2)
    pol=np.array([0.,0.,1.])
    for j,(n,t) in enumerate(profiles(eid,r)[0]):
        axis=np.array([r["omega"]*math.sin(2*THETA),0.,v*n-r["omega"]*math.cos(2*THETA)])
        f=np.linalg.norm(axis); axis/=f
        if j and not rival:
            k=r["strength"]
            pol=(1-k)*pol+k*np.dot(pol,axis)*axis
        pol=pol*math.cos(f*t)+np.cross(axis,pol)*math.sin(f*t)+axis*np.dot(axis,pol)*(1-math.cos(f*t))
    return float((1-pol[2])/2)

def records(eid,r,fineness=0):
    rho=np.diag([1.,0.]).astype(complex)
    for j,(n,t) in enumerate(profiles(eid,r)[0]):
        z=n*POT-r["omega"]*math.cos(2*THETA)
        x=r["omega"]*math.sin(2*THETA)
        val,vec=np.linalg.eigh(.5*np.array([[z,x],[x,-z]]))
        if j:
            local=vec.T@rho@vec
            dephased=vec@np.diag(np.diag(local))@vec.T
            rho=(1-r["strength"])*rho+r["strength"]*dephased
        u=(vec*np.exp(-1j*t*val))@vec.T
        rho=u@rho@u.conj().T
    return [(float(rho[1,1].real),1)]
