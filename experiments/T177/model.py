"""Transport parameterized by local reference phase, without laboratory durations."""
import cmath
from shared import *
def fits():
    d=readj("short-records.json");pkg=link();f={k:a["hits"]/a["trials"] for k,a in d.items() if "trials" in a}
    arg=lambda a:cmath.phase(complex(*a));ref=arg(d["free"]["ref"])
    f.update(A=arg(d["free"]["rotor"])/ref,B=arg(d["free"]["spin"])/ref,G=arg(d["field"]["transverse_alone"])/d["field"]["reference_advance"],
        flight=arg(d["short_flight"]["ref"])*d["short_flight"]["compression_rod"]/d["short_flight"]["length_rod"],
        ak=d["impact"]["rotor_kick"],bk=d["impact"]["spin_kick"],K=pkg["spring"]["stiffness_force_per_rod"],
        encoder=pkg["pickup"]["counts_per_rod"],zero=pkg["pickup"]["zero_count"],bins=pkg["clock"]["reference_subdivisions"],
        rod=d["rod"]["reference_mark_separation"]/d["rod"]["pitches"])
    return f
def evolve(s,kind,angle,impulse,f,model="live",material="A"):
    a,x,y,z=s
    if kind=="kick":
        g=f["bk"]*impulse
        return (a+f["ak"]*abs(impulse),x,math.cos(g)*y-math.sin(g)*z,math.sin(g)*y+math.cos(g)*z)
    if kind=="grant":return s
    tilt=f["G"]*(1.2 if model=="alloy" and material=="C" else 1.)
    hx=tilt if kind=="out" else 0.;hy=tilt if kind=="back" else 0.
    if model=="reversed":hx,hy=hy,hx
    hz=f["B"];norm=math.sqrt(hx*hx+hy*hy+hz*hz);axis=(hx/norm,hy/norm,hz/norm)
    v=(x,y,z);dot=sum(q*b for q,b in zip(v,axis));c=math.cos(norm*angle);t=math.sin(norm*angle)
    cross=(axis[1]*z-axis[2]*y,axis[2]*x-axis[0]*z,axis[0]*y-axis[1]*x)
    return (a+angle*f["A"],*(v[j]*c+cross[j]*t+axis[j]*dot*(1-c) for j in range(3)))
def channels(state):
    a,x,y,z=state;u=cmath.exp(1j*a);v=complex(x,y)
    return [u,v,complex(z),u.conjugate()*v,u.conjugate()**2*v]
