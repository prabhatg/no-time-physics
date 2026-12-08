from common import *
class Geometry:
 def __init__(self,s,k,alpha,law):
  self.s=s;self.k=k;self.alpha=alpha;self.law=law
  self.dm=drop(k,s['q'],s);self.knots=[s['D']*i/8 for i in range(9)]
 def fields(self,u):
  s=self.s;t=u/s['D'];x=(0. if t<=0 else (1. if t>=1 else frac(shape(t,self.law),self.k)))
  mi=s['m']-self.dm*x;mo=s['m']-(1-self.alpha)*self.dm*x
  return mi,mo,N(mi,s['s'])/N(mo,s['s'])
 def local(self,r,u):
  mi,mo,A=self.fields(u);return N(mi,r) if r<self.s['s'] else A*N(mo,r)
 def time(self,r,a,b):return integ(lambda t:self.local(r,t),a,b,self.knots)

def travel(m,l,h):return h-l+2*m*math.log((h-2*m)/(l-2*m))
def stationary(g,r,after):
 s=g.s;b=s['b'];c=s['s'];i,o,A=g.fields(s['D']+1 if after else -1)
 inside=r<c
 rod=(arm(i,r,c) if inside else 0)+arm(o,max(c,r),b)
 ray=2*N(o,b)*((A*travel(i,r,c) if inside else 0)+travel(o,max(c,r),b))
 return rod,ray

def probes(g,typ):
 s=g.s;c=s['s'];b=s['b'];m=s['m'];D=s['D'];out={}
 if typ=='G226':
  for tag,r in zip(('across','outside'),s['arms']):
   on=stationary(g,r,1);zero=stationary(g,r,0)
   for key,p,q in zip(('rod','radar'),on,zero):out[tag+'/'+key]=p-q
 elif typ=='G227':
  for tag,r in [('inner',s['arms'][0]),('between',s['arms'][1]),('external',b+.8)]:
   for t in (.15625,.21875,.50,.78125,1.):
    mi,mo,A=g.fields(D*t);d=mi-m if r<c else (mo-m if r<b else 0.)
    out[f'{tag}/curvature/{t}']=2*d/r**3
  mi,mo,A=g.fields(D+1)
  shelf=c*(N(mi,c)-N(mo,c));ext=b*(N(mo,b)-N(m,b))
  out.update(emitted_proper=s['a']*(N(mi,s['a'])-N(m,s['a'])),shelf_proper=shelf,outer_proper=ext,
      outer_bond=.75*ext,outer_heat=.25*ext,inner_mass_flux=m-mi,transmitted_mass_flux=m-mo,exterior_mass_change=0.,support_area_work=0.)
 elif typ=='T164':
  l,h=s['arms'];ref=N(m,h)-N(m,l)
  def kernel(u):return g.local(h,u)-g.local(l,u)-ref
  for tag,w in [('A',140.),('B',195.)]:
   for label,interval in [('ramsey',(0,D)),('within_cell',(.125*D,.1875*D)),('echo',(0,D))]:
    x,y=interval
    phase=w*(integ(kernel,x,.5*D,g.knots)-integ(kernel,.5*D,y,g.knots) if label=='echo' else integ(kernel,x,y,g.knots))
    out[tag+'/'+label+'/phase']=phase
    out[tag+'/'+label+'/coherence']=complex(math.cos(phase),math.sin(phase))
 return out
