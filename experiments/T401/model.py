"""Dimensionless two-body source and a Gaussian recoil pointer; this is an analog."""
import math
import numpy as np

WIDTH = .16
W = .64
BETA = .59
ACTIONS = {
    "T400": ("Recoil information suppresses an inclusive flavor fringe", "Scan the branch separation and analyzer phase after two-body emission. The rival assumes unit overlap for the unobserved recoil."),
    "G463": ("Tagged recoil above a fixed momentum threshold", "Read the recoil threshold while ignoring flavor. The rival gives both branches the recoil momentum of the lighter mass."),
    "T401": ("A coherent recoil parity selection restores a fringe", "Sort each emitted record by even recoil parity about the midpoint of the two line centers. The rival expects the inclusive flavor signal in the selected set."),
    "G464": ("Coincidence of a recoil threshold and a flavor tag", "Score joint probability per returned pair. The rival multiplies independently predicted recoil and inclusive flavor marginals."),
    "T402": ("A threshold-selected flavor clock can lose its phase contrast", "Read the flavor tag conditional on a displaced recoil threshold. The rival transfers inclusive phase response unchanged to the selected cohort.")
}


def fixtures(eid):
    return [dict(M=M, recoil_mass=R, m1=a, m2=b, phase=ph, edge=e) for M,R,a,b,ph,e in [
        (5,2,.2,.2,0,0),(5,2,.2,.9,.65,0),(5,2,.2,1.6,0,-.3),
        (5,2,.2,2.5,0,.4),(5,2,.5,2.65,math.pi,.1),
        (4.7,2,.35,2.3,1.18,.6),(5.5,2.5,.25,2.7,2.62,.9),
        (5,2,.4,2.6,math.pi/2,-.1)]]


def momentum(M,R,m):
    return math.sqrt((M*M-(R+m)**2)*(M*M-(R-m)**2))/(2*M)


def components(r, rival_degenerate=False):
    M,R = r["M"],r["recoil_mass"]
    x=momentum(M,R,r["m1"])
    y=momentum(M,R,r["m2"])
    center=(x+y)/2
    # The programmed gate midpoint and its offset are public instrument settings.
    cut=center+r["edge"]*WIDTH
    if rival_degenerate:
        y=x
    overlap=math.exp(-(x-y)**2/(8*WIDTH**2))
    tail=lambda u:.5*math.erfc((cut-u)/(math.sqrt(2)*WIDTH))
    p,q = W*math.cos(BETA)**2,(1-W)*math.sin(BETA)**2
    cross=2*math.sqrt(p*q)*math.cos(r["phase"])
    total=p+q+cross*overlap
    tag=W*tail(x)+(1-W)*tail(y)
    joint=p*tail(x)+q*tail(y)+cross*overlap*tail((x+y)/2)
    return total,tag,joint,p+q+cross,overlap


def reduced(eid,r,rival=False):
    total,tag,joint,unmarked,overlap=components(r, rival and eid=="G463")
    if eid=="T400":
        return unmarked if rival else total
    if eid=="G463":
        return tag
    if eid=="T401":
        return total if rival else unmarked
    if eid=="G464":
        return total*tag if rival else joint
    return total if rival else joint/tag


def records(eid,r,fineness=1024):
    # Independent energy-balance roots; normalized wavefunctions; direct integration.
    def root(m):
        lo,hi=0,r["M"]
        for _ in range(65):
            mid=(lo+hi)/2
            if math.hypot(mid,m)+math.hypot(mid,r["recoil_mass"])>r["M"]:
                hi=mid
            else:
                lo=mid
        return (lo+hi)/2
    x,y=root(r["m1"]),root(r["m2"])
    center=(x+y)/2
    lower=min(x,y)-10*WIDTH
    upper=max(x,y)+10*WIDTH
    edge=center+r["edge"]*WIDTH
    def integral(a,b,mode):
        arr=np.linspace(a,b,fineness+1)
        def wave(loc,z): return np.exp(-((z-loc)/WIDTH)**2/4)/(2*math.pi*WIDTH**2)**.25
        left,right=wave(x,arr),wave(y,arr)
        if mode.startswith("even"):
            left=(left+wave(x,2*center-arr))/2
            right=(right+wave(y,2*center-arr))/2
        if mode in ["even_all","all"]:
            prob=W*left**2+(1-W)*right**2
        else:
            prob=abs(math.sqrt(W)*math.cos(BETA)*left+math.sqrt(1-W)*np.exp(1j*r["phase"])*math.sin(BETA)*right)**2
        return float(np.trapezoid(prob, arr))
    if eid=="T400":
        return [(integral(lower,upper,"tag"),1)]
    if eid=="T401":
        return [(integral(lower,upper,"even_flavor"),integral(lower,upper,"even_all"))]
    if eid=="G463":
        return [(integral(edge,upper,"all"),1)]
    joint=integral(edge,upper,"tag")
    return [(joint, (integral(edge,upper,"all") if eid=="T402" else 1))]


def calibration():
    return {"fixture":"degenerate emission channels; centered Gaussian recoil pointer. Independent single-line distribution has RMS width 0.16 momentum units. Source weights 0.64 and 0.36, analyzer angle 0.59 radians.","sigma_q":WIDTH,"flavor_fringe_at_phase_zero":(math.sqrt(W)*math.cos(BETA)+math.sqrt(1-W)*math.sin(BETA))**2,"rival_fit":"At equal mass the momentum shapes coincide: fringe is unattenuated, flavor and recoil tags factorize, and parity selection changes no flavor probability."}

ASSUME = "One-dimensional outgoing positive-momentum bin, parent rest preparation, on-shell two-body relativistic energies for the line centers (c=1), Gaussian recoil wavefunctions of calibrated RMS width, prescribed mass eigenvalues, labeled orthogonal channels, coherent production with prescribed weights, external phase in radians, ideal rotated flavor analyzer, Born rule and ℏ=1. A Gaussian packet around an energy-conserving line center is a model for source momentum spread. Event order and phase actions are supplied; no lifetime, PMNS parameters, Standard Model vertex, material length scale or G is derived. Mass splittings are enlarged to resolve the mechanism."
ACCESS = "Flavor reports one projection bit. The recoil detector records a momentum-threshold tag or, in T401, a coherent parity projection about a tuned midpoint. The parity analyzer and external flavor phase refer to an engineered interferometer. They are extra capabilities relative to an ordinary neutrino detector."
