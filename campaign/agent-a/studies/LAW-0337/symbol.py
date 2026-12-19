from mellin import *
def h(l,k):
    if (l-k)%2 or l>k+2:return 0
    mom=mean(mu**k*(1-mu**2)*S.legendre(l,mu))
    return (2*l+1)*mom/S.factorial(k+1)*(-1)**(abs(k-l)//2)
def main():
    a=(t+v*u)/2;b=t-a
    ham=[];mix=[]
    for k in range(5):
        mode=0
        for l in range(k+3):
            if not h(l,k):continue
            coef=lens(S.cancel(a**(2+k)*b*S.legendre(l,(v+t*u)/(2*a))))
            if l==0:mix.append(-coef*h(l,k))
            mode+=coef*h(l,k)*S.I**l*S.legendre(l,mu)
        ham.append(mode)
    amp=[-2*sum(ham[k]*(-S.I*v*mu/2)**(j-k)/factorial(j-k) for k in range(j+1)).expand() for j in (0,2,4)]
    x=(v*mu/2)**2;y=x+(1-v**2)/4
    f=[S.Rational((-1)**j*24,factorial(2*j+4))*sum((i+1)*x**(j-i)*y**i for i in range(j+1)) for j in range(3)]
    co=[(-x)**j/factorial(2*j) for j in range(3)]
    out=[]
    for m in range(1,3):
        var=mean((1-mu**2)**2*ss(m)*mu**(2*m)/2)
        path=-mean((4*mu**2*(1-mu**2)+(1-mu**2)**2)*ss(m)*mu**(2*m-2))
        d2=(-var-path/2)/2
        V=-2*d2*lens(a**(2*m+2)*b)
        A=a.subs(t,1);B=1-A
        boundary=A*B*A**(2*m+2)*var
        for l in range(m+3):
            P=S.legendre(l,(1-v**2)/(2*A*B)-1)
            for j in range(2*m+1):
                z=h(l,j)*h(l,2*m-j)/S.Integer(2*(2*l+1))
                if z:boundary+=z*S.cancel(A**(j+2)*B**(2*m-j+2)*P)
        V=unit(V+2*mean(boundary,u))
        U=unit(mean(sum(amp[j]*amp[m-j] for j in range(m+1)))/2)
        VM=unit(mix[m]+mean(sum(amp[j]*co[m-j] for j in range(m+1))))
        UM=unit((1-v*v)**2/24*mean(sum(amp[j]*f[m-j] for j in range(m+1))))
        def regular(V,U):
            P=S.cancel(U/(1-w)**2)
            D=w*V+3*((1-3*w)*P+2*w*(1-w)*S.diff(P,w))
            B=S.cancel(D/(1-w))
            b0=B.subs(w,0)
            C=S.cancel((B-(1-w)*b0)/w)
            G=S.factor(24*(C+2*w*S.diff(C,w)-4*p*b0))
            assert G.is_polynomial(w)
            return G
        N,M=regular(V,U),regular(VM,UM)
        print('H power',2*m,'N and M',N,M)
        tr=scalar(m)/4
        entries=[S.factor(tr-2*M+N),S.factor(tr-N),S.factor(tr+2*M+N)]
        vals=[residue(E,m) for E in entries]
        print('aa ac cc',vals,flush=True)
        out.append(vals)
    return out
if __name__=='__main__':
    main()
