from star import A,grid,dot,tick,product
def trial(n,R,N):
    a=1/A(N) if N else A(0)
    h=1/A(n)
    d=a.tanh()**2
    M=n*R
    def band(t):
        e=(1+dot(t,t)).sqrt()
        if not N:return e,e
        b=sum(1-(a*z).cos() for z in t)
        s=sum((a*z).sin()**2 for z in t)
        c=(((1-d)*(1+s)+d*b*b).sqrt()-d*b)/(1-d)
        assert c>b
        return e,c.acosh()/a
    weight=(h/(2*A.pi()))**3/16
    def diff(P):
        p=(A(0),A(0),A(P)/2)
        e,w=band(p)
        tr=bl=ga=A(0)
        for t in product(grid(M),repeat=3):
            if not 0<dot(t,t)<=M*M:continue
            k=tuple(h*z for z in t)
            K=tuple(2*(a*z/2).sin()/a for z in k) if N else k
            ds=dot(K,K)
            om=2*(a*ds.sqrt()/2).asinh()/a if N else ds.sqrt()
            Z=a*om/(a*om).sinh() if N else A(1)
            r=tuple(x-y for x,y in zip(p,k))
            l,v=band(r)
            S=1-(1+dot(p,K)*dot(r,K)/ds)/(e*l)
            assert S>0 and S<2 and v+om>w
            J=weight*Z*((w/e+v/l)/2)**2/om
            tr-=J*S/(v+om-w)
            bl+=J*(2-S)/(v+om+w)
            ga+=weight*(1+dot(p,r))/(ds*e*l)
        return e,tr,bl,ga
    _,x,y,z=diff(0)
    print("config",n,R,N,*map(tick,(x,y,z,x+y+z)))
    for P in (1,2,3):
        e,t,b,g=diff(P)
        tm,bm,gm=t-x/e,b-y/e,g-z/e
        delta=2*(tm+bm+gm)
        row=[]
        for m in (150,199):
            gap=A(4+P*P).sqrt()-((A(m)/100)**2+P*P).sqrt()
            shift=delta/gap
            assert abs(shift)<A(1)/100 or abs(shift)>A(1)/100
            row.extend((tick(shift),int(abs(shift)<A(1)/100)))
        print("sea",P,*map(tick,(2*tm,2*bm,2*gm,delta)),*row)
for R in (1,2,3):
    trial(4,R,128)
    trial(4,R,0)
trial(8,2,128)
