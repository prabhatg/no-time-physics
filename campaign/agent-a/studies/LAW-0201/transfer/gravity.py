from flint import arb as A,ctx
from z3 import *
ctx.prec=200
a,e,g,d,x,b=Reals('a e G d x b')
s=SolverFor('QF_NRA')
# d = pi G/a^2 and x = 1-exp(-d), b is pi
s.add(a>0,e>0,g>0,b>3,d*a*a==b*g,x*(1+d)>=d,3*x<=32*a*e,
      b*g*(3-32*a*e)>32*a*a*a*e)
assert s.check()==unsat
print('necessary gravity scale',s.check())
s=SolverFor('QF_NRA')
s.add(a>0,e>0,g>0,b>3,d*a*a==b*g,x*(1+d)>=d,3*x<=32*a*e,
      16*a*e<=1,g>11*a*a*a*e)
assert s.check()==unsat
print('small pitch relaxed bound',s.check())
# 1−exp(−d) ≥ d/(1+d). Lower enclosure of temporal exponent.
C=min(A(t.split()[-1])/10**10 for t in open('moments.log') if t.startswith('sum'))
for k in (4,6,8,9,10,12,16,24,32,48):
 a=A(1)/2**k;d=C/(2*a*a)
 theta=1-3*(1-(-d).exp())/8
 E=-theta.log()/(4*a)
 g=32*a**3/((3-32*a)*A.pi())
 print('k',k,'E lower ppm',int((E*10**6).floor().unique_fmpz()),'unit visibility G ceiling 1e-48',int((g*10**48).ceil().unique_fmpz()))
# Freeze the independent D-infinity comparison at the nine parent counts.
import csv
for r in csv.DictReader(open('../kernel/scales.csv')):
 t=next(t.split() for t in open('moments.log') if t.split()[:4]==['sum',r['L'],r['j'],'8'])
 assert t[4]==r['N'] and int(t[-1])//10==int(r['Dinf'])
 assert int(t[-2])//10==int(r['e2'])
print('nine contact and electric results agree on 1e-9 grid')
