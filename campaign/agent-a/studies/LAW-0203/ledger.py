from z3 import *
import csv
def check(name,*args,result=unsat):
 s=SolverFor("QF_NRA");s.add(*args);t=s.check();print(name,t);assert t==result
x,y,z,r,l,p,q,h,b,c,g,i,j,u,v,w,m,a=Reals("x y z r l p q h b c g i j u v w m a")
check('cloud identity',r>i,r>j,r>z,l*(r-i)==1,h*(r-j)==1,
 2*(1+l*(i-z))*(1+h*(j-z))-(r-z)*l*h*(i+j-2*z)!=(r-z)*(l+h))
check('normalized source',(1+g)*b==x,g>=0,(2*b-x)**2+4*g*b*b!=x*x)
check('first-order no cure',x>0,y>=-b,y<=b,b>0,u>0,2*b*u<x,x*u+y*u*u<=0)
check('inverse vertex',x-y==q*v,x*y!=0,1/y-1/x!=q*v/(x*y))
check('second Ward difference',x-y==q*v,z-w==q*u,x*z*y*w!=0,
 1/y-1/x-1/w+1/z!=q*(v/(x*y)-u/(z*w)))
check('stress identity',(x-y)*(x+y)-(p-q)*(p+q)!=(x*x-p*p)-(y*y-q*q))
check('Taylor ratio',i>=0,(2*i+5)*(i+1)>2*(i+3)*(i+1))
check('three masses',a+b+c==0,a+4*b+9*c==0,a+16*b+81*c!=40*c)
check('geometric spacing',r>1,(r-1)*(r-2)*(r-4)==0,(r*r-1)*(r*r-2)*(r*r-4)==0,r!=2)
check('finite wave obstruction',a<0,a+3*b<=0,b/a< -RealVal(1)/3)
check('positive cutoff sign',x>=0,y>=0,x+y>0,x+3*y<=0)
check('preferred derivative witness',v>1,v<1.01,p>0,p<1,y>0.01,y<1,(v-1)*p>y/100,result=sat)
def data(path):
 return list(csv.DictReader(open(path)))
a=data('mesh/spin.csv')
assert len(a)==54
assert all(int(s['A1'])<0 and int(s['energy0'])>0 for s in a if s['name']!='signed')
assert all(int(s['A0'])>0 for s in a if s['name']=='signed')
print('all 36 physical graded shear signs negative vs 18 positive signed')
ts=[line.split() for line in open('order/spectrum.log') if line.startswith('split 10000000 ')]
orders=list(csv.DictReader(open('order/data.log'),delimiter=' '))
assert len(orders)==len(ts)==264
for t,o in zip(ts,orders):
 assert t[2:7]==[o[k] for k in ('d','n','r','near','far')]
 assert int(t[-1])==min(int(o['TL']),int(o['dim']),*map(int,t[-3:-1]))
for path,n in [('trial',24),('feed',12)]:
 rows=data('memory/'+path+'.csv')
 assert len(rows)==n
 for t in rows:
  for label,flag in zip('SRv',['gap','res','speed']):
   lo,hi=[int(t[label+j]) for j in '01']
   assert 0<lo<=hi
   assert 990000000<lo<=hi<1010000000 if int(t[flag]) else hi<990000000 or lo>1010000000
  if [t[k] for k in ('n','N','k','P')]!=['10','26','128','2']:continue
  if path=='feed':
   edge=int(open('recoil/star.log').readlines()[2].split()[3])
   assert int(t['T0'])<=edge<=int(t['T1'])
  # Compare the count rate with the imposed shallow or deep beat,
  # normalized for the exact finite gap at P=2. Never retune a mask.
  for batch in (0,1):
   wins=joint=blank=0
   for l,o in zip(ts,orders):
    if int(int(o['r'])!=0)!=batch:continue
    s,m,d=map(int,[o['S'],o['M'],o['dhat']])
    if s*m==0:blank+=1;continue
    def passes(e):return (9*10**8)**d*m*2**(d//2)<=s*e**d<=(11*10**8)**d*m*2**(d//2)
    lo,hi=int(t['S0']),int(t['S1'])
    assert passes(lo)==passes(hi) and hi-lo<10000
    wins+=passes(lo)
    joint+=passes(lo) and min(int(o['dim']),int(o['L']),*map(int,l[-3:-1]))==1
   print('beat',path,t['m'],t['cloud'],batch,wins,joint,blank)
