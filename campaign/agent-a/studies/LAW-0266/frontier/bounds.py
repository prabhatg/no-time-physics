"""Continuous gauge response bound. Inputs and validated fixed-threshold flow from LAW-0264."""
import sys
sys.path.insert(0,'..')
from interval import A,pi,coeff,rhs,step,X
from gauge import run
from math import ceil

lo=A(30000)
hi=A(200000)
L=A(1100)
R=A('91.19')
start=A('10e14')
stop=A('5e16')
end=A('2.435e18')
tag='DUUQQL'
def show(k,*xs):print(k,*[x.str(10) for x in xs])
def range0(x):return A(0).union(x)
def hull(rows):
    out=rows[0]
    for row in rows[1:]:out=[a.union(b) for a,b in zip(out,row)]
    return out
def advance(key,v,dt):
    # Ensure all points stay in a short tube (positive 4th component is inverse yt squared)
    tube=[x+A(0,'0.22') for x in v]
    assert all(x>0 for x in tube)
    h=range0(dt)
    points=[x+h*f for x,f in zip(v,rhs(key,tube))]
    assert all(p.lower()>t.lower() and p.upper()<t.upper() for p,t in zip(points,tube))
    assert min(x.lower() for x in points[:3])>5
    return step(key,v,dt,6),points
def span(key,x,dt):
    n=ceil(float(dt)*10)
    for _ in range(n):
        x,points=advance(key,x,dt/n)
        if key in ('','L'):assert points[0]>points[1]
    return x
def profile(spec,inputs=X):
    x=list(map(lambda y:A(str(y)),inputs))
    x=span('',x,(L/R).log())
    x=span('L',x,(lo/L).log())
    left,right=x,x
    startmass=lo
    for stage,finish in enumerate([hi,start,stop,end]):
        t=(finish/startmass).log()
        n=ceil(float(t)*10)
        for i in range(n):
            h=t/n
            left,lv=advance(spec,left,h)
            right,rv=advance(spec if stage else 'L',right,h)
            v=hull([lv,rv])
            if spec=='DDDQQL':
                assert v[0]>v[1], (stage,i,v)
                continue
            if stage<=1:assert v[0]>v[1], (stage,i,v)
            if stage==3:assert v[0]<v[1]
            if stage==2:
                y=rhs(spec,v)
                assert y[0]<y[1]
            if stage<=2:yield h,v,stage
        startmass=finish
def dot(a,x):return sum(e*q for e,q in zip(a,x))
def jump(letter,x):
    a,b,_,_=coeff(letter)
    c,d,_,_=coeff('')
    z=[1/t for t in x[:3]]
    return [f-g+dot([i-j for i,j in zip(r,s)],z) for f,g,r,s in zip(c,a,d,b)]+[A(0)]
def jac(key,x):
    _,b,c,t=coeff(key)
    # derivatives in inverse gauge couplings and log y_t^2.
    return [[-v/r**2 for r,v in zip(x,row)]+[d/x[3]] for row,d in zip(b,c)] + [[v/r**2 for r,v in zip(x,t)]+[9/(16*pi*pi*x[3])]]
def push(J,h,v):
    # solution of S'=J(t) S, enclose all matrix entries independently throughout the step
    tube=[e+A(0,'.01') for e in v]
    for i in range(2):
        r=[e+range0(h)*dot(row,tube) for e,row in zip(v,J)]
        assert all(p.lower()>t.lower() and p.upper()<t.upper() for p,t in zip(r,tube))
        if i==0:tube=[p+A(0,'.000001') for p in r]
    return [e+h*dot(row,tube) for e,row in zip(v,J)],r
