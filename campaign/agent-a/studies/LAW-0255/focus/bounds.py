from flint import arb as A,ctx
def profile(R,T=175):
    R=A(R); H=A('.09')+R/5000
    b=R*A('.03')+R**2/10000
    d=A(0)
    for t in range(T):
        h=H if R>t else H*R/(2*t)
        # comparison with a constant box on each one-unit slice
        D=d+A('.00001'); B=b+A('.0001')
        for i in range(50):
            x=d+B*(h+D)**2/4
            y=b+3*B**2*(h+D)/16
            if x<D and y<B:break
            D=x*A('1.001');B=y*A('1.001')
        assert i<49 and D+h<A('.13')
        d=x.abs_upper();b=y.abs_upper()
    print('compact',R,T,'D,B',d.str(9),b.str(9))
def series(y,n):
    # a''=a³(1−a⁴)/4. Error e''=e(3(a+e)²+7(a+e)^6)/4
    a,v,e,w=([r] for r in y)
    sq=[];cube=[];four=[];b=[];b2=[];b4=[];b6=[];c=[]
    def mul(X,Y):
        return sum(p*q for p,q in zip(X,reversed(Y)))
    for j in range(n):
        sq.append(mul(a,a));cube.append(mul(a,sq));four.append(mul(sq,sq))
        b.append(a[j]+e[j]);b2.append(mul(b,b));b4.append(mul(b2,b2));b6.append(mul(b2,b4))
        c.append(3*b2[j]+7*b6[j])
        z=(cube[j]-mul(four,cube))/4; g=mul(e,c)/4
        a.append(v[j]/(j+1));e.append(w[j]/(j+1))
        v.append(z/(j+1));w.append(g/(j+1))
    return [a,v,e,w]
def march(y,t,jump,n):
    h=A(1)/jump
    for i in range(t*jump):
        box=[x+A(0,x.abs_upper()/4+A('1e-16')) for x in y]
        P=series(box,1)
        if not all(r.contains_interior(a+A(0,h)*p[1]) for r,a,p in zip(box,y,P)):
            raise ValueError(str((i,h,box)))
        assert box[1]>0
        high=series(box,n)
        low=series(y,n-1)
        for j,coeff in enumerate(low):
            z=high[j][n]
            for b in coeff[::-1]: z=z*h+b
            y[j]=z
    return y
def evol(y,t,jump,n):
    for span,h in [(70,2),(20,4),(4,8),(5,64),(t-99,128)]:
        if span<=0:break
        march(y,span,jump*h,n)
        if span==4 and t==94:break
        if span==5:print('t=99',*[r.str(10) for r in y])
    return y
def run(bits,n):
    ctx.prec=bits
    print(bits,n)
    profile(10)
    for d in ['.95','1.05','1']:
        a=A(d);e=A('.0005') if d=='1' else A(0)
        y=[a*A('.03'),a/5000,e*A('.03'),e/5000]
        evol(y,99 if d=='1' else 94,1,n)
        if d=='1':
            assert y[0]+y[2]<1
            march(y,1,256,n)
            print('t=100',*[r.str(10) for r in y])
            assert y[0]-y[2]>1
        else:
            print('t=94',d,*[r.str(10) for r in y])
            if d=='.95': assert y[0]+46*y[1]>1
            else: assert y[0]<A('.8')
run(128,18)
run(192,22)
