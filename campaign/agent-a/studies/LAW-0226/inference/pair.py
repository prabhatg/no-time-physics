from invert import A, Q, P, show, infer, data, comb
X=P([0,1])
I=lambda f:f.integral()(1)
W=lambda h:P([6*v/((i+2)*(i+3)) for i,v in enumerate(h.coeffs())])
def projections(t):
    h=(1-t*X*X)**4
    f=X**2*W(h)
    g=(1-X)**2*W(h(1-X))(1-X)
    p=6*X*(1-X)*h
    w=I(p)
    J=I(p*f/3)
    K=I(p*((f*f+g*g)/15+f*g/45))
    return w,J,K
def interp(vals):
    m=len(vals)-1
    p=P([0])
    for i,c in enumerate(vals):
        u=P([c])
        for j in range(m+1):
            if j!=i:u=u*(m*X-j)/(i-j)
        p+=u
    return p
def certify(f):
    m=f.degree()
    b=[sum(f[i]*Q(comb(j,i),comb(m,i)) for i in range(j+1)) for j in range(m+1)]
    print('degree Bernstein min',m,min(b))
    assert min(b)>=0
w,J,K=[interp(a) for a in zip(*[projections(Q(i,48)) for i in range(13)])]
assert w.degree()==4 and J.degree()==8 and K.degree()==12
certify(w**4/100-K*w+J**2)
certify(2*J*w.derivative()-J.derivative()*w-Q(1,525)*w**3)
def pair(M,L):
    if M<2:return A('.125','.125')
    assert 0<=2*L<=M*(M-1)
    observed=A(2*L)/(M*(M-1))
    a=A(8)/(3*M)
    rad=2*(a+(a*a+A(16)/(100*M)).sqrt())+(A(500)/(M*(M-1))).sqrt()
    def edge(target,upper):
        lo=Q(0);hi=Q(1)
        for _ in range(70):
            t=(lo+hi)/2
            c=A(J(t)/w(t)**2)
            if c>target:lo=t
            elif c<target:hi=t
            else:break
        return A(hi if upper else lo)/4
    return edge(observed+rad,False).union(edge(observed-rad,True))
if __name__=='__main__':
    m=58482482177636
    T=[]
    for t in [Q(1,16),Q(3,16),Q(3,64)]:
        joins=J(4*t)/w(4*t)**2
        L=int((joins*(m*(m-1)//2)+Q(1,2)).floor())
        h=pair(m,L)
        assert h.contains(A(t))
        print(t,m,L,show(h))
        T.append(h)
    print('inadequate',show(pair(1,0)))
    cells=next(data('signs.csv'))
    print('illustrative combined',*map(show,infer(cells,T)))
