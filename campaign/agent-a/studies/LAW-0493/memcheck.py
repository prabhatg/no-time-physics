"""Independent Xu audit of arbitrary-memory projected PMF envelopes."""
import math as m, csv
with open('Xu2a.csv') as src: data=list(csv.reader(src))[1:]
def dot(a,b): return m.fsum(x*y for x,y in zip(a,b))
def subtract(a,b,c): return [x-c*y for x,y in zip(a,b)]
def QR(cols):
    # Householder reflectors, apply to other columns without storing Q.
    Q=[]
    for v in cols:
        v=transform(Q,v)
        v=v[len(Q):]
        v[0]+=m.copysign(m.hypot(*v),v[0])
        mag=m.hypot(*v)
        Q.append([x/mag for x in v])
    return Q
def transform(Q,v):
    v=list(v)
    for i,q in enumerate(Q):
        v[i:]=subtract(v[i:],q,2*dot(q,v[i:]))
    return v
def pmf(n,x):
    # Expand log(x/n)-(x/n-1) to sixth order.
    u=(x-n)/n
    assert abs(u)<.001
    s=n*u*u*(-.5+u*(1/3+u*(-.25+u*(.2-u/6))))
    return m.exp(s-1/(12*n))/m.sqrt(m.tau*n)

def assess(which,weighted,A,k,steps):
    t,y,s=zip(*[(float(t)/1000,float(y),float(s)) for t,y,s in data if round(float(t)/1000)==which])
    z=[(v-(max(t)+min(t))/2)*2/(max(t)-min(t)) for v in t]
    w=[1/e if weighted else 1 for e in s]
    f=m.tau*2.207e-25*9.8*3.9e-6/6.62607015e-34
    cols=[[a*m.cos(j*m.acos(min(1,max(-1,v)))) for a,v in zip(w,z)] for j in range(k)]
    cols.extend([[a*u(f*(v-min(t))) for a,v in zip(w,t)] for u in (m.cos,m.sin)])
    Q=QR(cols)
    r=transform(Q,[a*b for a,b in zip(w,y)])[k:]
    a,b=m.hypot(*r[:2]),m.hypot(*r[2:])
    l=[A*x for x in t]
    start=int(min(l)-12*m.sqrt(min(l)))
    end=m.ceil(max(l)+12*m.sqrt(max(l)))
    h=int(m.sqrt(min(l))/steps)
    blocks=m.ceil((end-start)/h)
    L=S=H=G=0.
    for i in range(blocks+1):
        n=start+i*h
        z=transform(Q,[q*pmf(n,x) for q,x in zip(w,l)])[k:]
        weight=(h+1)/2 if i in [0,blocks] else h
        L+=weight*m.hypot(*z)
        S+=weight*abs(dot(r[:2],z[:2]))/a
        H+=weight*abs(dot(r[2:],z[2:]))/b
        G+=weight*m.hypot(*z[2:])
    e=m.fsum(w)*(1e-9+h*h*m.sqrt(2)/(8*min(l)))
    eps=L+e
    deg=len(t)-k-2
    tail=lambda q:min(1,1008*(1+max(0,q)**2)**(-deg/2))
    crude=tail((a-eps)/(b+eps))
    sharp=tail((a-S-e)/m.sqrt(b*b+2*b*(H+e)+(G+e)**2))
    return crude,sharp,eps,a,b,S+e,H+e,G+e

if __name__=='__main__':
    print('sec W A m steps frozen1008 directional1008 eps normA normB S H G')
    for which in (5,10):
        for W in (0,1):
            for B in (2.589e9,5.178e9):
                for k in (5,6,7,8,9):
                    for steps in ((32,128) if k==6 else (32,)):
                        x=assess(which,W,B,k,steps)
                        if B==2.589e9 and which==5 and steps==32 and k==6:
                            assert abs(x[0]/(1.18305e-8 if W else 2.71006e-6)-1)<1e-5
                        if B==5.178e9 and k==6: assert x[1]<.0024
                        print(which,W,int(B),k,steps,' '.join('%.7g'%a for a in x))
