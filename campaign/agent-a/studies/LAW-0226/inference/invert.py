"""Data-only sign tests and projected-pair inverse, quadratic null family."""
from flint import arb as A, fmpq as Q, fmpq_poly as P, ctx
import csv,sys
from math import comb
ctx.prec=220
def show(x):
    if x is None:return 'no-positive-ratio'
    return '%.10g..%.10g'%(float(x.lower()),float(x.upper()))
def sign(positive,negative,missing):
    assert min(positive,negative,missing)>=0
    n=positive+negative
    if n==0:return A(0,1)
    y=A(positive)/n
    def kl(p):
        return ((positive*(y/p).log() if positive else 0)
               +(negative*((1-y)/(1-p)).log() if negative else 0))
    def end(b):
        i,o=y,A(b)
        if n*b==positive:return o
        for _ in range(80):
            p=(i+o)/2
            k=kl(p)
            if k>7:o=p
            elif k<7:i=p
            else:break
        return o
    return 2*end(0).union(end(1))-1
def clip(x,l,r):
    lo=max(x.lower(),A(l));hi=min(x.upper(),A(r))
    if lo>hi:raise ValueError('inconsistent channel')
    return lo.union(hi)
def f(D,d):
    if D.is_zero():return A(0)
    u=d*D.sqrt()
    return 2*u*u.bessel_j(1)/(d*d)
def tail(y,d):
    # Inverse on [0,2]. Clamp to outer range. No exclusion based on this alone.
    def end(t,right):
        l=A(0);r=A(2)
        for _ in range(78):
            m=(l+r)/2
            if f(m,d)<t:l=m
            elif f(m,d)>t:r=m
            else:break
        return r if right else l
    return end(y.lower(),False).union(end(y.upper(),True))
def gain(t):return t/3+4*t*t/15
def ratio(x,y):
    if not (x>0 and y>0):return None
    return x/y
def infer(cells,T=None,sharp=False):
    vals=[]
    for i,(d,(a,n,q)) in enumerate(cells):
        t=clip(1-1/(2*clip(a,'0.5',Q(2,3))),0,Q(1,4))
        if T is not None:
            t=t.intersection(T[i])
        v=tail(2*(1-t)*q,d)-tail(2*(1-t)*n,d)
        if sharp and q>n and n>0 and 2*(1-t)*q<f(A(2),d):
            delta=lambda a:tail(2*a*q,d)-tail(2*a*n,d)
            v=delta(1-t.lower()).union(delta(1-t.upper()))
        vals.append((t,v))
    (a,u),(b,v),(_,w)=vals
    return ratio(gain(b)-gain(a),v-u),ratio(b*b/5,v-4*w)
def info():
    import numpy as np
    from scipy.special import j1,j0
    gradients=[]; var=[]; old=[];means=[]
    for i,(t,d) in enumerate([(1/16,.5),(3/16,.5),(3/64,.25)]):
        V=gain(t)-d*d/24
        D=1-2*t/3+t*t/5
        a=1/(2*(1-t))
        dt=np.zeros(9);dt[3*i]=1/(2*a*a)
        dv=np.zeros(9)
        means.append(a)
        for j,S in enumerate([D,D+V]):
            z=d*np.sqrt(S)
            b=2*z*j1(z)/(d*d)
            means.append(a*b)
            scale=(2*j-1)/(a*j0(z))
            dv[3*i]-=b*scale
            dv[3*i+1+j]+=scale
        gradients.append((dt,dv))
    eta=.7
    for i,m in enumerate(means):
        var.append((1-m*m)/eta)
        old.append((1-eta*m*m)/eta)
        print('channel mu, CR*N, prior var*N, excess factor',i,*(f'{x:.9g}' for x in (m,var[-1],old[-1],old[-1]/var[-1])))
    (a,u),(b,v),(_,w)=gradients
    gp=lambda t:1/3+8*t/15
    for name,g in [('switch',(gp(3/16)*b-gp(1/16)*a-v+u)/.05),
                   ('nested',(2*(3/16)/5*b-v+4*w)/((3/16)**2/5))]:
        print(name,'local K CR sd, prior asymptotic sd',*(f'{np.sqrt(g**2@s)/1e6:.9g}' for s in (var,old)))
def data(path):
    table={}
    with open(path) as stream:
        for row in csv.DictReader(stream):
            assert row['repetition']=='0'
            key=row['mode']
            k=(row['s'],row['width'],int(row['channel']))
            table.setdefault(key,{})[k]=sign(*(int(row[u]) for u in ('positive','negative','missing')))
    for label,results in table.items():
        cells=[]
        for s,d in [('0.25','0.5'),('0.75','0.5'),('0.75','0.25')]:
            channels=[results[s,d,j] for j in range(3)]
            cells.append((A(d),channels))
            print(label,s,d,*map(show,channels))
        print(label,'switch and two-width outer intervals',*map(show,infer(cells)))
        print(label,'exploratory common gain',*map(show,infer(cells,sharp=True)))
        yield cells
if __name__=='__main__':
    info()
    attempts=list(data(sys.argv[1] if len(sys.argv)>1 else 'signs.csv'))
    for p,n in [(0,0),(1,0),(0,1),(30,70)]:
        print('endpoint',p,n,show(sign(p,n,100)))
