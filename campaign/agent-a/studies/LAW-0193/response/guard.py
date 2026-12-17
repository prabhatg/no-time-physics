from z3 import *
def reject(title,*args):
    s=SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==unsat
    print(title,'unsat')
a,b,c,x,v,w,u,y,E,B,s,t,d=Reals('a b c x v w u y E B s t d')
reject('positive rational smoothing',s>0,(t*t+s*s)<2*s*t)
for i,(l,m,P,q) in enumerate(((4200,11,E,765*d-16),(12600,4,B,270*d-23))):
    # y is root, u=Y''. P=y Im(logdet)''
    reject('formula '+str(i),30*a==1,6*b==1,c==0,l*x==-1,12600*v==-m,5040*w==1,
           d>=0,y*y==15*a*a+d,y>0,y*u==15*a*x,
           P*(y*y+b*b)==y*(u*b-y*v)-w*(y*y+b*b),P*(i+1)*25200*(45*d+2)!=q)
def base(*args):
    return [d>=0, E*25200*(45*d+2)==765*d-16,B*50400*(45*d+2)==270*d-23,*args]
reject('equal opposite at unique floor',*base(Xor(E==-B,360*d==11)))
reject('contact-free positive electric',*base(360*d==11,Or(E<=0,B>=0)))
reject('small regulators fail',*base(100*d<=1,Or(E>=0,B>=0)))
reject('continuum ratio',*base(d==0,23*E!=32*B))
# one loop has curvature matrix outer-product form
reject('one flux cannot imitate two signs',E==s*a*a,B==s*b*b,E*B<0)
# Boost along x, S=a+bσx, t'=ut+vx and x'=vt+ux
r=Real('r')
reject('spin boost',a*a-b*b==1,u==a*a+b*b,v==2*a*b,Or(u*u-v*v!=1,(a+b)**2*(t+x)!=u*t+v*x+u*x+v*t))
reject('normal denominator',u*u-v*v==1,u*(u*t+v*x)-v*(v*t+u*x)!=t)
reject('flux positivity',a*a-b*b==1,t*t+r*r>0,(a*t+b*r)**2+(b*t+a*r)**2<=0)
