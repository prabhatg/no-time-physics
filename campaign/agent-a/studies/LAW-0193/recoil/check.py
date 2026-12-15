"""Integer/Fraction verifier. No matrix library, no solver import."""
from fractions import Fraction as R
from math import isqrt
import gzip,json,csv,sys
S=10**10
from trig import face
def root(x):
    m=isqrt(int(x*S*S))
    return R(m,S),R(m+1,S)
def bound(x):
    a,b=min(x),max(x)
    assert 0<a<=b and b-a<R(1,10**7),(float(a),float(b))
    return R(a*S//1,S),R(b*S//1+1,S)
def contact(diag,u):
    lo=0;hi=int(min(diag)*S)
    while hi-lo>1:
        q=(lo+hi)//2
        if sum(u/(t-R(q,S)) for t in diag)<len(diag):lo=q
        else:hi=q
    return R(lo,S),R(hi,S)
def rival(D,E):
    # lower and upper contact for exact rest match
    return [len(v)/sum(1/(a-b) for a in v) for v,b in [(D[0],E[1]),(D[1],E[0])]]
def f(x,upper=False):
    m=-((-x*S)//1) if upper else x*S//1
    assert m>=0
    return f'{m//S}.{m%S:010d}'
def check(data):
    L,d=data['L'],data['d']
    J=range(L);h=R(1,d)
    W=data['W']; w=[R(t,S) for t in data['w']]
    assert len(w)==L and w[0]==1 and all(type(t)==int for t in data['w'])
    for i,t in enumerate(data['w'][1:],1):face(W,min(i,L-i),L,t)
    kap=2*h*h
    delta=sum(h*h/(2*t-1) for t in w)/L
    assert len(data['single'])==L and len(data['pair'])==3
    e=[]
    for k,(x,*y) in enumerate(data['single']):
        assert len(y)==L and min(x,*y)>0 and all(type(z)==int for z in [x,*y])
        e.append(bound([w[k]+delta-h*sum(y)/(L*x)]+[w[q]+w[k-q]-h*x/y[q] for q in J]))
    assert e[0][0]<=1<=e[0][1] and all(a>1 for a,b in e[1:])
    for P,v in enumerate(data['pair']):
        k=P*L//W
        assert all(type(t)==int and t>0 for t in v) and len(v)==L*(L+2)
        X,Y=v[:L],v[L:2*L]
        Z=[v[(q+2)*L:(q+3)*L] for q in J]
        # coordinate of each emission labelled by the outgoing two g momenta
        r=[];cx=[0]*L;cy=[0]*L
        sums=list(map(sum,Z))
        for i in J:
            for j in J:
                q=(k-i-j)%L
                amp=Z[q][i]
                cx[k-j]+=amp;cy[k-i]+=amp
                r.append(w[q]+w[i]+w[j]-(kap*sums[q]/L+h*(X[k-j]+Y[k-i]))/amp)
        for x,c in [(X,cx),(Y,cy)]:
            r.extend(w[i]+w[k-i]+delta-(kap*sum(x)+h*c[i])/(L*x[i]) for i in J)
        E=bound(r)
        # W asymptotic channels, including the self energies
        D=[[a[i][sign]+w[k-i] for i in J] for a in [e] for sign in (0,1)]
        F=[w[i]+w[k-i] for i in J]
        T=tuple(map(min,D))
        lower=min(w[i]+w[j]+w[(k-i-j)%L] for i in J for j in J)-kap
        assert lower>max(T[1],min(F))
        if P==0:
            E0=E;u=rival([F,F],E);z=rival(D,E)
            assert u[0]-R(1,10**10)<R(data['u'],10**12)<u[1]+R(1,10**10)
        I=(contact(F,u[1])[0],contact(F,u[0])[1])
        H=(contact(D[0],z[1])[0],contact(D[1],z[0])[1])
        free=contact(F,kap)
        for name,(a,b),(t,s) in [('live',E,T),('static',I,(min(F),)*2),('matched',H,T),('h0',free,(min(F),)*2)]:
            if P==0:
                if name=='h0':free0=free
                else:assert a<=E0[1] and E0[0]<=b
            c,j=free0 if name=='h0' else E0
            l=t-b;g=s-a
            assert l>0 and g-l<R(1,10**6)
            ideal=root(4+P*P)
            lo=l/(ideal[1]-root(c*c+P*P)[0])
            hi=g/(ideal[0]-root(j*j+P*P)[1])
            assert hi-lo<R(1,10**4)
            if P:
                v2=((a*a-j*j)/(P*P),(b*b-c*c)/(P*P))
                vel=(root(v2[0])[0],root(v2[1])[1])
                assert lo>R(101,100) or hi<R(99,100) or R(99,100)<lo<hi<R(101,100)
                assert vel[1]<R(99,100) or vel[0]>R(101,100) or R(99,100)<vel[0]<vel[1]<R(101,100)
            else:vel=(0,0)
            line=e[k] if name in ('live','matched') else (w[k],w[k])
            vals=[t,s,a,b,l,g,lo,hi,*vel,*line]
            if P:
                wc=w[k]
                speeds=[vel,(root((line[0]**2-1)/(P*P))[0],root((line[1]**2-1)/(P*P))[1]),(root((wc**2-1)/(P*P))[0],root((wc**2-1)/(P*P))[1])]
                ratio=[max(i[a] for i in speeds)/min(i[1-a] for i in speeds)-1 for a in [0,1]]
                ratio[0]=max(0,ratio[0])
                assert ratio[0]>R(1,100) or ratio[1]<R(1,100)
            else:ratio=[0,0]
            vals.extend(ratio)
            yield [W,L,d,P,name,*[f(x,i%2) for i,x in enumerate(vals)],f(delta if name=='live' else 0),f(u[0]),f(z[0])]
data=json.load(gzip.open(sys.argv[1]))
assert [(a['W'],a['L'],a['d']) for a in data]==[(W,n,d) for W in (8,16) for n in (16,32,48,64) for d in (2,4)]
wr=csv.writer(sys.stdout,lineterminator='\n')
wr.writerow('W L invH P rule edgeLo edgeHi pairLo pairHi gapLo gapHi ratioLo ratioHi cLo cHi lineLo lineHi spreadLo spreadHi bareShiftFloor staticUFloor matchedUFloor'.split())
for obj in data:wr.writerows(check(obj))
