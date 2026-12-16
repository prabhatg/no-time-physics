from fractions import Fraction as R
from math import prod
import csv
sites=[R(1),R(3,2),R(2),R(3),R(4),R(6),R(8),R(16)]
X=[R(0),R(1,4),R(1),-R(9,16),-R(39601,40000),R(1,64),R(1,16)]
extra=[R(q,4) for q in [9,16,64,256]]
def D(u):return prod(u+x for x in X)
def at(u):return prod(u-a for a in sites if u!=a)
def obs(s,x):return sum(w/(a+x) for a,w in zip(sites,s))
low=[max(R(0),-D(z)/at(z)) for z in sites]
high=[max(R(0),D(z)/at(z)) for z in sites]
center=[(x+y)/2 for x,y in zip(low,high)]
def perturb(T,Xe):
 xs=X+[Xe]
 m=T/512
 change=[]
 for z,w in zip(sites,center):
  correction=prod((T-a) for a in sites if a!=z)/at(z)*prod((z+x)/(T+x) for x in xs)
  change.append(w-m*correction)
 return change+[m]
if __name__=='__main__':
 with open('spectra.csv','w') as f:
  out=csv.writer(f,lineterminator='\n')
  out.writerow(['u','A','B','C'])
  out.writerows(zip(sites,low,high,center))
 with open('probes.csv','w') as f:
  out=csv.writer(f,lineterminator='\n')
  out.writerow(['Q2','A','B'])
  for x in X+extra:out.writerow([4*x,obs(low,x),obs(high,x)])
 best=max(extra,key=lambda x:obs(high,x)/obs(low,x))
 with open('tail.csv','w') as f:
  out=csv.writer(f,lineterminator='\n')
  out.writerow(['T','Q2','u','new mass'])
  for T in map(R,[32,256,65536,2**40]):
   for z,m in zip(sites+[T],perturb(T,best)):out.writerow([T,4*best,z,m])
