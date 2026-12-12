import math, cmath, itertools, json
import numpy as np
def guide(x,u,d):
    z=complex(-x/2,math.sqrt(1-x*x/4))
    return z**(2*d)*(x+u/z)/(x+u*z)
def infer(u,err):
    x=.4
    z=cmath.exp(1j*math.acos(-x/2))
    r=guide(x,u,0)*cmath.exp(1j*err)
    v=x*(1-r)/(r*z-z.conjugate())
    assert abs(v.imag)<1e-12
    return v.real
def cases():
    for u in (1,.25):
        for w in (0,.1,.3,.6,1):
            for mode in ('closed','finite','export'):
                yield (u,w,mode,0,1,0)
        for d,m,t in [(1,1,0),(0,-1,0),(0,1,1)]:
            for mode in ('closed','finite','export'):
                yield (u,.6,mode,d,m,t)
def predict(case,errors=(0,0)):
    u,w,mode,d,m,t=case
    a,b=infer(u,errors[0]),infer(.64,errors[1])
    out=np.zeros((8,9))
    for i,j in itertools.product(range(-1,2),repeat=2):
        x,y=w*i,w*j/2
        f=guide(x,a,d)/guide(y,b,0)
        # Relative amplitude of 10 vs 01. Same-rail events never mix.
        branches={0:np.array([.5,.5],complex)}
        for n in range(8):
            nxt={}
            p=np.array([.25,0,0,.25])
            for h,(l,r) in branches.items():
                for bit,c in enumerate(((l+r)/math.sqrt(2),(l-r)/math.sqrt(2))):
                    p[1+bit]+=abs(c)**2
                    key=(h*2+bit if mode=='export' else h^(bit if mode=='finite' or t else 0))
                    nxt.setdefault(key,np.zeros(2,complex))[bit]+=c*(f if bit else 1)
            branches=nxt
            assert abs(p.sum()-1)<1e-12
            s=(63/64)**(2*n)
            delta=p[1]-p[2]
            row=[*p,0,delta,-m*math.sqrt(20*(2+x)/3)*delta,m*math.sqrt(28*(2+y)/3)*delta,p[2]+p[3]]
            row=np.array(row)*s
            row[4]=1-s
            out[n]+=row*(2-abs(i))*(2-abs(j))/16
    return out
if __name__=='__main__':
    print(json.dumps([[c,predict(c).round(13).tolist()] for c in cases()]))
