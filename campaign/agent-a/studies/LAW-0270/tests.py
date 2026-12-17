from z3 import *
def check(tag,cond,want=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=8000)
    s.add(*cond)
    r=s.check()
    print(tag,r)
    assert r==want
E,e,m,N,R,B,a,h,g,w,u,J,v,t,r,f,K,V,z,b,D,X,Y=Reals('E e m N R B a h g w u J v t r f K V z b D X Y')
check('one-bin-square',[E>0,R*E==m*m,R-2*t*m+t*t*E<0])
check('mixed-floor',[e>0,t*e==N,R-2*t*N+t*t*e>=0,N*N>e*R])
check('drift',[a>0,e*R>=N*N,N*N==a*a*B,R==2*a*a*v,B>2*e*v])
check('comparison',[h>0,g>0,2*h*h*v>=B*u,B>0,h*w>=-g*u,6*g*h*v+3*B*w<0])
check('negative-extra-trace',[e==1,N==1,R==0,e*R<N*N],sat)
check('fast-loss',[h==1,g==1,v==1,B==2,u==1,w==-2,6*g*h*v+3*B*w<0],sat)
check('joint-endpoint',[K>0,D>0,z>=b,b>0,V>0,K*(1-V)<=D*z*V,z*V*(K+D*b)<b*K])
check('hidden-matter-loophole',[K==3,D==.226,z==1,V==.5,X==.5,K*(1-V-X)<=D*z*V,z*V*(K+D)<K],sat)
check('scaling',[a==3*b,a==4*b,b!=0])
check('energy-front-alone',[a==4*b,a>0,a!=3*b],sat)
check('two-bands',[X==1,Y==4,r==.5,f==.25,r/X+(1-r)/2==f/X+(1-f)/Y],unsat)
check('fixed-inverse-moment',[X==1,Y==4,r==.5,f>r,f<1,2*(f*Y+1-f)==Y*(1+r)],sat)
check('coherent-upper',[3*(a*a+b*b+f*f)<(a+b+f)**2])
check('null',[w*w==K,w*(w*w-K)**2>0])
check('standing-linear',[w*w==K,2*w*(w*w-K)**2!=0])
check('standing-quadratic',[w>0,(2*w)*((2*w)**2)**2<=0])
check('helicity-positivity',[a*a+b*b+X*X+Y*Y<2*(a*Y-b*X)])
check('radial-power',[a>0,2*(a/2)**2*64!=32*a*a])
# Dimensionless records t*g, L*T and m/T. The two calibrations can
# vary independently until a common propagation speed and mass are imposed.
L,T,t2,L2,g2,T2,m2,c=Reals('L T t2 L2 g2 T2 m2 c')
pos=[i>0 for i in (t,g,L,T,t2,L2,g2,T2,m,m2)]
same=pos+[t*g==t2*g2,L*T==L2*T2]
check('time-rival',same+[t2==2*t,L2==L],sat)
check('time-calibrated',same+[g2==g,t2!=t])
check('length-rival',same+[L2==2*L,t2==t],sat)
check('length-calibrated',same+[T2==T,L2!=L])
check('mass-fraction-fixed',same+[m2==m,m*T2==m2*T,L2!=L])
check('joint-dilation',same+[t2==2*t,L2==2*L,m*T2==m2*T,m*t==m2*t2,c>0,L==c*t,L2==c*t2],sat)