def derivatives(inputs=X):
    assert list(profile('DDDQQL',inputs))==[]
    print('DDDQQL fails: no x1=x2 under mass cap')
    rows=list(profile(tag,inputs))
    onset=hull([x for h,x,stage in rows if not stage])
    s=[jump(j,onset) for j in 'DUQ']
    values=[]
    for h,x,stage in rows:
        J=jac(tag,x)
        if not stage:
            J=[hull([a,b]) for a,b in zip(J,jac('L',x))]
            h=range0(h)
        pairs=[push(J,h,v) for v in s]
        s=[e for e,_ in pairs]
        if stage==2 and not (x[0]>x[1] or x[1]>x[0]):
            b=rhs(tag,x)
            r=(b[2]-b[0])/(b[0]-b[1])
            values.append([w[2]-w[0]-r*(w[0]-w[1]) for _,w in pairs])
    result=hull(values)
    for j,v in zip('DUQ',result):show('dGap_dlog'+j,v.lower(),v.upper())
    return result
def price(d,u,q):
    return (3*d**4+6*u**4+12*q**4+2*L**4)/(16*pi**2)
def certify(D,epsilon,inputs,grad):
    d=A(D)
    u=A('1.128')*d
    masses=[d,u,u,lo,lo,L]
    t,g,x,_=run(tag,list(map(float,masses)),inputs)
    y=list(map(lambda n:A(str(n)),inputs))
    last=R; spec=''
    for m in sorted(masses,key=float):
        if m is last:continue
        y=span(spec,y,(m/last).log())
        spec+=''.join(j for v,j in zip(masses,tag) if v is m)
        last=m
    assert sorted(spec)==sorted(tag)
    lower=A(str(t))*A('.99999999')
    upper=A(str(t))*A('1.00000001')
    y=span(spec,y,(lower/last).log())
    stopx=step(spec,y,(upper/lower).log(),6)
    assert lower>A(10)**A('15.5') and y[0]>y[1] and stopx[0]<stopx[1]
    dy=(upper/lower).log()
    rhs0=rhs(spec,step(spec,y,range0(dy),6))
    gap=y[2]-y[0]+range0(dy)*(rhs0[2]-rhs0[0])
    assert abs(gap)<epsilon
    ref=price(d,u,lo)
    show('pass D U Q low high gapLo gapHi A',d,u,lo,lower,upper,gap.lower(),gap.upper(),ref)
    gd,gu,gq=grad
    assert gd>0 and gu>0 and gq<0
    tau=4*(3*d**4+6*u**4)/(16*pi*pi*A('.635'))
    def penalty(m,r):
        cost=3*m**4/(16*pi**2)
        def peak(s):
            z=tau*s/(4*cost)
            return cost*(z*z.log()-z+1)
        return peak(r.lower()).max(peak(r.upper()))
    cost=penalty(d,gd)+2*penalty(u,gu)
    bound=ref-tau*(gap+epsilon)-cost
    if D=='104348.77':
        target=A('9.6071674847e18')
        epsmin=-gap+(ref-target-cost)/tau
        show('A_target A_witness gapAbsLower gapAbsUpper',target,ref,epsmin.lower(),(-gap).upper())
        assert ref<target and epsmin>A('.0539') and -gap<A('.054012')
    assert bound<3*hi**4/(16*pi*pi)
    show('epsilon tau globalLower upper',epsilon,tau,bound.lower(),ref.upper())
    return bound,ref
if __name__=='__main__':
    adverse=(58.95,29.62,8.37,1.)
    favourable=(59.05,29.52,8.57,1.)
    for inputs,d1,d2 in [(X,76658,111837),(adverse,108940,None),(favourable,None,78678)]:
        print('initial',*inputs)
        gr=derivatives(inputs)
        if inputs==X:certify('104348.77',A('.05402'),inputs,gr)
        for e,d in [('.25',d1),('.01',d2)]:
            if d:
                bound,ref=certify(d,A(e),inputs,gr)
                if inputs==X:
                    assert ref<bound*A('1.002')
                if inputs==adverse:assert bound>A('1e19')
                if inputs==favourable:assert ref<A('3.2e18')
