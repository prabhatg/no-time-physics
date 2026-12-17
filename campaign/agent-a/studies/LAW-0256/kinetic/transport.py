from flint import arb as A,ctx
for b in [128,192]:
 ctx.prec=b
 pi=A.pi();G=A(1500);m=A('10.7819495619')
 e=(4*pi/137).sqrt();a=pi**2*A('5.5')/30
 dt=A('1026.85919865')/m
 K=e**4/(3*pi*A('19.3'))*(1/e).log()
 print('bits',b,'e',e.str(9),'duration',dt.str(9),'transport coefficient',K.str(9))
 for row in open('columns.dat').read().splitlines()[1:]:
  i,z,R,J,G0=row.split()
  avg=G**4*A(J)*A(1,'2e-9')/(dt*m)
  Tr=(avg/a).sqrt().sqrt()
  depth=K*Tr*dt
  print(i,'T4meanRoot, max depth, enhancement needed',Tr.str(9),depth.str(9),(3/depth).str(9))
  assert depth<A('.04')
  if i=='2':
   print('constant, half and quarter filling depths',depth.str(9),(depth/A(8)**A('.25')).str(9),(depth/A(64)**A('.25')).str(9))
   print('minimum J for three',((3/(K*dt))**4*dt*m*a/G**4).str(9))
