from z3 import Reals,SolverFor,unsat
def reject(name,*terms):
    s=SolverFor('QF_NRA')
    s.add(*terms)
    assert s.check()==unsat
    print(name,'unsat')
x,y,z,v,k,w,b,m,r=Reals('x y z v k w b m r')
reject('fixed-parity downward norm',x>=0,1000*y>9,20000*z<1,x*y<=z,180*x>=1)
reject('line weight',x>=0,180*x<1,z>=0,20000*z<1,
        100*(1-2*x*x-(2000*z)**2)<=98)
reject('local visible homotopy',x>0,10**6*x<=1,4*y>=3*x,z<=20*x*x,
       2*(y-2*z)<=x)
reject('complement bound', 100*v>=1,r>=0,10**6*r<=1, v-2*7000*r<=0,
       10**7*r<=1)
reject('winner hidden, baryon',x>0,(1+3*x)**2>=(1+2*x)**3)
reject('winner hidden, two baryons',x>0,1+6*x>=(1+3*x)**2)
reject('minimum two baryon ratio',k>=6,x>0,29*k*x==3,100*(1+6*x)<=99*(1+3*x)**2)
reject('color compensation',x+162==0,x!=-162)
