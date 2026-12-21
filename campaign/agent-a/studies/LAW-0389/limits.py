from math import exp,log
from flint import arb as R,ctx
ctx.prec=128
rows={int(x):(a,s,h) for x,a,s,h in (map(float,l.split()) for l in open('lee.tsv').readlines()[1:])}
for x,(a,s,h) in rows.items():
    print(x,'exclude',h<1/3,'LR %.7g'%exp((2*a-1/3)/6/s**2))
for i in [-1,0,1]:
    a=rows[56][2]+i*.0005;b=rows[63][2]+i*.0005
    for r in [56+7*(a-1/3)/(a-b),56*exp(log(63/56)*log(3*a)/log(a/b))]:
        print('sign contour',i,'pole %.6f half %.6f mbar %.6f'%(r,r/2,r*.96768751126))
print('Kapner recasts %.5f %.5f'%(2400/5.7**2,.19732698/.0027))
# Full-five absolute bound with Newton gain
n=120
b=R('.02301')
D=R('.02298')**2-R('.01302')**2
def U(j):return b**4/(j*(j+2)*D**2)
def W(j):return 2*b**6/(3*j*(j+3)*D**2)
length=U(n).sqrt()*(W(n-1).sqrt()+W(n+1).sqrt())/(2*n)
G=R('6.675e-11')*10**15
general=2*G*R('.0009')*R('.00162')*R('.028')/(R.pi()*R(n*(n-1)).sqrt())
ideal=n*G*R('.00067')*R('.00122')*length
k=(2*R(1900).log()).sqrt()
for name,q in [('broad',general),('annulus',ideal)]:
    for y,sig in [(R('1.7113'),R('.0395')),(R('.808'),R('.0107'))]:
        for g,d in [('1','.05'),('1','0'),('1.10','.05')]:
            cap=1000*(31*q/((y-k*sig)/R(g)-R(d))).sqrt()
            test=20 if name=='broad' else 2
            top=R(g)*(31*q*10**6/test**2+R(d))
            print(name,float(y),g,d,'mm',cap.str(10),'at',test,'mm upper LR',(-((y-top).max(R(0))/sig)**2/2).exp().str(7))
