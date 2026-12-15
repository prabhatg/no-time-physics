from sheet import *
for m in [0,.1]:
    for beta in [8,16,32,64]:
        T=1/beta
        ref=[]
        for H,v in [(8,1),(12.5,.8)]:
            chi,e=thermo(T,v,m)
            rho=chi/(chi+4*K/H)
            p=chi/H
            R=e/(chi*T*T)
            def ratio(a):
                c,d=thermo(T,1,T*a)
                return d/(c*T*T)
            if R-ratio(0)<1e-11:a=0.
            else:a=brentq(lambda a:ratio(a)-R,0,10)
            recovered=sqrt(4*K*rho/((1-rho)*p))
            speed=sqrt(thermo(T,1,T*a)[0]/(recovered*p))
            assert abs(speed-v)+abs(recovered-H)+abs(a-m/T)<1e-10
            def r(q):
                z=tanh(q*H/2)
                c=pol(q,T,v,m)
                return (2*K*q*z+c)/(2*K*q/z+c)
            ref.append(np.array([rho,r(2*pi/256),r(2*pi/4096)]))
        print('m beta',m,beta,'base, rival, ratio [q=0,q256,q4096]',*('%.8g'%x for x in np.r_[*ref,ref[1]/ref[0]]))
        if beta==32:assert ref[1][0]/ref[0][0]>2
