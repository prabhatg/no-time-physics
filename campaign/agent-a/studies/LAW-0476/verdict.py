"""Projected experiments only. Build the table and check cut decisions over exact rationals."""
import math as m
from scipy.stats import norm,binom,poisson
import z3 as z
import numpy as np
sf=norm.sf
rows=[]
def H(p):
    return -sum(x*m.log2(x) for x in (p,1-p) if x>0)
def add(group,name,cost,a,p):
    assert 0<=a<p<=1
    bits=H((a+p)/2)-(H(a)+H(p))/2
    rows.append((group,cost/bits,name,cost,a,p,bits))
count=0
def prove(rule,opposite):
    global count
    s=z.Solver();s.add(z.Xor(rule,z.Not(opposite)))
    assert s.check()==z.unsat
    for r in [rule,opposite]:
        u=z.Solver();u.add(r);assert u.check()==z.sat
    count+=1
x,y=z.Reals('x y')
j=z.Int('j')
def GE(k):prove(j>=k,j<=k-1)
def LE(k):prove(j<=k,j>=k+1)
def two(c):prove(z.Abs(x)>c,z.And(-c<=x,x<=c))
def bound(mu,se,b,c):
    two(c)
    return 2*sf((c-b)/se),sf((c+b-abs(mu))/se)
# Original pilot, then fresh inversion over all generative and analysis maps.
a,p=bound(1.503508,.22,.1,.666683)
add('A','Xe pilot',40,a,p-.002)
H1,Y=-11.777/42.577,11.777/32.434
F=9.80665/(m.pi*299792458)*1e9
B=[F*np.array([[u-H1,n],[u+.03*Y,n-.87*Y]]) for u,n in
   [(0,1),(.056,.718),(.026,.6),(-.004,.546),(.020,.658)]]
R=np.concatenate([np.diag([1,-1])@np.linalg.inv(t) for t in B])
bias=.015*abs(R).sum(axis=1)
se=.03*np.linalg.norm(R,axis=1)
cut=bias+2.57583*se
ok=[float(r)*x+float(s)*y>float(c) for (r,s),c in zip(R,cut)]
prove(z.And(*ok),z.Or(*[float(r)*x+float(s)*y<=float(c) for (r,s),c in zip(R,cut)]))
miss=max(sf((R@t@k-bias-cut)/se).sum() for t in B for k in
         [[.6377,-.6377],[.638,-.583],[.6445,-.6045]])
add('A','Xe pilot plus signs',260,sf(2.57583),p-.004-miss)
add('A','Ne stand-alone',100,*bound(.595612,.58*m.sqrt(6/240),.04,.27623))
add('A','Three-arm C',650,*bound(.09050337,.004,.003,.013304))
# Fixed point compatibility is a second interval, independent of rejection logic.
for c,u in [(.013304,.0905034),(.666683,1.5035),(1.924289,3.96)]:
    prove(z.Abs(x)+c<u,z.Or(x>=u-c,-x>=u-c))
prove(z.Abs(x-.09050337)>.013304,z.And(x>=.07719937,x<=.10380737))
sig=.66399761
prove(z.And(x>.33,z.Abs(y)<.33),z.Or(x<=.33,y>=.33,y<=-.33))
add('A','Compression and shear',120,max(sf(2.9),sf((sig-.37)/.1)),
    1-sf((sig-.37)/.1)-2*sf(2.9))
U=.1+2.576*.25
prove(z.And(x+U<2,y+U<2),z.Or(x>=2-U,y>=2-U))
s=z.Solver();s.add(x>=0,y>=0,x*y>=4.46275,x<2.1125,y<2.1125)
assert s.check()==z.unsat
add('A','Exclude reciprocal product',250,2*sf(2.576),1-2*sf((2-U-.1)/.25))
# Conditional only. Each programme has a designated primary.
GE(150);GE(2759);GE(2080);GE(231);LE(2);LE(1)
add('B','N=4 majority',80,binom.sf(2079,3000,2/3),binom.sf(2079,3000,5/7))
print("cyclic orientation size,power %.8f %.8f"%(binom.sf(149,250,.5),binom.sf(149,250,7/11)))
print('pair alpha %.7g; tag alpha,power %.7g %.7g'%(binom.sf(230,3000,1/16),
     binom.cdf(1,12,.598),binom.cdf(1,12,.01)))
