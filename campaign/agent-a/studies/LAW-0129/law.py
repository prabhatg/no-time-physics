"""Independent scalar spectra, exact moment witnesses and work ledger."""
import csv
from fractions import Fraction as Q
from math import sin,pi,sqrt,cos
import numpy as np
def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def check(a,b=0,tol=1e-9):
    err=float(np.max(abs(np.asarray(a)-b)))
    assert err<tol,err
    return err
def P(n,x):
    # P_n=(1-cos nθ)/(1-cos θ); second differences 2 cos nθ
    a,b=0,1
    for _ in range(abs(n)):a,b=b,2+(x-2)*b-a
    return a
def mixture(atoms):
    assert sum(w for w,x in atoms)==1
    return lambda n:sum(w*P(n,x) for w,x in atoms)
def cyc(N):return lambda n:(sin(pi*(n%N)/N)/sin(pi/N))**2
laws={'diffusion':lambda n:n*n,
 'nonlinear128':lambda n:Q(n*n*(3+(4-n*n)**2),12),
 'cyclic128':lambda n:((n+2)%5-2)**2,
 'subordinated':lambda n:(sqrt(1+n*n)-1)/(sqrt(2)-1),
 'jumpLow':mixture([(Q(1,5),0),(Q(4,5),Q(5,2))]),
 'jumpHigh':mixture([(Q(4,5),Q(3,2)),(Q(1,5),4)]),
 'nearLow':mixture([(1,Q(399,100))]),
 'nearHigh':mixture([(Q(1,400),0),(Q(399,400),4)])}
for N in [5,16,64,256,1024]:laws['cycle'+str(N)]=cyc(N)
def run():
    data=[];ledger=[];tests=[]
    for name,f in laws.items():
        check(float(f(1)),1);check(float(f(0)),0)
        r,u=float(f(2)),float(f(3))
        ok=(r-1)**2-1e-10<=u<=1+2*r+1e-10 and 0<=r<=4
        assert ok==(name not in ['nonlinear128','cyclic128'])
        if ok:
            for n in range(1,17):
                y=n*n-float(f(n));d=4-r
                assert (n*n//4)*d-1e-8<=y<=n*n*(n*n-1)*d/12+1e-8
                D=float(f(n+2)+2*f(n-1)-3*f(n))
                assert -6-1e-8<=D<=6+1e-8 and 6-D<=(2*n*n+(n+1)**2)*d+1e-8
        inc=[float(f(n)-f(n-1)) for n in (1,2,3,4)]
        data.append(dict(law=name,f2=r,f3=u,f4=float(f(4)),D1=inc[0],D2=inc[1],D3=inc[2],
            D4=inc[3],necessaryTest=ok,match2=abs(inc[1]-3)<=.01,match3=abs(inc[2]-5)<=.01))
        for sign in [1,-1]:
            for n in (1,2,3):
                # Two material endpoint energies, calibrated gap .25 at each endpoint.
                before=sign*(n-1);after=sign*n
                work=float(f(after)-f(before))
                link=((after+2)%5-2) if name=='cyclic128' else after
                if name.startswith('cycle'):
                    N=int(name[5:]);link=(after+N//2)%N-N//2
                for direction in [1,-1]:
                    material=.5*direction;contact=.03125*(after-before)*direction
                    field=direction*work
                    source=-(material+contact+field)
                    check(material+contact+field+source)
                    ledger.append(dict(law=name,sign=sign,unit=n,direction=direction,
                        fluxAtHighStep=link,material=material,contact=contact,field=field,source=source))
    for N in [5,16,64,256,1024]:
        f=cyc(N)
        check(f(N),0)
        tests.append(dict(N=N,deficit=4-f(2),third=f(3)-f(2),atN=f(N),diffusion=N*N))
    save('laws',data);save('ledger',ledger);save('wrap',tests)
    for n in range(1,4):
        assert laws['jumpLow'](n)==laws['jumpHigh'](n)
    assert [f(4) for f in [laws['jumpLow'],laws['jumpHigh']]]==[Q(1,2),Q(7,2)]
    print('laws',len(data),'transfers',len(ledger),'fourth-energy witnesses',Q(1,2),Q(7,2))
    group=[]
    # Character traces using all weights. Leading deficit from 1-cos(2mθ).
    for a in range(1,41):
        value=Q(sum(m*m for m in range(-a,a+1,2)),a+1)
        assert value==Q(a*(a+2),3)
        group.append(dict(twiceSpin=a,dimension=a+1,ratio=value))
    save('spin',group)
    # Bochner test on modes 0...3 with the normalized kernel at small width.
    rows=[]
    for name,f in laws.items():
        mat=np.array([[float(f(i-j)) for j in range(4)] for i in range(4)])
        for s in [1e-3,.01,.1]:
            lo=np.linalg.eigvalsh(np.exp(-s*mat))[0]
            if name in ('nonlinear128','cyclic128') and s==.001:assert lo< -1e-6
            if name not in ('nonlinear128','cyclic128'):assert lo> -1e-10
            rows.append(dict(law=name,width=s,minGram=lo))
    save('positivity',rows)
    print('character checks',len(group),'finite positivity tests',len(rows))
if __name__=='__main__':run()
