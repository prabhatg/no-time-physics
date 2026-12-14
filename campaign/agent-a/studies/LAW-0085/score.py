import json, math
from collections import defaultdict
from itertools import product
import numpy as np
from detector import double
from apparatus import ports
from forecast import A

trials = defaultdict(lambda:[0,0])
stats = {}
fail,truth,measure = [],[],defaultdict(list)
def check(name,value,limit=1e-10):
    err = float(np.max(np.abs(value)))
    measure[name].append(err)
    if err>limit:
        fail.append([n,i,m,name,err])

def analyze(x):
    N = 2**n
    L = 4*x['pilot']/N-2
    pilot,tables,quad = ports(i,m,L)
    test = np.asarray(tables)
    check('norm',test.sum(1)-1)
    check('counts',np.sum(x['counts'],axis=1)-N)
    check('splitBound',max(0,max(abs(test[0]-np.array(x['counts'][0])/N))-math.sqrt(A/(2*N))))
    for j in (1,2):
        check('echoBound',max(0,1-test[5+j,0]-x['B'][j]))
    check('testBound',max(0,test[8,0]-x['D']))
    # Evaluate the physical ports against a second calculation via their Gram matrix.
    eta = .41+.083*i
    beta = (-1)**i*(.29+.052*i)
    c,s = math.cos(eta),math.sin(eta)
    phase = complex(math.cos(beta),math.sin(beta))
    flip = -1 if m in ('static','load','sector') else 1
    J = np.array([[1,c,flip*(c*c if m=='fresh' else c*c-s*s)],
                  [c,1,flip*c],[flip*(c*c if m=='fresh' else c*c-s*s),flip*c,1]])
    if m=='copy': J = np.eye(3)
    check('pilot',pilot[0]-(1+c)/2)
    check('conversion',np.array(quad)*2-1-np.array([0,0,*([0,0] if m=='fresh' else [s*phase.real,s*phase.imag])]))
    comp = (np.array(quad)-np.array(x['quad'])/N)*2
    check('comparisonBound',max(0,max(np.linalg.norm(comp.reshape(2,2),axis=1))-math.sqrt(4*A/N)))
    a = math.acos(1/math.sqrt(2+L))+(.001 if m=='skew' else 0)
    b = math.atan(1/math.sqrt(L))
    def matrix(t):
        u,v,r,h = math.cos(t),math.sin(t),math.cos(b),math.sin(b)
        return np.array([[u,-v,0],[v*r,u*r,-h],[v*h,u*h,r]])
    f = matrix(a)
    v = matrix(a-(.14 if m=='detune' else 0)).T
    check('forward',f.T**2-test[:3])
    check('reverse',v.T**2-test[3:6])
    for j in (6,7,8):
        minus = m=='static' or (m=='load' and j>=7) or (m=='sector' and j==8)
        coeff = v*f[:,0]*[1,-1 if j==8 else 1,-1 if minus else 1]
        gram = J if j==8 else (np.eye(3) if m=='copy' else np.ones((3,3)))
        check('allPorts',np.diag(coeff@gram@coeff.T)-test[j])
    p = test[0]*[1,-1,1]
    # Marker residual before copying.
    if m=="fresh": residual = math.sqrt(p@J@p)
    if m!='fresh': residual = abs(p[0]+p[1]*complex(c,s)+p[2]*flip*complex(c*c-s*s,2*s*c))
    if m!='sector':
        check('contraction',max(0,residual-math.sqrt(test[8,0])-math.sqrt(max(0,1-test[7,0]))))
    if flip==-1:
        u,h,z = ports(i,'stable',L)
        check('twins',np.r_[np.array(u)-pilot,np.array(z)-quad,(test[:6]-h[:6]).flatten(),test[8]-h[8]])
        for j,detect in [(6,m=='static'),(7,m!='sector')]:
            if detect:
                if test[j,0]>.95: fail.append([n,i,m,'noLeak',j])
            else: check('echoTwin',test[j]-h[j])
    trials[n][0]+=14*N
    trials[n][1]+=sum(x['lost'])
    row = stats.setdefault(str(n)+'-'+m,dict(rows=0,accept=[0]*3,unsafe=[0]*3,
                                                    outside=[0]*3,maxAccepted=0))
    mean,weighted = 0j,0j
    for k,l in product(range(2),repeat=2):
        key = (i,m,k,l)
        if key not in truthmap:
            prob,readout = double(*key)
            diff = [y-x for x,y in readout]
            F = (diff[0]-diff[2]+1j*(diff[3]-diff[1]))/2
            _,raw = double(*key,bounded=False)
            baseline[key] = raw
            dc = np.diff(readout,axis=1)-np.diff(raw,axis=1)
            check('DC',dc+(1/6 if k==l==1 else 0))
            truthmap[key] = prob,readout,F
        prob,readout,F = truthmap[key]
        check('doubleNorm',np.sum(readout,axis=1)-1)
        check('writer',prob-(3 if k==l else 1)/8)
        q = 1/6 if k==l else -.5
        exact = -flip*s*phase
        check('analytic',F-q*exact)
        if flip==-1:
            split = abs(F-truthmap[i,'stable',k,l][2])
            measure['split'].append(split)
            if split<=.02: fail.append([n,i,m,'smallSplit'])
        mean += prob*F
        weighted += prob*(1 if k==l else -1)*F
        error = abs(F-q*complex(*x['center']))
        radii = [abs(q)*v for v in x['radii']]
        row['rows']+=1
        for t,radius in enumerate(radii):
            if radius<=.01:
                row['accept'][t]+=1
                if error>.01: row['unsafe'][t]+=1
                if t==2: row['maxAccepted']=max(row['maxAccepted'],error)
            if error>radius+1e-10: row['outside'][t]+=1
        truth.append([n,i,m,k,l,error,*radii])
    check('unweighted',mean)
    check('weighted',weighted-exact/4)

truthmap,baseline = {},{}
for x in json.load(open('locked.json')):
    n,i,m = x['power'],x['i'],x['mode']
    analyze(x)
for name,row in stats.items():
    n,m = name.split('-')
    if m!='sector' and (row['outside'][2] or row['unsafe'][2]): fail.append([name,'coverage'])
    if m in ('fresh','copy','detune','static','load') and row['accept'][2]: fail.append([name,'unsafeClass'])
if sum(trials[21])>=16508640769: fail.append('cost')
if stats['21-stable']['accept'][2]<12: fail.append('weak')
for j,m in enumerate(('static','load','sector')):
    if stats['21-'+m]['unsafe'][j]<12: fail.append(['missedAttack',m])
json.dump([[*k,p,y,[F.real,F.imag],baseline[k]] for k,(p,y,F) in truthmap.items()],open('direct.json','w'),separators=(',',':'))
json.dump(truth,open('errors.json','w'),separators=(',',':'))
print(json.dumps(dict(fail=fail,trials=trials,stats=stats,checks={k:[len(v),min(v),max(v)] for k,v in measure.items()}),indent=1))
