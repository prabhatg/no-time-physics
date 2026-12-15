"""Small strips of the positive pure face transfer. Energy in inverse step units."""
from math import asinh, log
from functools import reduce
import numpy as np
import z3 as z
a=8*asinh(.05)
print('unit coefficient %.12f'%a)
for d in [0,1,2]:
    print('paired',d,'upper %.10f'% (2*d*a))

def base(length,k,spatial=True):
    j=np.arange(-k,k+1)
    idx=np.indices((len(j),)*length).reshape(length,-1).T-k
    t=np.arange(4096)*(2*np.pi/4096)
    # Scale by a constant independent of the state and the insertion.
    b=np.fft.fft(np.sqrt((np.cosh(a)-1)/(np.cosh(a)-np.cos(t)))).real/len(t)
    f=b[j[:,None]-j[None,:]] if spatial else np.eye(len(j))
    B=reduce(np.kron,[f]*length)
    ends=np.abs(idx[:,0])+np.abs(idx[:,-1])
    static=ends+np.abs(np.diff(idx,axis=1)).sum(axis=1)+np.abs(idx).sum(axis=1)
    def spectrum(path):
        twist=np.zeros(length,int); twist[:path]=1
        cost=static+np.abs(idx+twist).sum(axis=1)
        eig,V=np.linalg.eigh((B*np.exp(-a*cost))@B)
        assert eig[0]>0
        return -np.log(eig),V
    return spectrum,idx

def paired(k,spatial=True):
    sp,idx=base(2,k,spatial)
    H,U=sp(0)
    data=[]
    for d in range(3):
        h,V=sp(d)
        w=abs(V.T@U[:,-1])**2
        excitation=h-H[-1]
        floor=2*excitation[-1]
        mean=2*w@excitation
        var=2*(w@(excitation**2)-(mean/2)**2)
        assert abs(w.sum()-1)<1e-12 and -1e-10<floor<=mean+1e-10<=2*a*d+2e-10
        if d>0:assert floor>0
        if not spatial:assert abs(mean-2*a*d)<1e-10
        if not d:assert abs(mean)<1e-10
        print('spatial',int(spatial),'K',k,'d',d,'static %.10f work %.10f var %.10f'%(floor,mean,var))
        data.append(mean)
    return np.array(data)

paired(3,False)
rows=[paired(k) for k in [3,5,7,9]]
print('paired mean last change below .01',bool(abs(rows[-1]-rows[-2]).max()<.01))
def locality(k):
    sp,x=base(3,k)
    h,U=sp(0)
    i=np.flatnonzero(np.all(x==0,axis=1))[0]
    out=[]
    for y in [(1,0,1),(1,1,1),(1,0,-1)]:
        j=np.flatnonzero(np.all(x==y,axis=1))[0]
        v=(U[i]*h)@U[j]
        out.append(v)
    print('K',k,'max H %.6g'%h.max(),'matrix',*(('%.10g'%v) for v in out))
    return np.array(out)

a1,a2,a3,a4=[locality(k) for k in [1,2,3,4]]
print('above threshold',*(bool(x>1.e-7) for x in abs(a4)))
print('relative change below 1%',*(bool(x<.01) for x in abs((a4-a3)/a4)))
print('Z3',z.get_version_string())
def check(name,*args,goal=z.unsat):
    s=z.Solver();s.add(*args)
    status=s.check()
    assert status==goal
    print(name,status)
x,y,b,c,d,f,g=z.Reals('x y b c d f g')
check('translation absolute bound', z.Abs(z.Abs(x+y)-z.Abs(x))>z.Abs(y))
check('two-step old work excluded',x>0,x<2/5,y<=4*x,y>=z.Q(5080221,946688))
check('battery ledger',b==x+y+c+d, x+y+d!=b-c)
check('recoil equal flat',8*x==1,8*y==1,2*x!=2*y)
check('alternating lapse mismatch',800*x==101,800*y==99,200*(2*x-2*y)!=1)
check('density ambiguity',x+y==b,c+d==b,x-y!=c-d,x==1,y==0,c==0,d==1,goal=z.sat)
