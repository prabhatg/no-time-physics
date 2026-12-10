"""Reference instrument. Flat +-- geometry and prescribed proper dials live only here."""
from fractions import Fraction as F
from math import isqrt, floor
from itertools import permutations
import csv

def save(name,fields,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)

def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def mul(n,x): return tuple(n*a for a in x)
def dot(x,y): return x[0]*y[0]-x[1]*y[1]-x[2]*y[2]
def root(x):
    a=F(isqrt(x.numerator),isqrt(x.denominator))
    assert a*a==x
    return a

def bodies(g):
    # Input energy and momentum of each unit-mass module.
    p,q=(F(65,33),F(56,33)) if g=='large' else (F(205,187),F(84,187))
    b,c=(F(17,8),F(15,8)) if g=='large' else (F(289,240),F(161,240))
    return dict(O=(F(1),F(0),F(0)),P=(p,q,F(0)),M=(p,-q,F(0)),
                B=(b,c,F(0)) if g=='line' else (b,F(0),c))

def strike(u,v,tick,rate):
    # Solve |v_space/v_time * T - x_emit|²=(T-T_emit)² for future home time T.
    start=mul(F(tick)/rate,u)
    dest=mul(1/v[0],v)
    a=dot(dest,dest)
    b=dot(dest,start)
    c=dot(start,start)
    T=(b+root(b*b-a*c))/a
    delta=sub(mul(T,dest),start)
    assert T>start[0] and dot(delta,delta)==0
    photon=mul(1/dot(delta,u),delta)
    waste=sub(mul(2,u),photon)
    target=sub(v,mul(-1,photon))
    assert dot(waste,waste)==0 and min(waste[0],photon[0])>0
    assert sub(mul(2,u),waste)==sub(target,v)==photon
    assert dot(u,photon)==1 and dot(waste,u)==1
    e=dot(photon,v)
    assert dot(target,target)==1+2*e
    return T/v[0],photon,waste,target

def rotation(mass2):
    q=(mass2-1)/4
    t=(1-q*q)/(1+q*q)
    r=2*q/(1+q*q)
    assert t*t+r*r==1
    return t,r

def interact(state,t,r,mark):
    # Reduced density in the 0,1,2 number basis. Real states, no 01 or 12 coherence.
    # Trace vacuum output modes with lost numbers 0,1,2 and an optional fresh marker.
    a,b,c,h=state
    out=(a+b*r*r+c*r**4,b*t*t+2*c*r*r*t*t,c*t**4,h*t*t*mark)
    export=b*r*r+c*(2*r**4+2*r*r*t*t)
    assert sum(out[:3])==sum(state[:3])==1
    assert out[1]+2*out[2]+export==b+2*c and out[3]**2<=out[0]*out[2]
    return out,export

def module(f,rates,label,osc):
    if label=='A':
        order,ids='PMO',(11,211,5003)
        state=(F(0),F(1),F(0),F(0))
    else:
        order,ids='OMP',(13,307,7001)
        state=(F(0),F(0),F(1),F(0)) if label=='two' else (F(1,2),F(0),F(1,2),F(1,2))
    previous=total=F(0)
    for sender,n in zip(order,ids):
        arrival,p,w,recoiled=strike(f[sender],f['B'],n,rates[sender])
        assert arrival>previous
        previous=arrival
        mass2=dot(recoiled,recoiled)
        t,r=rotation(mass2)
        mark=F(1) if label=='A' else {'phase':F(-1),'linear':F(1),'tag':F(3,5)}[osc]
        state,released=interact(state,t,r,mark)
        total+=released
        events.append([case,label,sender,n,arrival,mass2,t,r,*state,released])
    return state,total

assert rotation(F(3))==(F(3,5),F(4,5))
assert interact((F(0),F(1),F(0),F(0)),*rotation(F(3)),F(-1))[0][1]==F(9,25)
pulses,counts,transfers,material,events,rail=[],[],[],[],[],[]
templates=bodies('large')
for case,g,reg,dial,osc in csv.reader(open('cases.csv').read().splitlines()[1:]):
    f=bodies(g)
    assert all(dot(v,v)==1 for v in f.values())
    rates={i:F(3,4) if dial=='slow' and i in 'PM' else F(1) for i in f}
    offsets=(F(0),F(1,5),F(4,5))
    for off in offsets:
        rail.append([case,off,off,10+off,off+1000*f['P'][1]/f['P'][0]])
    for i,j in permutations(f,2):
        factor=F(1)
        if reg=='square':
            factor=strike(f[i],f[j],1,F(1))[0]
        elif reg=='substitute':
            factor=strike(templates[i],templates[j],1,F(1))[0]/(strike(f[i],f[j],1,rates[i])[0]*rates[j])
        if reg in ('square','substitute'):assert factor>=1
        for idx,n in enumerate((7,4099,8209,16391),1):
            arrival,p,w,target=strike(f[i],f[j],n,rates[i])
            first=arrival*rates[j]
            report=first*factor
            assert first<=report<=4000000
            missing=reg=='omit' and (i,j,idx)==('P','B',2)
            base=[case,i,j,idx,n]
            pulses.append([*base,first,'NA' if missing else report,dot(p,f[j])])
            transfers.append([case,i,j,idx,*p,*w,*target,dot(target,target)])
            for off in offsets:
                counts.append([case,off,i,j,idx,n,floor(first+off),'NA' if missing else floor(report+off)])
    A,lost=module(f,rates,'A',osc)
    H,_=module(f,rates,'H',osc)
    N,_=module(f,rates,'two',osc)
    assert H[2]==N[2]/2 and H[1]==N[1]/2
    material.append([case,A[1],lost,2*H[3],N[2],*N[:3]])
save('pulses','case source target id emit first reported energy',pulses)
save('counts','case offset source target id emit first reported',counts)
save('transfers','case source target id E px py wasteE wx wy targetE tx ty targetM2',transfers)
save('rail','case offset zero reference sample',rail)
save('material','case survival export visibility double p0 p1 p2',material)
save('contacts','case probe source emit first mass2 t r p0 p1 p2 rho20 released',events)
print(len(pulses),'signals,',len(events),'private contacts,',len(counts),'quantized readings')
