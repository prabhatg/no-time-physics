import z3 as z

def prove(name,*cs,expect=z.unsat):
    s=z.SolverFor('QF_NRA')
    s.add(*cs)
    assert (out:=s.check())==expect
    print(name,out)

r,s,t,h,y,zv,a,b,c,d=z.Reals('r s t h y v a b c d')
prove('positive trace',r>s,s>0,t*r==4*(r-s),t<=0)
prove('fixed expansion with different phase',r==10000,h==100,(1+y)*h*h+h*zv==r+y*y/4,y==z.Q(1,250),zv==z.Q(-9999999,25000000),expect=z.sat)
prove('rectangle ceiling',r>=z.Q(2207,100000),s<=z.Q(1224,10000),s>=6*r)
prove('excess alone too large',a>=500000,b>=z.Q(159,100),r>5,a*(b-1)*r<1475000)
prove('one linear knob',c*c+d*d>0,(a*d-b*c)**2>6*(c*c+d*d),(a+y*c)**2+(b+y*d)**2<=6)
prove('phase cancellation control',c*c+d*d>0,a*a+b*b>=500000,(a+y*c)**2+(b+y*d)**2<=6,a==1000,b==d,b==0,c==1,y==-1000,expect=z.sat)
