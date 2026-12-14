"""Cross-checks and frozen scores. Keep all refinements."""
from kernel import *
from motion import hidden
from quantum import pulse,shape
def num(r,k):return float(r[k])
def maxerr(name,rows,a,b=None):
    e=max(abs(num(r,a)-(num(r,b) if b else 0)) for r in rows)
    print(name,e)
    return e
def refine(name,coord,coarse,fine,keys,cols,eps):
    def subset(x):return {tuple(r[k] for k in keys.split()):r for r in data(name) if r[coord]==str(x)}
    a,b=subset(coarse),subset(fine)
    assert a.keys()==b.keys()
    err=max(abs(num(r,k)-num(b[i],k)) for i,r in a.items() for k in cols.split())
    print(name,coarse,fine,len(a),cols,err)
    assert err<eps
s=data('self');c=data('cross')
assert len(s)==75 and len(c)==50
assert maxerr('self algebra',s,'difference')<1e-6
refine('self','K',192,288,'component w','real imag',1e-6)
assert maxerr('cross',c,'error')<1e-5
assert maxerr('cross static',c,'staticDisp','staticDirect')<1e-5
assert maxerr('cross inertia',c,'inertiaDisp','inertiaDirect')<1e-5
refine('cross','K',192,288,'D w','real imag',1e-5)
for r in s:
    assert abs(num(r,'imag')/num(r,'portImag')-(num(r,'w')/.4)**4)<1.e-10
assert maxerr('interference',data('pairs'),'inferred','direct')<1e-10
refine('shear','n',24,64,'w q','tensor trace',1e-10)
for r in data('shear'):
    if r['w']=='0.0':
        assert abs(num(r,'tensor')-6.4)+abs(num(r,'trace')-16/15)<1.e-10
for e in (0.,.2):
    for w in (.4,.6):
        a,b=[m*(1+e),m*(1-e)]
        C=np.array([[1-e,1,1],[-1-e,1,1],[0,-2*m/hub,1]])
        D=np.array([[1,0,-1],[0,1,-1]])
        assert np.max(abs(C.T@np.diag([a,b,hub])@C-np.diag([2*m*(1-e*e),4.5*m,3.6*m])))<1e-18
        assert np.max(abs(C.T@D.T@np.diag([a,b])@D@C*.16-np.diag([.32*m*(1-e*e),1.62*m,0])))<1e-18
        rows=[r for r in data('directions') if num(r,'e')==e and num(r,'w')==w]
        off,E,H,P,N=rows
        assert num(off,'power')==0 and num(P,'meanCos')>0
        assert abs(num(P,'meanCos')+num(N,'meanCos'))<1e-13
        for r in (P,N):
            assert abs((num(E,'power')+num(H,'power'))/num(r,'power')-1)<1e-12
        if e==.2:
            for l,r in zip(('EE','HH'),(E,H)):
                entry=next(v for v in s if v['K']=='288' and v['component']==l and num(v,'w')==w)
                assert abs(.5*w*m*m*A*A*num(entry,'imag')/num(r,'power')-1)<1e-12
for p,ratio in [(36,6.),(225,663/128),(10,243/8)]:
    assert abs(hidden(.36,sqrt(p/25))/.01-ratio)<1e-11
    print('Z3 pole replay',p,ratio)
for r in data('pairs'):
    assert num(r,'plus')>num(r,'minus')>0
print('Z3 sign replay, isolated norms unchanged and pair difference reverses')
for r in data('driven'):
    assert abs(num(r,'inputPower')/num(r,'channelPower')-1)<1e-10
re=data('release')
assert maxerr('energy',re,'energyError')<1e-9
diff=np.array([num(r,'peakHubGap') for r in re])
assert min(diff)>1e-12 and max(diff)/min(diff)-1<.02
print('peak spread',max(diff)/min(diff)-1)
P=data('phase')
assert maxerr('pulse phase',P,'theta','timePhase')<1e-6
assert maxerr('prefront', [r for r in P if num(r,'T')==1],'theta')<1e-7
for i in (1,2):
    refine('phase','ref',i,3,'D T','theta noise crossNoise',1e-6)
    refine('records','ref',i,3,'D T model thermal','minPT',1e-5)
r=data('records')
assert len(r)==540 and len(P)==30
for test in ('exactTag','noiseOnly','off'):
    assert min(num(t,'minPT') for t in r if t['model']==test)>-1e-12
assert min(num(t,'minPT') for t in r if t['model']=='vacuumPorts' and t['thermal']=='0.0' and t['D']=='4.0' and t['ref']=='3')<-.01
x,b=rule(512)
for a in (0.,.4,2*pi,4*pi,8.,48.,96.,512.):
    assert abs(.5*b@(pulse((x+1)/2)*cos(a*x/2))-shape(a))<1e-12
# Cross-check oscillator noise independently using polar integration instead of Bessel expansion.
from quantum import spec
W=np.array([.001,.4,.6,1.,5.,10.,48.,96.])
I=spec(W)[0]
assert max(abs(W**5*local(W,384,0.)[:,0,3]-I)/np.maximum(1.,I))<1e-8
print('capacity upper bound',max(num(x,'excursionBound') for x in data('capacity')))
print('all numerical gates passed')
# Long-wavelength quadrupole amplitude on z. Endpoints at +/-1 on each axis.
# d(Ixx-Iyy)=8 m A even after smoothing (translation-free perturbation).
for row in data('shear'):
    w=num(row,'w')
    if w>0:
        quad=8*m*A
        expected=-(1-num(row,'q'))*w*w*quad*smear(w)/1000
        assert abs(num(row,'hPlus')/expected-1)<1e-12
print('optical normalization checked against endpoint quadrupole')
# Retrospective mass-budget refinement, independent of which hidden pole is added.
from motion import bath,mass
for K,dk,n in [(96,.04,128),(144,.02,224)]:
    _,B=bath(K,dk,n)
    W=np.diag(mass)-B@B.T
    L=W[1,1]-W[1,0]**2/W[0,0]
    U=L*.16**2/(.01*m*m)
    assert U>9
    print('H budget, U, response infimum',K,L,U,.050625*U/(U-.2))
