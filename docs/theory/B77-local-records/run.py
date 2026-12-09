import csv,itertools,math,sys,random
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from common import CHI,H,flight,angular,advance

def write(path,columns,rows):
    with open(path,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(columns)
        for row in rows:w.writerow([format(x,'.11g') if isinstance(x,(float,np.floating)) else x for x in row])

def trials():
    a=list(itertools.product((.64,1.27,2.21),(.03,.16),(.38,.7),(.058,.108,.205)))
    random.Random(777).shuffle(a)
    return [(f'K{i:03}',c) for i,c in enumerate(a)]

def meters():
    write('pilot.csv',['index','x0','x1'],[(j,1.,math.exp(-k)) for j,k in enumerate((1.2,.23))])
    rows=[];details=[]
    for key,c in trials():
        t,polls,latch,left=flight(c,True)
        x=advance(lambda _,r:[-1.2*r[0],-.23*r[1]],t,[1.,1.])
        bins=[]
        for val in x:
            if left+.000000001>=.012:
                left-=.012;bins.append(math.floor(val*256))
            else:bins.append(-1)
        rows.append((key,*bins));details.append((key,*c,t,polls,latch,left))
    write('meters.csv',['key','fast','slow'],rows)
    write('evaluator-audit.csv',['key','length','velocity','threshold','bank','stop','polls','latched','balance'],details)

def clock_bounds():
    with open('pilot.csv') as f:rates=[-math.log(float(r['x1'])/float(r['x0'])) for r in csv.DictReader(f)]
    out=[]
    with open('meters.csv') as f:
        for r in csv.DictReader(f):
            for rule,indices in [('dual',(0,1)),('fast',(0,)),('slow',(1,))]:
                lo,hi=0.,H
                for j in indices:
                    b=int(r[['fast','slow'][j]])
                    if b<0:continue
                    k=rates[j];lo=max(lo,-math.log((b+1)/256)/k)
                    if b:hi=min(hi,-math.log(b/256)/k)
                assert lo<=hi+1e-9
                phase_bounds=zip(('rotor','doublet'),angular(lo),angular(hi))
                for reading,a,b in phase_bounds:out.append((r['key'],rule,reading,a,b))
                points=[lo,hi]+[j*math.pi/.82 for j in range(math.ceil(lo*.82/math.pi),math.floor(hi*.82/math.pi)+1)]
                probs=[math.exp(-2*.65**2*(1+math.cos(.82*t))) for t in points]
                out.append((r['key'],rule,'ground_return',min(probs),max(probs)))
    write('clock-intervals.csv',['key','rule','reading','low','high'],out)

def probes():
    N=22;a=np.diag(np.sqrt(np.arange(1,N)),1);vac=np.eye(N)[:,0]
    pulse=expm(.65j*(a.T+a))
    out=[]
    for key,c in trials():
        t=flight(c,True)[0]
        r,d=advance(lambda v,y:[.73+.22*(1-math.exp(-1.2*v)),.51-.16*(1-math.exp(-1.2*v))],t,[0.,0.])
        psi=pulse@(np.exp(-.82j*t*np.arange(N))*(pulse@vac))
        out.extend([(key,'rotor',r),(key,'doublet',d),(key,'ground_return',abs(psi[0])**2)])
    return {(k,s):v for k,s,v in out}
def circuits():
    return itertools.product((0.,.72,1.25),(-.9,.45),(.0,.64),(-1,1))

def summarize(left,right,work,heat):
    a=(left+right)/math.sqrt(2);b=(left-right)/math.sqrt(2)
    return [abs(a)**2,abs(b)**2,abs(work)**2,abs(heat)**2,2*(a*b.conjugate()).real,2*(a*b.conjugate()).imag,2*(work*right.conjugate()).imag]
def calc(c,rev):
    theta,phi,beta,sign=c
    e=np.exp(1j*sign*.83*CHI);right=np.exp(1j*phi*CHI)*math.cos(beta)/math.sqrt(2)
    left=e*math.cos(theta)/math.sqrt(2);work=(1 if rev else e)*math.sin(theta)/math.sqrt(2)
    heat=math.sin(beta)/math.sqrt(2)
    return summarize(left,right,work,heat)
def observe(c):
    theta,phi,beta,sign=c
    def rot(a,b,ang):
        g=np.zeros((4,4),complex);g[b,a]=ang;g[a,b]=-ang
        return expm(g)
    gates={'p':np.diag([np.exp(1j*sign*.83*CHI),1,1,1]),'w':rot(0,2,theta),
           'h':rot(1,3,beta),'q':np.diag([1,np.exp(1j*phi*CHI),1,1])}
    for ordering in itertools.permutations('pwhq'):
        if ordering.index('p')>ordering.index('w') or ordering.index('h')>ordering.index('q'):continue
        state=np.array([1.,1.,0.,0.],complex)/math.sqrt(2)
        for token in ordering:state=gates[token]@state
        before=state.copy();state=rot(0,1,-math.pi/4)@state
        # Matrix rotation gives (left+right,right-left); analyzer defines b=left-right.
        a,b,s,h=state;b=-b
        vals=[abs(a)**2,abs(b)**2,abs(s)**2,abs(h)**2,2*(a*b.conjugate()).real,2*(a*b.conjugate()).imag,2*(s*before[1].conjugate()).imag]
        assert abs(sum(vals[:4])-1)<1e-12
        yield ''.join(ordering),vals

def forecast():
    clock_bounds()
    out=[]
    for j,c in enumerate(circuits()):
        for rule in ('causal','swap_local'):
            for k,v in enumerate(calc(c,rule=='swap_local')):out.append((j,*c,rule,k,v))
    write('circuit-forecast.csv',['case','theta','phi','beta','sign','rule','reading','value'],out)
def measure():
    truth=probes();rows=[]
    with open('clock-intervals.csv') as f:
        for r in csv.DictReader(f):
            a,b=map(float,[r['low'],r['high']]);v=truth[r['key'],r['reading']]
            rows.append((r['key'],r['rule'],r['reading'],a,b,v,int(a-1e-5<=v<=b+1e-5),int((b-a)/2+1e-5<=.01),abs((a+b)/2-v)))
    write('clock-scores.csv',['key','rule','reading','low','high','observed','covered','certified','point_error'],rows)
    with open('circuit-forecast.csv') as f:pred={(int(r['case']),r['rule'],int(r['reading'])):float(r['value']) for r in csv.DictReader(f)}
    results=[]
    for j,c in enumerate(circuits()):
        for order,vals in observe(c):
            for k,v in enumerate(vals):
                for rule in ('causal','swap_local'):
                    p=pred[j,rule,k];results.append((j,order,rule,k,p,v,abs(p-v),int(abs(p-v)<=.01)))
    write('circuit-scores.csv',['case','ordering','rule','reading','prediction','observed','error','pass'],results)
if __name__=='__main__':{'meters':meters,'forecast':forecast,'score':measure}[sys.argv[1]]()
