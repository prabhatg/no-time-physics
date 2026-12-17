from z3 import *
def prove(label,cs,answer=unsat):
    s=Solver()
    s.set(timeout=6000)
    s.add(*cs)
    a=s.check()
    print(label,a)
    assert a==answer
r,f,t,c,u,v,h,l=Reals('r f t c u v h l')
prove('sound speed',[f>=-.01,f<=.13,t>=-.8,t<=.8,3*c*(4-f)==4-f+t,Or(c<=0,c>=1)])
prove('strictly positive heat with negative trace',[f==-.008,t==0,3*c*(4-f)==4-f+t,c>0,c<1],sat)
prove('tail constraint bracket lower',[u*u<=.001**2,v*v<=.001**2,(1+u)*.99**2+.99*v-1>=0])
prove('tail constraint bracket upper',[u*u<=.001**2,v*v<=.001**2,t*t<=.006**2,(1+u)*1.01**2+1.01*v-1-t*t/4<=0])
prove('force bound',[h<=.003,h>=0,h*h<=1.01**2*r,r>0,u>=0,(2+3*h)*u>2*.99*.99*1.1*u])
prove('modified norm drift',[r>=0,l>=0,t>=0,(4.5+t)*r+.75*l>2*.99*.99*((4.5+t)/(2*.99*.99)*r+l)])
prove('continuation',[u<=1.7,v<=.083,t<=1.002,t>=0,(u+v)*t>=1.8])
