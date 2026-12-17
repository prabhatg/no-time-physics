from flint import arb as A,ctx
import numpy as np
from z3 import Solver,Reals,sat,unsat
def test(label,*constraints,yes=False):
 s=Solver()
 s.set(timeout=10000)
 s.add(*constraints)
 r=s.check()
 print(label,r)
 assert r==(sat if yes else unsat)
 if yes: print(s.model())
a,b,c,d,r,x,y,t=Reals('a b c d r x y t')
test('cross deletion',a==4,b==4,c==-7,a+b+c==1,a+b>1.01,yes=True)
test('radial cap',r>=0,x>=.999,x<=1.001,y>=-.002,y<=.002,c==x*(1+y)*r**2,c>=.99,c<=1.01,(r<.993)|(r>1.007))
test('cover',a<=b+c+d,b<=.014,c<=.02,d<=.007,a>.043)
test('separate corrections',x+y==1,x+t==3,y!=t,yes=True)
test('marginal fit',a>=1.022,a<=1.01)
curves=['base','plus','minus','wide']
rows={name:{} for name in curves}
for line in open('waves.log').read().splitlines()[1:]:
 c,u,h,*args=line.split()
 rows[c][u,h]=args
grid=[u for u,h in rows['base'] if h=='0.2']
def val(name,u,step='0.2'):
 return np.array(rows[name][u,step],dtype=float)
def comp(a):return '%.8g'%a
for c in curves:
 g=np.array([val(c,u) for u in grid])
 print(c,'count',len(g),'below',int((g[:,0]<1).sum()),'fit',int((abs(g[:,0]-1)<=.01).sum()),'deletion flips',int(((g[:,0]-1)*(g[:,0]-g[:,3]-1)<0).sum()))
 ratios=g[:50,2]/g[:50,1]
 print('minimum plasma/rolling before .055',comp(min(ratios)))
 assert min(ratios)>1
 cuts=[u for u,h in rows[c] if h=='0.1']
 errors=[abs(val(c,u)[0]-val(c,u,'0.1')[0])/(1+val(c,u)[0]) for u in cuts]
 print('refined',len(cuts),'worst error/(1+C)',comp(max(errors)))
 assert max(errors)<.001
 for i in range(160):
  if (g[i,0]-1)*(g[i+1,0]-1)<0:
   print('bracket',grid[i],grid[i+1])
   assert (val(c,grid[i],'0.1')[0]-1)*(val(c,grid[i+1],'0.1')[0]-1)<0
 print('fit site fine C roll plasma signed cross correction',*[comp(x) for x in val(c,grid[-1],'0.1')[:5]])
errs=[]
for line in open('fit.log').read().splitlines()[1:11]:
 u,_,C,*_=line.split()
 errs.append(abs(val('base',u)[0]-float(C))/(1+float(C)))
for line in open('plasma.log').read().splitlines()[1:]:
 z=line.split()
 if z[1:4]==['1e-16','0.4','0'] and z[0] in grid:
  errs.append(abs(val('base',z[0])[0]-float(z[10]))/(1+float(z[10])))
print('parent overlaps',len(errs),'worst error/(1+C)',comp(max(errs)))
assert max(errs)<.001
for n in (3,4):
 worst=[max(abs(val(c,u)[0]-1) for c in curves[:n]) for u in grid]
 print(n,'minimax',grid[np.argmin(worst)],comp(min(worst)))
 assert min(worst)>.34
for bits in (112,176):
 ctx.prec=bits
 assert A.pi()/512+A('.007')<A('.014')
 unit=[((2*A.pi()*k/512).cos(),(2*A.pi()*k/512).sin()) for k in range(512)]
 for u in grid:
  S=A(rows['base'][u,'0.2'][-1])
  p=[]
  for name in curves[:3]:
   raw=rows[name][u,'0.2']
   C,r,t,j,corr,y,v,q,w,F,h,b,T,s=map(A,raw)
   assert A('.999')<s/S<A('1.001') and abs(h)<A(1)/3000 and abs(F)<A('.001')
   assert abs(C-(r+t+j+corr))<A('1e-8')
   assert abs(C-s*((y+q)**2+(v+w)**2+3*h*(y+q)*(v+w)-((y+q)/2+3*F/4)*(y+q)**2))<A('1e-8')
   p.append(((y+q)*S.sqrt(),(v+w)*S.sqrt()))
  dx=[(a-p[0][0],b-p[0][1]) for a,b in p[1:]]
  for x,y in unit:
   assert any(abs(((x+a)**2+(y+b)**2).sqrt()-1)>A('.043') for a,b in dx)
 print(bits,len(grid)*512,'Arb unit directions excluded for common shifts')
