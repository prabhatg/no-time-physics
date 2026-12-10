"""Explicit finite port amplitudes, without the registered angle recursion."""
from math import comb, sqrt, log2
import csv
from itertools import product
from collections import defaultdict

eps=1e-11
P=('20','02','11','10','01','00','B')
T=sqrt(3/5)
R=sqrt(2/5)
L=1/sqrt(2)
A=1/sqrt(3)
def check(x,y=1): assert abs(x-y)<eps,(x,y)
def norm(v): return sum(abs(z)**2 for z in v)
def fmt(y):
    if not isinstance(y,(float,complex)):return y
    if abs(y)<1e-13:return '0'
    return format(y,'.12g')
def table(name,header,data):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows([fmt(z) for z in row] for row in data)
def scatter(u):
    common=sum(u)/2
    b=[common-z for z in u]
    check(norm(b),norm(u))
    check(sum(b),sum(u))
    return b
def step(v,kind,sign):
    # Three equivalent pair ports followed by the two physical bound rails.
    l,r=v[3:]
    if kind=='X':l,r=r,l
    even,odd=L*(l+r),L*(l-r)
    a,b,c,d=[sign*z for z in scatter(v[:3]+[odd])]
    w=[a,b,c,L*(even+d),L*(even-d)]
    check(norm(w),norm(v))
    return w
def encode(p,b=0):
    return [A*p,A*p,A*p,L*b,-L*b]
def decode(v):
    p=sum(v[:3])*A
    b=(v[3]-v[4])*L
    check(norm([p,b]),norm(v))
    return p,b

def commission():
    rows=[]
    for i in range(4):
        b=scatter([float(i==j) for j in range(4)])
        for j,x in enumerate(b):
            check(x,-.5 if i==j else .5)
            rows.append(['star',i,j,x,x*x])
    for kind in 'OX':
        for sign in (1,-1):
            for p,b in [(1,0),(0,1)]:
                u,v=decode(step(encode(p,b),kind,sign))
                h=b if kind=='O' else -b
                check(u,sign*(p+sqrt(3)*h)/2)
                check(v,sign*(sqrt(3)*p-h)/2)
                for j,x in enumerate((u,v)):
                    rows.append([kind+str(sign),b,j,x,x*x])
        even=[0,0,0,L,L]
        check(norm([x-y for x,y in zip(step(even,kind,1),even)]),0)
    for j,x in enumerate([T,R]):rows.append(['one',0,j,x,x*x])
    check(T*T,3/5)
    check(R*R,2/5)
    table('calibration','element input output amplitude probability',rows)

def mark(v):
    # Controlled permutation of the two marker sectors on both bound rails.
    return [v[0][:3]+v[1][3:],v[1][:3]+v[0][3:]]

def network(spec,label,chain):
    states=[encode(1),encode(0)]
    for idx,link in enumerate(chain,1):
        if link=='-':continue
        states=[step(v,link,int(spec['gate_sign'])) for v in states]
        if idx==1 and spec['mark']!='none':
            states=mark(states)
            if spec['mark']=='undo':states=mark(states)
        check(sum(norm(v) for v in states))
        for m,v in enumerate(states):
            p,b=decode(v)
            vertices.append([spec['case'],label,idx,link,m,*v,p,b])
    return [decode(v) for v in states]

def prepare(spec,count,active):
    # Keys are (unbound occupation, bound occupation, marker, ordered loss bins).
    events={(count,0,0,()):1.0}
    if not int(spec['stages']):return events
    stages=spec['chain'].split('/')
    assert len(stages)==int(spec['stages'])
    for stage,links in enumerate(stages,1):
        next_state=defaultdict(float)
        ab=network(spec,stage,links if active else '-') if count==2 else None
        for (n,b,m,bins),amp in events.items():
            if abs(amp)<1e-14:continue
            assert b==m==0
            for loss in range(n+1):
                # Creation-operator expansion in a fresh empty field bin.
                d=n-loss
                a=amp*sqrt(comb(n,d))*T**d*R**loss
                out=bins+(loss,)
                if d<2:
                    next_state[d,0,m,out]+=a
                else:
                    for record,(stay,bind) in enumerate(ab):
                        next_state[2,0,record,out]+=a*stay
                        next_state[0,1,record,out]+=a*bind
        check(norm(next_state.values()))
        for n,b,m,bins in next_state:assert n+2*b+sum(bins)==count
        events=next_state
    return events

