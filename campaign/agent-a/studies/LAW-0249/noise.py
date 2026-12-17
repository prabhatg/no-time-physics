from paired import *
from scipy.special import gamma
from scipy.integrate import simpson
# Conditional perturbation test, gradients neglected. Reparameterize by b for variational dynamics.
m=5e-12
u=H0/m
C=3*(M*m)**2
trace,temp,energy,_=bath()
const=.5*18*.0335**5/(m*1e12)
k=.05*1.973269804e-16/3.0856775814913673e22
s0=3.91*2*pi**2/45*(2.348e-13)**3
def test(args,step):
    sol,model,ode=go(args,True)
    xx=sol.t_events[-2]
    Q,l,T,Y,V,N=sol.y[:,-1]
    U,K,b,F,h,g,Tp=model(sol.y[:,-1])
    Nnow=N+log((4*b-F)*C/(3*T*s0))/3
    Nstar=Nnow-log(H0/k)
    lam=(sqrt(21)-3)/2
    phi=2*M*1e-16*exp(lam*Nstar)
    As=(2**lam*gamma(1.5+lam)/gamma(1.5)*H0/(2*pi*lam*phi))**2
    print(row('pivot Nnow Nstar phiGeV A_vac',Nnow,Nstar,phi,As))
    tf=1100.
    def at(x):
        z=sol.sol(x)
        Q,l,T,Y,V,N=z
        U,K,b,F,h,g,_=model(z)
        q=exp(Q)
        # constraint differentiated at fixed q,l,b,Y,V,N
        dU=4*u*u*q*(q*q-1)
        Fp=float(trace(b*C,1))
        gp=3*g*float(temp(b*C,1))*C/T
        dh=np.array([dU,4*l/3,1,Y/2-h*h,-h,0.])/(2*(1+Y)*h+V)
        L=np.array([l,3*u*u*q*(1-q*q)-(3*h+g)*l,2*g*K-h*(4*b-F),V,4*U-2*K+F-Y-3*h*V,h])
        A=np.array([[0,1,0,0,0,0],[3*u*u*(1-3*q*q),-3*h-g,-gp*l,0,0,0],
          [0,8*g*l/3,2*K*gp-h*(4-Fp),0,0,0],[0,0,0,0,1,0],
          [4*dU,-8*l/3,Fp,-1,-3*h,0],[0,0,0,0,0,0]])
        A+=np.outer([0,-3*l,F-4*b,0,-3*V,1],dh)
        return A,L,l,g,T,N,Y-F,V
    _,L,_,_,_,_,p,v=at(tf)
    # log of a leading quadratic proxy on one bath section, and expansion to that section
    W=np.array([[0,0,0,0,0,1.],[0,0,0,2*p/(p*p+v*v),2*v/(p*p+v*v),0]])
    W[:,2]=-W@L/L[2]
    def back(x,y):
        return (-y.reshape(2,6)@at(x)[0]).ravel()
    start=sol.t_events[2][0]
    res=solve_ivp(back,(tf,start),W.ravel(),rtol=step**2*2e-7,atol=step**2*2e-11,method='DOP853',max_step=step,dense_output=True)
    assert res.success
    for left,right in [(xx[0],xx[-1]),tuple(sol.t_events[2])]:
        xs=np.linspace(left,right,4001)
        data=[]
        for t,r in zip(xs,res.sol(xs).T):
            _,L,l,g,T,N,p,v=at(t)
            B=r.reshape(2,6)
            # Scalar kick dl, compensating bath kick db. Check translated orbit annihilation.
            D=B[:,1]-4*l*B[:,2]/3
            power=g*T/(2*M*M*m*m)*(k*exp(Nnow-N))**3/(2*pi*pi)
            data.append([power*D[0]**2,power*D[1]**2,power*D[0]*D[1],*(B@L),k*exp(Nnow-N)/m/L[-1]])
        arr=np.array(data)
        z,c,r=simpson(arr[:,:3],x=xs,axis=0)
        print(row('hot mt bounds Pz P_Sproxy correlation max_shift_error_N logC max_k_over_aH',left,right,z,c,r/sqrt(z*c),*np.max(abs(arr[:,3:]),axis=0)))
    # Separate coherent responses at fixed h. Integrate the small bath component and subtract.
    def bath_drive(x,z):
        U,K,b,F,h,g,t=model(sol.sol(x))
        return z[1],F-z[0]-3*h*z[1]
    a=solve_ivp(bath_drive,(0,1600),[0.,0.],rtol=1e-10*step,atol=1e-21*step,method='DOP853',max_step=step,dense_output=True)
    assert a.success
    for t in [900.,1100.,1600.]:
        z=sol.sol(t)
        U,K,b,F,h,g,tprime=model(z)
        T=z[2];scale=C/(4*target*(4*b-F)*C/(3*T))
        # subtract leading bath velocity and minimum in the bath component only
        dF=float(trace(b*C,1))*(2*g*K-h*(4*b-F))
        warm=a.sol(t)-[F,dF]
        roll=z[3:5]-a.sol(t)
        print(row('x roll bath interference sum',t,scale*roll@roll,scale*warm@warm,2*scale*roll@warm,scale*(roll+warm)@(roll+warm)))
for a,step in zip(grid(),[.25,.125]):test(a,step)
