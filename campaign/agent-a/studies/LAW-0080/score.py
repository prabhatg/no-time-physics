import numpy as np, json, cmath
from itertools import product
from apparatus import issue
from pathlib import Path
def E(t):return cmath.exp(1j*t)
def enc(x):
    if isinstance(x,complex):return [x.real,x.imag]
    raise TypeError
cases=json.loads(Path('predictions.json').read_text())
rows=[]
tol=1e-11
err=low=corner=branch=0.
eps=1e-5
delta=2*eps+eps**2
for item in cases:
    case=item['case']
    a,b,h,m,k,r,c,n=case
    t=a+b
    pred={key:complex(*x) if isinstance(x,list) else x for key,x in item['expected'].items()}
    raw=issue(case)
    moment=dict(clean=1,dark=0,bath=1/16)[m]+9*r/16*E(2*np.pi*k/3)
    revised=(1-(E(t-c)*moment).real)/2
    def audit(q):
        return max(q['check'],*(abs(q[v]-pred[v]) for v in ['A','C','S','D','H2','H1','failPair','failA','failB']),
          abs(q['failC']-pred['failA']),abs(q['failRival']-pred['failB']),
          *(abs(z-w) for f,want in zip(q['flags'],[[pred['X'],0],[revised,0]]) for z,w in zip(f,want)),
          *(abs(v-z) for v,z in zip(q['branches'],[1,pred['C'],pred['A'],pred['S']])))
    err=max(err,audit(raw))
    low=max(low,audit(issue(case,np.complex64)))
    x,y,s,B,Q=[raw[key] for key in ['A','C','S','H2','H1']]
    F=raw['flags'][1][0]
    # Use only isolated, sum and known settings as operational inputs.
    u=E(3*t+c)*s.conjugate()
    v=E(t-c)*s
    err=max(err,abs(u-B),abs(v-Q))
    independent=E(3*t)*(x*y).conjugate()
    bound=2*h*h*F**.5+abs(s-x*y)
    assert abs(B-x*y)<=bound+tol
    failed=[]
    for i,j in product(range(3),repeat=2):
        if not raw['table'][i][j]: continue
        l=E(a+2*np.pi*i/3)*E(b+2*np.pi*j/3)
        pair=l*E(c)
        big=E(2*(t+2*np.pi*(i+j)/3))
        branch=max(branch,abs(big-l)-2*F**.5-abs(pair-l))
        if abs(big-l)>2*F**.5+abs(pair-l)+tol:failed.append([i,j])
        conditional=abs(big-pair)**2/4
        assert abs(big-l)<=2*conditional**.5+abs(pair-l)+tol
    refusal=min(abs(x),abs(y),abs(s),abs(raw['branches'][0]))<.02
    assert refusal==pred['refuse']==(m=='dark' or h==0)
    ratio=limit=None
    if not refusal:
        ratio=s/(x*y)
        limit=delta*(1+abs(ratio))/(abs(x*y)-delta)
        for dx,dy,ds,d0 in product([eps,-eps,eps*1j,-eps*1j],repeat=4):
            e=abs((s+ds)*(1+d0)/((x+dx)*(y+dy))-ratio)
            corner=max(corner,e/limit)
        for dt,dc in product([-2*eps,2*eps],[-eps,eps]):
            assert abs(E(3*(t+dt)+c+dc)*(s+eps).conjugate()-B)<=8*eps+tol
    if r:
        assert abs(B-independent)>.1
        assert abs(abs(B-independent)-h*h*r*9/16)<tol
    else: assert abs(B-independent)<tol
    if k: assert abs(B-Q)>.25
    else: assert abs(B-Q)<tol
    if c:assert abs(s-x*y)>.03
    echo=raw['echo']
    assert len(echo['tags'])/2==echo['span']==pred['span']
    if n==5:
        assert raw['fold']['tags']==echo['tags'] and echo['span']-raw['fold']['span']==2
    rows.append(dict(case=case,data=raw,flagError=abs(F-pred['X']),revisedX=revised,failedBranches=failed,ratio=ratio,ratioLimit=limit,refuse=refusal,
      fromSumH2=u,fromSumH1=v,independentH2=independent,miss=abs(B-independent),
      literalError=abs(B-x*y),split=abs(B-Q),bound=bound))
assert err<tol and low<2e-6 and corner<=1
for row in rows:
    a,b,h,m,k,r,c,n=row['case']
    if not r:continue
    base=next(z for z in rows if z['case']==[a,b,h,m,0,0,0,n])
    for name in ['A','C','D','failPair','failB']:
        assert np.max(np.abs(np.array(row['data'][name])-base['data'][name]))<tol
    if a+b==0 and k==1:
        other=next(z for z in rows if z['case']==[a,b,h,m,2,r,c,n])
        assert np.max(np.abs(np.array(row['data']['flags'])-other['data']['flags']))<tol
        assert abs(row['data']['H2']-other['data']['H2'])>.25
def extent(items,key):
    vals=[z[key] for z in items]
    return [min(vals),max(vals)]
corr=[z for z in rows if z['case'][5]]
splits=[z for z in corr if z['case'][4]]
valid=[z for z in rows if not z['refuse']]
result=dict(rows=len(rows),unique=len(set(tuple(z['case']) for z in rows)),refused=len(rows)-len(valid),
   correlated=len(corr),independenceError=extent(corr,'miss'),discriminating=len(splits),
   chargeSplit=extent(splits,'split'),literalFailures=sum(z['literalError']>.001 for z in valid),
   ratioLimit=extent(valid,'ratioLimit'),maxCornerFraction=corner,
   flagMisses=sum(z["flagError"]>tol for z in rows),worstFlag=max(z["flagError"] for z in rows),
   branchMissRows=sum(bool(z["failedBranches"]) for z in rows),correctedMaxAbsolute=err,reducedPrecision=low,branchExcess=branch)
print(json.dumps(result,indent=2))
Path('records.json').write_text(json.dumps(rows,default=enc,indent=1)+'\n')