def analyze(state,phase):
    # Interfere with a distinct finite two-quantum comparison arm.
    # Only terms with identical remaining records can add coherently.
    out=defaultdict(complex)
    for (n,b,m,bins),amp in state.items():
        if b:
            out['B',m,bins]+=L*amp
        else:
            for k in range(n+1):
                out[str(k)+str(n-k),m,bins]+=L*amp*sqrt(comb(n,k))*L**n
    # Opposite combiner sign on the second output of the reference arm.
    empty=(0,)*len(next(iter(state))[3])
    for k in range(3):
        out[str(k)+str(2-k),0,empty]+=L*phase*sqrt(comb(2,k))*L**2*(-1)**(2-k)
    probs={i:0.0 for i in P}
    for (i,m,bins),v in out.items():
        probs[i]+=abs(v)**2
    check(sum(probs.values()))
    return probs

commission()
ports,ledger,vertices,fates,entropy=[],[],[],[],[]
with open('cases.csv') as f:cases=list(csv.DictReader(f))
for case in cases:
    name=case['case']
    one=prepare(case,1,False)
    S=sum(x*x for (n,b,m,k),x in one.items() if n==1)
    for cartridge in ('active','control'):
        active=cartridge=='active'
        state=prepare(case,2,active)
        double=field=bound=marker=0.
        for (n,b,m,k),a in state.items():
            fates.append([name,cartridge,n,b,m,'-'.join(map(str,k)) or 'none',a,a*a])
            double+=a*a*(n==2)
            field+=a*a*sum(k)/2
            bound+=a*a*b/2
            marker+=a*a*m/2
        drift={'fixed':[1],'flip':[-1],'four':[1,1j,-1,-1j]}[case['drift']]
        flip=(case['private']=='stable' or (case['private']=='keyed' and active))
        for axis,theta in [('X',1),('Y',-1j)]:
            joint=defaultdict(float)
            for u in drift:
                test=analyze(state,theta*u*(-1 if flip else 1))
                witness=analyze({(2,0,0,()):1},theta*u)
                for x,y in product(P,P[:3]):
                    joint[x,y]+=test[x]*witness[y]/len(drift)
            check(sum(joint.values()))
            # Absorbed ordinary output energy is counted separately from bound modes.
            blocked=case['mask']=='lose_X' and axis=='X'
            detector=heat=0.
            for (x,y),p in joint.items():
                ports.append([name,cartridge,axis,x,y,p])
                photons=2+(0 if x=='B' else int(x[0])+int(x[1]))
                detector+=p*photons
                # One charged one-hot latch on each device. In the stipulated reset
                # each fired cell transfers one quantum into its own sink channel.
                hot=[int(z==x) for z in P]+[int(z==y) for z in P[:3]]
                dump=hot[:]
                hot=[0]*len(hot)
                assert sum(hot)+sum(dump)==2
                heat+=p*sum(dump)
            check(detector+2*bound+field,4)
            check(heat,2)
            H=-sum(p*log2(p) for p in joint.values() if p>0)
            entropy.append([name,cartridge,axis,H])
            ledger.append([name,cartridge,axis,S,double,field,bound,marker,detector,heat,int(blocked)])
table('vertices','case stage depth link mark p0 p1 p2 left right pair odd',vertices)
table('fates','case cartridge signal bound mark exports amplitude probability',fates)
table('ports','case cartridge axis test witness probability',ports)
table('energy','case cartridge axis survival double field bound mark detector_energy latch_heat blocked',ledger)
table('entropy','case cartridge axis joint_bits',entropy)
print(len(cases),'designs,',len(ports),'joint port cells,',len(ledger),'energy balances')
