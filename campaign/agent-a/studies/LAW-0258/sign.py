from flint import arb as A,ctx
import z3 as z
x,y,u,v,b,c,t=z.Reals('x y u v b c t')
def ask(name,goal,*assume):
 s=z.Solver();s.add(*assume);assert s.check()==goal;print(name,goal)
 if goal==z.sat:print(s.model())
ask('reverse',z.unsat,x>0,y>=0,c<1,t>=0,x*c-y*t>=x)
ask('thermal_choice',z.sat,x>0,y>0,c<1,c>0,t>0,c*c+t*t==1,x*c+y*t>x)
ask('cold_reflection',z.unsat,x>0,b>0,y==0,(x+b*c)**2+(y+b*t)**2!=(x+b*c)**2+(y-b*t)**2)
ask('negative',z.sat,x>0,y<0,c<1,c>0,t>0,c*c+t*t==1,x*c-y*t>x)
for ctx.prec in (160,256):
 # 6 GeV Y/chi enclosed around hybrid.log value, conditional on interpolation
 r=A('.004974809236','.000000000002');h=A('.0755')**4
 b=h/(1+(A(6)/A('.155'))**8);Y=h*r;d=A('.005');v=A('1180484.28888')
 R=((b+h)**2+Y**2).sqrt()
 cur=Y*b*d*A('56.5')/R/v**2
 # rationalize the difference of radii
 def gap(phi,sgn):
  D=sgn*d*(1-((7*phi).cos()+(8*phi).cos())/2)
  return 2*b*(h*(1-D.cos())-Y*D.sin())/(R+((h+b*D.cos())**2+(Y+b*D.sin())**2).sqrt())
 for s in (-1,1):
  # Avoid dependency loss by keeping numerator in terms of D
  step=A('.00001')
  ratio=2*gap(step,s)/(step**2*v**2*cur)
  assert abs(ratio+s)<A('1e-7')
  probe=gap(A('.2'),s)
  print(ctx.prec,s,'massAbsGeV,diffRatio,probeGeV4,probeOverVisibleChi',*(v.str(11) for v in [cur.sqrt(),ratio,probe,probe/b]))
