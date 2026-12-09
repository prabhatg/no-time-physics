"""Signed pulse records at two contacts, and coherent versus mixed readouts."""
import cmath
import math
from itertools import product

CHI=1.0592833460160171
def multiply(q,p):
    a,x,y,z=q
    b,u,v,w=p
    return (a*b-x*u-y*v-z*w,a*u+b*x+y*w-z*v,a*v+b*y+z*u-x*w,a*w+b*z+x*v-y*u)

def quat(axis,angle):
    c=math.cos(angle/2); s=math.sin(angle/2)
    return (c,s*(axis=='x'),s*(axis=='y'),s*(axis=='z'))

def design(eid,order,drive,contact,rule):
    # Pulse integrals in the reference action unit. Calibration is a single
    # active contact; all order models coincide for an isolated active pulse.
    pair=[('x',CHI*drive),('z',CHI*contact)]
    if order=='ZX': pair.reverse()
    if rule=='reverse_record': pair.reverse()
    if rule=='one_axis': pair=[('x',angle) for axis,angle in pair]
    analyzer={'T187':[], 'T188':[('y',.9)],'T189':[('x',-.7)],
              'G251':[('y',1.2)],'G252':[('y',-.65)]}[eid]
    return pair+analyzer

def forecast(eid,pulses):
    q=(1,0,0,0)
    for axis,ang in pulses: q=multiply(quat(axis,ang),q)
    a,x,y,z=q
    if eid=='T187': return {'spin_x':2*(x*z+a*y),'spin_y':2*(y*z-a*x)}
    p=x*x+y*y
    if eid=='T188': return {'excitation':p}
    if eid=='T189': return {'fringe_real':a,'fringe_imag':-z}
    if eid=='G251': return {'singlet':a*a}
    # Initially occupied with probability .2; a unit-gap thermal receiver
    # at occupancy .13 swaps populations after the two contact rotations.
    return {'bath_gain':(.2+.6*p)-.13}

def evolve(state,pulses):
    u,v=state
    for axis,angle in pulses:
        c=math.cos(angle/2); s=math.sin(angle/2)
        if axis=='x': u,v=c*u-1j*s*v,c*v-1j*s*u
        if axis=='y': u,v=c*u-s*v,s*u+c*v
        if axis=='z': u,v=cmath.exp(-.5j*angle)*u,cmath.exp(.5j*angle)*v
    return u,v

def observe(eid,pulses):
    u,v=evolve((1,0),pulses)
    w,z=evolve((0,1),pulses)
    if eid=='T187': return {'spin_x':2*(u.conjugate()*v).real,'spin_y':2*(u.conjugate()*v).imag}
    if eid=='T188': return {'excitation':abs(v)**2}
    if eid=='T189': return {'fringe_real':u.real,'fringe_imag':u.imag}
    if eid=='G251':
        # Project transformed Bell singlet back on its original state.
        return {'singlet':abs((u+z)/2)**2}
    return {'bath_gain':.8*abs(v)**2+.2*abs(z)**2-.13}

def run(eid,mode):
    rows=[]
    for order,drive,contact in product(('XZ','ZX'),(.45,1.35), (0.,.65,1.7)):
        for rule in ('ordered','reverse_record','one_axis'):
            pulses=design(eid,order,drive,contact,rule if mode=='predict' else 'ordered')
            out=forecast(eid,pulses) if mode=='predict' else observe(eid,pulses)
            for key,val in out.items():rows.append((f'{order}-W{drive}-V{contact}',rule,key,val,.01))
    return rows
