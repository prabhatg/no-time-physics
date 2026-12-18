"""Certify implications and seek explicit rivals. SMT files replay with Z3 CLI."""
from z3 import *
from pathlib import Path
from fractions import Fraction as F
import sys
def gate(name,*cond,witness=False):
    s=Solver();s.add(*cond)
    if '--write' in sys.argv:
        Path('smt').mkdir(exist_ok=True)
        Path('smt/'+name+'.smt2').write_text(s.to_smt2())
    r=s.check()
    assert r==(sat if witness else unsat)
    print(name,r)
a,b,c,d,e,r=Ints('a b c d e r')
gate('interlace',r>=0,r<=1,a>=b,b>=c,c>=d,d>=e,e>=r,a<=15,a%2==r,a*(a+18)-2*(b+c+d+e)-r>486)
gate('odd_limit',a==15,b==1,c==1,d==1,e==1,r==1,a*(a+18)-2*(b+c+d+e)-r==486,witness=True)
gate('two_nulls',3*a+4*b+5*c==0,4*a-3*b-5*d==0,5*a+3*c-4*d!=0)
gate('minor',a*5+b*3==1,witness=True)
gate('quartet',a>=0,a<32,a%4==0,a%32!=0,witness=True)
gate('forbidden',4*a+2==0)
gate('dirac',-3-2+5+4*a==0,witness=True)
x,y,z,t,p,h=Reals('x y z t p h')
gate('transfer',t>0,x*t*(1-y*t)<=z+t*h,h<x*(1-y*t)-z/t)
gate('corner',x>0,y>0,z>y,x*y*y==1,x*z*z<=1)
gate('bath',x>0,x<1,z>1,p>0,p<1,p*x*x+(1-p)*z*z==1,p*x*x<RealVal("0.000001"),witness=True)
gate('leak',t>0,t*t*p<=x*x,p>(x/t)**2)
gate('mirror_weight',x>0,x<=1,y>0,p==x*y,p==0)
gate('thin',x>=0,x<=1,x*(1-x)+x*x!=x)
gate('gain',2*x<(z-y)/10,z-x-y-x<=9*(z-y)/10)
gate('detector',0<x,x<1,y==x*x,y>0,y!=x,witness=True)
gate('suppression',x>=0,y>=8,x*y<=RealVal('.14162'),x>RealVal('.018'))
gate('budget',x<=RealVal('27/80'),9-4*x<RealVal('153/20'))
gate('no_unique_scale',x>0,y>0,x!=y,x*y==1,witness=True)
for line in Path('neutral.log').read_text().splitlines():
    if line.startswith("common energy"):
        o,m=map(int,line.split()[-2:])
    if line.startswith('V u'):
        import re
        i,j,k,l=map(int,re.findall(r'\d+',line)[-4:])
        label='box'+line.split()[2]+('_unit' if line.split()[3]=='1' else '_weak')
        gate(label,x>=i,x<=j,y>=k,y<=l,x+z<=o,y+z>=m,Or(x<=0,x>=y))
        if label=="box8_unit":gate("forgotten_correlation",x>=i,x<=j,y>=k,y<=l,x>=y,witness=True)
