from spectrum import *
from flint import arb,ctx
ctx.prec=320
def vis(tag,L,odd):
    r,s=models[tag]
    def q(x):return arb(x.numerator)/x.denominator
    B,Bx,C,Cx,t,D=exact(tag)
    y=[(arb.pi()*i/(2*L)).cos()**2 for i in range(L+1)]
    def Q(j):return y[min(j%(2*L),(-j)%(2*L))]
    def bary(r):return list(map(q,r))
    r,s=bary(r),bary(s)
    def poly(r,x,y,z):
        return 1+2*r[1]*(x+y+z)+4*r[2]*(x*y+y*z+z*x)+8*r[3]*x*y*z
    def line(x,y,z):
        B=poly(r,x,y,z);C=poly(s,x,y,z)
        E=((q(Lambda)-B)/C-1).acosh()
        Z=54/(C*E.sinh())
        f=(-E).exp()
        return [Z*(f**t+f**(16-t))/(1-f**16) for t in [2,3,4]]
    v=[arb(0)]*3
    for b in range(L//2+1):
        for c in range(b+1):
            mult=(1 if b==c else 2)*(1 if b in [0,L//2] else 2)*(1 if c in [0,L//2] else 2)
            g=[line(Q(2*a+odd),Q(2*b),Q(2*c)) for a in range(L)]
            for a,w in enumerate(g):
                for t in range(3):v[t]+=mult*w[t]*g[(a-1)%L][t]/L**3
    return v
if __name__=='__main__':
    print('tag L radius maxAbsBound absDiff_t2 relDiff_t2 slopeDiff_23 periodicMinusSharedEdge inverseGap')
    for tag in ['tetra','flat']:
        B,_,C,_,t,D=exact(tag)
        radius=float((B+2*C)/Lambda)
        for L in [4,6,8,12,16,24,32]:
            v=vis(tag,L,0);w=vis(tag,L,1)
            bound=2*radius**L*(1+L*(1-radius))/((K+.01)*(1-radius))**2
            for u,z in zip(v,w):assert abs(u-z)<bound
            assert abs(v[0]-w[0])>0 and abs(v[0]*w[1]-w[0]*v[1])>0
            p=np.array([2*np.pi/L,0,0])
            gap=acosh(t)+mode(tag,p)[0]-2*mode(tag,p/2)[0]
            print(tag,L,*['%.8g'%float(z) for z in [radius,bound,abs(v[0]-w[0]),abs(1-w[0]/v[0]),abs((v[0]*w[1]/w[0]/v[1]).log()),gap,1/gap]])