GE(6)
add('B','Tagged beam design injection',25,10*poisson.sf(5,1),poisson.sf(5,13.10849))
two(1.924289)
add('C','Annual closed control',15,sf((1.924289-.25)/.65)+sf((1.924289+.25)/.65),
    sf((1.924289+.25-3.96)/.65)-.002)
def analog(name,cost,mu0,mu1,n,sd,b,c,tail='>',loss=0):
    se=sd/m.sqrt(n)
    if tail=='abs':
        a,p=bound(mu1-mu0,se,b,c)
    else:
        if tail=='<':
            prove(x<c,x>=c)
            mu0,mu1,c=-mu0,-mu1,-c
        else:prove(x>c,x<=c)
        a,p=sf((c-mu0-b)/se),sf((c-mu1+b)/se)
    add('D',name,cost,a,p-loss)
analog('452 speed',25,m.sqrt(3),m.sqrt(8),32,.5,.1,2.280239,'>',.002)
analog('452 inductance',10,16,3.12,32,1,.3,9.56,'<',.002)
analog('453 fringe',8,1,.5,32,.25,.05,.75,'<',.002)
analog('453 share',20,.5,.453709,32,.03,.005,.476854,'<',.002)
analog('454 optics',10,.25,25/64,32,.08,.015,41/128,'>',.002)
analog('455 radius',8,1.22707,1.25992,16,.02,.003,1.2435,'>',.002)
analog('456 wall',40,1,1.18079,36,.1,.01,1.0904)
analog('456 vortex',40,0,-.032725,64,.02,.002,-.01636,'<')
analog('457 gradient',60,0,.03711,64,.02,.002,.018555)
analog("458 weak lines",15,.240626,.153084,64,.08,.005,.196855,"<")
analog("458 residue",30,1.01729,.50865,64,.32,.020,.76297,"<")
analog('458 release',30,.84405,1.11971,64,.16,.010,.98188)
for label,cost,mu in [('459 work',60,.10),('460 drive',25,1.08808),('461 ring',12,-.562564)]:
    analog(label,cost,0,mu,64,.08,.01,.03576,'abs')
analog('462 frame',9,0,.563079,32,.10,.05,.05+1.96*.1/m.sqrt(32),'abs')
analog('462 pole',3,0,4/3,16,.10,.05,.099,'abs')
analog('462 harmonics',6,0,m.sqrt(2),16,.1,.05,.7071)
analog('463 rotor',7.5,200,204.622,32,4,1,1+1.96*4/m.sqrt(32),'abs')
analog('463 frequencies',2,4,1,16,.20,.05,2.5,'<')
analog('464 direction',5,5.629,10.893,24,3,.75,.75+1.96*3/m.sqrt(24),'abs')
prove(z.And(x<-.05454,y>.13517),z.Or(x>=-.05454,y<=.13517))
add('D','465 ramp',90,sf((.05454-.03)*21/.2)+sf((.13517-.03)*m.sqrt(24)/.2),
    1-sf((.10933-.03-.05454)*21/.2)-sf((.36577-.03-.13517)*m.sqrt(24)/.2))
analog('467 softening',10,0,.35518,12,.12,.03,.11059)
analog('468 memory',15,0,.99,8,.30,.10,.35)
prove(z.And(x>.2,y>.2),z.Or(x<=.2,y<=.2))
add('D','469 switching',20,m.exp(-320*.17**2),1-2*m.exp(-320*.13801**2))
analog('469 curvature',8,1.120,1.156,16,.012,.002,1.138)
GE(416)
add('D','470 tails',35,binom.sf(415,42000,.0087942),binom.sf(415,42000,.0110662))
print(count,'rules: disjoint, exhaustive, both verdicts reachable')
print('|Class|Primary test|kUSD|Size ceiling|Power floor|Bits|kUSD/bit|')
print('|---|---|---:|---:|---:|---:|---:|')
for g,r,n,c,a,p,i in sorted(rows):
    print('|%s|%s|%g|%.5g|%.7f|%.5f|%.2f|'%(g,n,c,a,p,i,r))
