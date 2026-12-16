from z3 import Reals,SolverFor,unsat
T,N,P,η,w,a,r,L,l,z,x,y,g=Reals('T N P eta w a r L l z x y g')
def chk(lab,*cs):
    s=SolverFor('QF_NRA')
    s.add(*cs)
    assert s.check()==unsat
    print(lab,'unsat')
chk('exact single BF plus direct soft mismatch',a>=0,a<1,T>0,r>=0,l>0,
    (1-a)*177>=1+r*T,l*T>1000,(a*l+(1-a)*r)*T>=l*T-1)
chk('tangent upper on normalized decrement',x>=0,x<=1,(x-x*x)>η-η*η+(1-2*η)*(x-η))
chk('normalized derivative',T>0,N>0,P>0,η*N==T*T,z*N*N*N==T*N*N-T*T*P,
    -T*z*N*N != η*(T*P-N*N))
chk('passive decrement limit',T>0,N>0,P>0,η*N==T*T,z*N*N*N==T*N*N-T*T*P,
    T*P>2*N*N-T*T*N,-T*z<=η*(1-η))
chk('finite-q mismatch',T>0,r>=0,l*T>10**6,T*l>0,a>=0,a<1,(1-a)*177>=1+r*T,100*(a*l+(1-a)*r)*T>=99*(l*T-1),1000*x>16,10000*y<197,17700*y>=99*(177*a*x+1))
chk('one reciprocal chord',r>0,x>0,y>x,z>y,
    (z-x)*(r+x)*(r+z)>(z-y)*(r+y)*(r+z)+(y-x)*(r+y)*(r+x))
chk('positive direct slope inertia',T>0,N>0,P>0,T*P>=N*N,T*P/N**2<1)
chk('envelope ratio',x>0,y>0,z>0,99*x>101*y,100*z>=99*x,100*z<=101*y)
chk('explicit 1 percent soft pass witness',T==1,l==10000000,
    a*174==173,r==0,(1-a)*177>=1+r*T,
    100*(a*l+(1-a)*r)*T<99*(l*T-1))
