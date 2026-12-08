"""Exact symbolic checks of the single-station clock gauge and signed-current readouts."""
import sympy as s
from fractions import Fraction as F
import csv
q,r,b,ds,dh,t,u,l,w,g=s.symbols('q r b ds dh t u l w g',real=True)
stamp=lambda t,delay:r*(t+delay)+b
assert s.expand(stamp(q,dh)-stamp(q,ds)-r*(dh-ds))==0
assert s.expand(r*(q+ds-g)+b+r*g-stamp(q,ds))==0
assert s.expand(w*((u+g)-(t+g))-w*(u-t))==0
# For one outward and one inward report before the middle laser gate.
K=lambda x:1-x*x/2
assert s.expand(w*((K(t+g)-K(u+g))-(K(t)-K(u)))-w*g*(u-t))==0
# Nonnegative causality plus a separately measured rod transit floor.
h=F(6,100); store=F(30,100); heat=F(46,100)
bounds=[]
for heat_f,store_f in [(h,store-h),(heat-h,h)]:
    assert min(heat_f,heat-heat_f,store_f,store-store_f)>=h
    bounds.append(float(heat_f-store_f))
assert bounds==[-.18,.34]
with open('exact-checks.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['identity','result'])
    w.writerows([('paired pilot gives rate times difference','exact'),('common clock epoch and directional-transit shift','exact'),
                 ('equal translation leaves stored-area reading invariant','exact'),('atom phase from first-half signed pair acquires weight times delay times residence','exact'),
                 ('minimum differential delay, turns',bounds[0]),('maximum differential delay, turns',bounds[1])])
