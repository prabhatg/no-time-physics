"""High precision Taylor integration with midpoint resets. Numerical, no interval remainder."""
from flint import arb as a,arb_series as series,arb_mat as mat,ctx
ctx.prec=320
p=a('.0086543123993')
c=p/(1-2*p)
r=a('1.003')
x0=c*(r**3-1)
b=a(2).log()/4
def identity(n):
    return mat([[int(i==j) for j in range(n)] for i in range(n)])
def coeffs(t,scale,k):
    B=series([t,a(1)]).exp()
    load=[x0,r*r*(x0+3*r*(r-1))]
    if scale==50:load=[a(5)*50/32,a(27)*50/32]
    load=[z*(1 if scale==50 else scale)/B**4 for z in load]
    y=[(1+w/3).sqrt().sqrt() for w in load]
    for i in range(12):
        x=c*(sum(u**3 for u in y)-2)
        j=[6*u-3+2*l/u**3 for u,l in zip(y,load)]
        beta=[3*c*u*u/f for u,f in zip(y,j)]
        z=[x+3*u*(u-1)-l/u**2 for u,l in zip(y,load)]
        shift=sum(o*g for o,g in zip(beta,z))/(1+sum(beta))
        y=[series([s.mid() for s in (u-(g-shift)/f).coeffs()]) for u,g,f in zip(y,z,j)]
    x=c*(sum(u**3 for u in y)-2)
    H=(x/3).sqrt()
    R=[l/u**4 for l,u in zip(load,y)]
    j=[6*u-3+2*u*o for u,o in zip(y,R)]
    beta=[3*c*u*u/f for u,f in zip(y,j)]
    g=4*sum(l*o*u*u for l,o,u in zip(beta,R,y))/(1+sum(beta))
    n=[u+(g-4*o*u*u)/f for u,o,f in zip(y,R,j)]
    F=[H/u for u in y]
    q=k/B
    Y=[u*u for u in y]
    K=[Y[i]*j[i]+3*c*Y[i]**2 for i in range(2)]
    h=3*c*Y[0]*Y[1]
    det=K[0]*K[1]-h*h
    M=[];P=[]
    for m in range(8):
        state=[series([int(i==m)]) for i in range(8)]
        d,U,D,S=state[:2],state[2:4],state[4:6],state[6:]
        l=[(R[i]*D[i]-d[i]/y[i])/(6*F[i])-S[i]/3 for i in range(2)]
        base=c*sum(y[i]**3*d[i] for i in range(2))/(2*H)
        rh=[2*y[i]**3*(3*l[i]+S[i]+F[i]*d[i]-2*R[i]*U[i]-(2*q*q*l[i]+base)/y[i]) for i in range(2)]
        X=[(K[1-i]*rh[i]-h*rh[1-i])/det for i in range(2)]
        V=[3*F[i]*X[i]+d[i] for i in range(2)]
        L=[l[i]-X[i]/(2*y[i]) for i in range(2)]
        bc=-c*sum(y[i]**3*(3*L[i]+V[i]/(2*H)) for i in range(2))
        out=state[:]
        mom=state[:4]+[0]*4
        for i in range(2):
            u,v,f,o=y[i],n[i],F[i],R[i]
            lam=(1/v-1/u)/2
            A=(lam*X[i]+2*o*U[i]/3-L[i])/f
            vel=D[i]/4+A
            out[i]=(v*(S[i]-(q/u)**2*X[i])+bc-2*(1+v/u)*q*q*L[i])/H
            out[i+2]=v*vel/H
            out[i+4]=4*v/H*((lam-2*o/3)*U[i]+f*vel-(S[i]+(q/u)**2*U[i])/3)
            out[i+6]=v/H*(-3*f*S[i]-(q/u)**2*A-d[i]/u)
            E=L[i]-2*o*(X[i]+U[i])/3
            mom[i+4]=-(u*B)**3*(E+f*V[i]+(-3*f*f+o/3-2/u+3)*X[i]/2)
            mom[i+6]=2*(u*B)**3*o*(D[i]/4-f*U[i]+d[i]/3)
        M.append(out);P.append(mom)
    def coef(A,t):return mat([[s[t].mid() for s in col] for col in A]).transpose()
    return [coef(M,i) for i in range(ctx.cap)],coef(P,0),y[0][0],F[0][0]
def maxabs(A):return max(float(abs(x)) for x in A.entries())
def integrate(scale,k,steps,order,sign=1):
    ctx.cap=order
    dt=2*b*sign/steps
    S=identity(8)
    for j in range(steps):
        A,P,_,_=coeffs(-b*sign+dt*j,scale,k)
        if not j:P0=P
        aS=[S]
        for l in range(order):
            tot=A[0]*aS[l]
            for i in range(1,l+1):tot+=A[i]*aS[l-i]
            aS.append(mat(8,8,[(x/(l+1)).mid() for x in tot.entries()]))
        S=aS[-1]
        for w in aS[-2::-1]:S=w+dt*S
        S=mat(8,8,[x.mid() for x in S.entries()])
    _,P,y,F=coeffs(b*sign,scale,k)
    T=P*S*P0.inv()
    J=mat([[int(i+4==j)-int(j+4==i) for j in range(8)] for i in range(8)])
    return T,maxabs(T.transpose()*J*T-J),[S[4,4],-S[0,4]/y,F*S[6,4]+S[0,4]/(2*y)]
if __name__=='__main__':
    for scale,k in [(100000,a('.08520903759455617')),(1000000,a(100))]:
        for steps,order in [(8,36),(12,46)]:
            T,e,o=integrate(scale,k,steps,order)
            V,_,_=integrate(scale,k,steps,order,-1)
            print(scale,steps,order,'symplectic, reverse, Δ Ric Weyl',f'{e:.3g}',f'{maxabs(V*T-identity(8)):.3g}',*[f'{float(z):.14g}' for z in o],flush=True)

# Geometric cross check using coefficients of the direct shear equation.
def ricci(scale,k):
    ctx.cap=5
    A,P,y,F=coeffs(a(0),scale,k)
    # derivative of physical S from row 6 including lapse reconstructed via U and Delta.
    H=y*F
    # implicit background solution at B=1
    u=a('1.003')
    v=(3*H*H/c+2-y**3).root(3)
    load=[x0*scale,u*u*(x0+3*u*(u-1))*scale]
    j=[6*l-3+2*r/l**3 for l,r in zip([y,v],load)]
    bet=[3*c*l*l/f for l,f in zip([y,v],j)]
    grad=4*sum(w*r/l**2 for w,r,l in zip(bet,load,[y,v]))/(1+sum(bet))
    n=y+(grad-4*load[0]/y**2)/j[0]
    eye=identity(8)
    err=max(abs(float(H/n*A[0][6,i]+3*F*eye[6,i]+(k/y)**2*(H/n*A[0][2,i]-eye[4,i]/4)+eye[0,i]/y)) for i in range(8))
    print('direct Ricci consistency',scale,f'{err:.3g}')
    assert err<1.e-60
if __name__=='__main__':ricci(1000000,a(100))
