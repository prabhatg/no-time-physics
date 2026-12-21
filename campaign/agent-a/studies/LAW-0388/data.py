"""Lee thesis 11.4 and A.1. Profile comparisons use one observation vector."""
from math import sqrt,log,exp
from itertools import product
from flint import arb as R,ctx
ctx.prec=160
rows={int(i):(mu,sig,-neg,pos,c) for i,mu,sig,neg,pos,c in
      [list(map(float,l.split())) for l in open('lee.tsv').readlines()[1:]]}
def lr(i,a):
    m,s,_,_,_=rows[i]
    return exp(a*(2*m-a)/(2*s*s))
for i,(m,s,d,p,c) in rows.items():
    print(i,'exclude',d<1,'quadratic gain %.6f actual %.6f LR− %.9g LR+ %.9g'%((m/s)**2,274.99-c,lr(i,-1),lr(i,1)))
for a in (-1,0,1):
    print('prior',a,'evidence %.10f'%(sum(lr(i,a) for i in (20,22,25,28,32))/5))
def cross(a,b):
    return 25+3*(a-1)/(a-b),25*exp(log(28/25)*log(a)/log(a/b))
for t in (0,-1,1):
    print('rounding',t,'linear %.6f log %.6f'%cross(rows[25][2]+t*.005,rows[28][2]+t*.0005))
def projection(points,weights):
    b=sum(w*rows[i][0]/rows[i][1]**2 for i,w in zip(points,weights))
    q=[abs(w)/rows[i][1]*sqrt(1-(rows[i][0]/rows[i][1])**2/274.99) for i,w in zip(points,weights)]
    return [b*b/274.99+x*x-2*b for x in (max(0,2*max(q)-sum(q)),sum(q))]
for w in [(-.5,-.5),(-.2,-.2),(.5,-.25)]:
    print('25+50',w,'deviance %.7f %.7f'%tuple(projection([25,50],w)))
# Cauchy bound for the 120th harmonic. In SI, final conversion to fN m.
n=120
b=R('.02301')
D=R('.02298')**2-R('.01302')**2
def U(j):return b**4/(j*(j+2)*D**2)
def W(j):return 2*b**6/(3*j*(j+3)*D**2)
length=U(n).sqrt()*(W(n-1).sqrt()+W(n+1).sqrt())/(2*n)
G=R('6.675e-11')*10**15
general=2*G*R('.0009')*R('.00162')*R('.028')/(R.pi()*R(n*(n-1)).sqrt())
ideal=n*G*R('.00067')*R('.00122')*length
# Recompute a uniform bound C on z²(G−ell) from H(z), LAW-0386.
ell=R(6).sqrt()*105/400
B=8*R.pi()/R(24).sqrt()*R('1.01')
bound=ell*(9*B).max(R('1.08')*8*R.pi()*(1+B/9))
print('check C',bound.str(10))
assert bound<31
k=(2*R(1900).log()).sqrt()
for name,q in [('broad',general),('annulus',ideal)]:
    print(name,'q',q.str(10))
    for run,y,sig in [(6276,R('.808'),R('.0107')),(6373,R('1.7113'),R('.0395'))]:
        for gain,d in [('1.10','.05'),('1.20','.10')]:
            limit=1000*(31*q/((y-k*sig)/R(gain)-R(d))).sqrt()
            print(run,gain,'limit mm',limit.str(10))
            if gain=='1.10' and run==6373:
                for mm in ([10,20,30] if name=='broad' else [1,2,3]):
                    top=R(gain)*(31*q*10**6/mm**2+R(d))
                    print(mm,'mm profile upper',(-((y-top).max(R(0))/sig)**2/2).exp().str(8))
