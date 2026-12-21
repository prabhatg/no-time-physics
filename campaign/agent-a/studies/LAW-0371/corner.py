from flint import arb as R, ctx
from fractions import Fraction as F
from foliation import inverse_work
ctx.prec=180
ratio=R('0.766271975028', '0.000000000001')**2*16/(24*R(6).sqrt()/(5*R.pi()))
def show(x):return x.str(10)
print('parent K rounding experiment',show(ratio),'Cassini leading max',show((ratio*R('0.000067')).sqrt()))
for y in [62,43]:
    l=R('0.766271975028')*32*10**6/y
    print('old L/ell first order',y,show(l))
ex=(-R(1)).exp()-(-R(2)).exp()/2
assert ex<R('.31')
print('difference GR / positive pole rival / exponential',F(1,2),F(1,2)+F(1,6),show(ex))
for p in [16,20,24]:
    a=next(R(t[5]) for t in map(str.split,open('balance.log')) if t[:2]==[str(p),'8'])
    print('p alpha1 signed diagnostics',p,a.str(10),*[show((a-c)/(s*s+R('7.7')**2).sqrt()) for c,s in [(20,30),(10,20)]])
    for eps in [R(0),-a/4/10**6]:
        print('illustrative direct coefficient, orientation',eps.str(7),show(eps*R('.0012')**2/2))
count=0
for b in map(F,('0','1/16','-1/16')):
    a=F(1,8);A=1-b;B=1/A;C=2/a;l=F(1,8);L=b+l;Q=2+b+3*l
    for w in map(F,('0','1/3','2/3')):
        z=w*w;M=C-1-A*Q*z/L
        H=[[a,2,0],[2,2-3*Q*z,Q*w],[0,Q*w,-L]]
        for r in map(F,(-1,1)):
            for u in [F(0),F(2),F(-2),(B-1)*r]:
                for s in map(F,(-1,0,1)):
                    work=inverse_work(H,[-r-u,s,-w*r])
                    rem=work-2*B*s*r-(B*B-3*z*B)*r*r-(s+(C-B*(C-1))*r+C*u)**2/M
                    assert rem==-C*((B-1)*r-u)**2
                    assert (rem==0)==(u==(B-1)*r)
                    count+=1
print(count,'mixed-source Hessian checks')
for name,cost,extra in [('GR',0,0),('proper16',1,1),('proper20',0,1),('entire',2,1)]:
    print(name,'failed_or_missing',cost,'extra scales',extra,'total',cost+2*extra)
