"""One exact-amplitude quadrature on the ideal separatrix. Cauchy majorant over every Taylor step."""
from flint import arb as R,ctx
def run(bits,n,steps,extra=False):
 ctx.prec=bits
 m=R('10.7819495619');v=R('1180484.28888')
 k=R('.001');yin=R('.0003');yf=R('.05')
 if extra:k=R('.03');yin=R('.01')
 t0=-(R(2).sqrt()/yin**2).acosh()
 tf=(R(2).sqrt()/yf**2).acosh()
 h=(tf-t0)/steps
 # rotate by any constant phase. Use the complete two real columns.
 q=-R(8).sqrt()*k/yin
 Dr=1-3/q**2;Di=-3/q
 Pr=k*(Di+6/q**3);Pi=k*(-Dr+3/q**2)
 assert (Di*Pr-Dr*Pi).contains(k)
 a=[[Dr,Pr*R(2).sqrt()/yin],[Di,Pi*R(2).sqrt()/yin]]
 # A hull of complex points within distance .5 of every expansion center
 R0=R('.5')
 assert tf < -t0
 B=R('1.5')+7/R0.cos()**2+R(2).sqrt()*k*k*(-t0+R0).cosh()+1
 assert B<50
 assert h<R0
 rem=(B*R0).exp()*(h/R0)**(n+1)/(1-h/R0)
 for i in range(steps):
  u=t0+i*h
  T=[u.tanh()]; C=[u.cosh(),u.sinh()];F=[]
  for j in range(n):
   # T'=1-T², F=3/2-7T'-sqrt(2) k² cosh u
   der=(1 if j==0 else 0)-sum(p*q for p,q in zip(T,T[::-1]))
   F.append((R('1.5') if j==0 else 0)-7*der-R(2).sqrt()*k*k*C[j])
   T.append(der/(j+1));C.append(C[j]/((j+1)*(j+2)))
  for col in a:
   x=[col[0]];y=[col[1]]
   err=(col[0].abs_upper()+col[1].abs_upper())*rem
   for j in range(n):
    d=sum((F[j-l]*x[l]+T[j-l]*y[l]/2) for l in range(j+1))
    x.append(y[j]/(j+1));y.append(d/(j+1))
   for j,co in enumerate([x,y]):
    z=co[-1]
    for w in co[-2::-1]:z=z*h+w
    col[j]=z+R(0,err.abs_upper())
 p=-yf**2*(2-yf**4).sqrt()/4;f=yf**3*(1-yf**4)/4
 conv=yf/R(2).sqrt()
 assert ((a[1][0]*a[0][1]-a[0][0]*a[1][1])*conv).contains(k)
 E=sum((p*L*conv-f*D)**2 for D,L in a).sqrt()*32*m*k/(2*R.pi()*v)
 print(bits,n,steps,'norm',B.str(7),'tail',rem.str(6),'kick',E.str(16),flush=True)
 if extra: return band(t0,tf,k,yin,yf,p,f,E,m,v)
 assert R('1.40544e-8')<E<R('1.40547e-8')
 I=R(2)**R('.25')/4*R('.75').gamma()*R('1.5').gamma()/R('2.25').gamma()
 slope=32*3/R(8).sqrt()*m/(2*R.pi()*v)*I
 print('integral',I.str(16),'slope',slope.str(16))
 assert slope>R('1.40597e-5') and slope<R('1.40598e-5')
def band(t0,tf,k,yin,yf,p,f,E,m,v):
 # X=(D,(L−T D/4)/(5/4)). Euclidean lognorm in u.
 # Bound over all k in a narrow interval around the certified central column.
 delta=R('1e-8');K=k*(1+R(0,delta))
 def initial(w):
  q=-R(8).sqrt()*w/yin
  dr=1-3/q**2;di=-3/q
  pr=w*(di+6/q**3);pi=w*(-dr+3/q**2)
  def scaled(d,r):return (R(2).sqrt()*r/yin-t0.tanh()*d/4)*4/5
  return [dr,di,scaled(dr,pr),scaled(di,pi)]
 mid=initial(k)
 err=sum((a-b).abs_upper() for a,b in zip(initial(K),mid))
 ini=sum(a*a for a in mid).sqrt()
 n=2048;h=(tf-t0)/n
 L=R(0)
 for i in range(n):
  u=t0+(i+R('.5','.5'))*h
  T=u.tanh()
  L+=(T/4+abs(R('2.5')-R(117)/20/u.cosh()**2-4*R(2).sqrt()/5*K*K*u.cosh())/2)*h
 J=4*R(2).sqrt()/5*k*k*(2*delta+delta**2)*(tf.sinh()-t0.sinh())
 # Variation of constants applied to X and the central solution at the same u
 dX=L.exp()*(err+J*ini)
 W=abs(p)*yf/R(2).sqrt()*R('1.5')+abs(f)
 Rlow=(1-delta)*(E-32*m*k/(2*R.pi()*v)*W*dX)
 rms=Rlow*(2*delta).sqrt()
 print('band',*[w.str(6) for w in (err,ini,L,J,dX,W,Rlow,rms)],flush=True)
 assert Rlow>R('2e-7') and rms>R('2.8e-11')
run(192,48,640)
run(256,52,680)
run(192,42,470,True)
run(256,44,490,True)
