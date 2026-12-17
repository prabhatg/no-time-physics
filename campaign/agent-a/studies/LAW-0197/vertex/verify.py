"""Independent held-ray closed forms and ordered path-pair verifier."""
from flint import fmpq_mat as Mat,fmpq as Q,arb as A,ctx
from itertools import product
from csv import DictReader
import json,sys
ctx.prec=192
def predictions(path):
    rows={}
    pi=A.pi()
    Z=5*pi/8
    s=2*(1-(Z/2).cos())+2-A(2).sqrt()
    e=4*(1-Z.cos())
    f=4*e**2*(4-2*Z.cos())/9
    d=e*s/8
    assert (4*Z).cos().contains(0)
    for row in DictReader(open(path)):
        w,l,P=[int(row[k]) for k in ('W','L','P')]
        model=row['model']
        assert l%w==l%32==0
        a=2*pi/w
        b=a*P/2
        B=(2+b.cos())*(2+(Z/2).cos())*(2+A(2).sqrt()/2)/27
        eps=((2+a.cosh())/B-2).acosh()
        J=b.sin()*(eps.cosh()+2)/((2+b.cos())*eps.sinh())
        O=((A(5)/2).acosh()**2+(9/(2+Z.cos())-2).acosh()**2).sqrt()/a
        x=1+s/4
        y=1-s/4
        cd=[(m+n*d)**2 if model=='reference' else m*m+d*d for m,n in product((x,y),(1,-1))]
        mu=sum(cd)/4
        assert abs(mu-(1+(s/4)**2+d*d))<A('1e-30')
        pp=sum(i*i for i in cd)/(4*mu*mu)
        m=(a.cosh()-1)/2
        seagull=a*m*f/(2*B*eps.sinh())
        fourth=3*a**4*(m*f/(m*2+3))**2
        assert fourth>A('.048') and seagull>A('.32')
        h=J*J/(O*O)
        vals=[eps,J,O,*cd,h*cd[0],h*mu,pp,seagull,fourth]
        assert len(row)==16
        for k,z in zip(list(row)[4:],vals,strict=True):
            assert abs(z*10**16-int(row[k]))<A(1)/2,(k,z,row[k])
        key=w,l,P,model
        assert key not in rows
        rows[key]=vals
    assert set(rows)==set(product([8,16],[32,64],[0,2,4],['reference','translated']))
    for key in product((8,16),(32,64),(0,2,4)):
        c,t=(rows[key+(model,)] for model in ('reference','translated'))
        assert abs(c[8]-t[8])<A('1e-25')
        if key[-1]==0:
            assert c[7].contains(0) and t[7].contains(0)
        else:
            assert c[7]>0 and A('.51')<t[7]/c[7]<A('.511')
            assert t[9]/c[9]<A('.53')
    print('24 held rows and 288 directed ticks')
    print('P=2,4 common exchange ratio', (t[7]/c[7]).str(12),'repeat ratio',(t[9]/c[9]).str(12))
def commute(A,B):return A*B-B*A
def zero():return Mat(18,18)
def add(M,x,y,k,t):
    # Complex i^k times real t on a 2 x 2 real block.
    a,b=[(1,0),(0,1),(-1,0),(0,-1)][k%4]
    M[2*x,2*y]+=t*a;M[2*x,2*y+1]-=t*b
    M[2*x+1,2*y]+=t*b;M[2*x+1,2*y+1]+=t*a
def packed(vals):
    T=zero()
    assert len(vals)==81
    for n,(re,im) in enumerate(vals):
        add(T,n//9,n%9,0,Q(*re));add(T,n//9,n%9,1,Q(*im))
    return T
def check(path):
    def idx(x,z):return 3*((x%6)//2)+(z%6)//2
    unit=zero()
    for n in range(9):add(unit,n,n,0,1)
    F=zero();add(F,0,0,0,1)
    K=zero();add(K,0,0,1,1)
    def norm(A):return sum(t*t for t in A.entries())/2
    data=json.load(open(path))
    for flux,row in zip([0,1],data,strict=True):
        H,J,D,G=map(packed,row)
        H0=unit*Q(5,2); J0=zero();Y=zero();C=zero();D0=zero()
        for x,z in product(range(6),repeat=2):
            paths=[]
            if x%2==0 and z%2==0:
                k=int(x==z==0)*flux
                i,j=idx(x,z),idx(x+2,z)
                add(D0,i,j,k,Q(1,2));add(D0,j,i,-k,Q(-1,2))
            for a,b in product((-1,1) if x%2 else (0,),(-1,1) if z%2 else (0,)):
                end=idx(x+a,z+b)
                # Only a horizontal step can meet either marked edge.
                for zh in [z,z+b] if a and b else [z]:
                    start=(x+min(a,0))%6
                    w=a if zh%6==0 else 0
                    paths.append((end,flux*w*(start==0),w*(start==1)))
            t=-Q(2**(x%2+z%2),6*len(paths)**2)
            for (i,u,n),(j,v,m) in product(paths,repeat=2):
                g=int(j==0)-int(i==0)
                add(H0,i,j,v-u,t)
                add(J0,i,j,v-u+1,t*(m-n))
                add(Y,i,j,v-u+1,t*g)
                add(C,i,j,v-u+2,t*(m-n)*g)
        assert H==H0 and D==D0 and J==J0 and G*H==H*G==unit
        assert Y==commute(H,K) and C==commute(J,K)
        orders=[G*J*G*Y*G,G*Y*G*J*G,-G*C*G]
        assert sum(orders,zero())==commute(K,G*J*G)
        assert all(norm(k)>0 for k in orders)
        curv=G*C-G*J*G*Y
        assert sum(curv[i,i] for i in range(18))==0
        force=F*commute(H,D)
        div=commute(H,F)*D-commute(D,F)*H
        assert force+div==H*F*D-D*F*H
        assert (norm(force)>0)==(flux==1)
        print('phase i^',flux,'residual squares AB BA contact force',*[str(norm(m)) for m in orders+[force]])
if __name__=='__main__':
    predictions(sys.argv[1])
    check(sys.argv[2])
