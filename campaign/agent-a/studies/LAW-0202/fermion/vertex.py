from scores import *
a=A(1)/128
for name in ['base','damp','lattice']:
 h,f=interactions(construct(10,26,A(0),a,variant=name),'retarded')
 g,u=interactions(construct(10,26,A(2),a,variant=name),'retarded')
 for mass in ('1.50','1.99'):
  m=A(mass)
  c=susceptibility(h,f,m,True)
  y=pole_energy(g,u,c,True)
  S=(2*pole((A(0),A(0),A(1)),a)-y)/(A(8).sqrt()-(m*m+4).sqrt())
  h2=h*h
  for i in range(h.nrows()):h2[i,i]-=m*m
  t=h2.solve(f)
  Rb=c*c/(2*(t.transpose()*h*t)[0,0])
  print(name,mass,*[b for x in [c,y,S,Rb] for b in tick(x)])
