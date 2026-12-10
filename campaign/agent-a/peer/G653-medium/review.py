"""Post-score reply to #140. Pure rational ray crossings. No imports from the study."""
from fractions import Fraction as F
import csv

def path(v,u,stop,rate):
    # Signed traveller worldlines z=bt+d, each segment ending at tmax.
    t1=stop/v
    final=2*t1
    assert final.denominator==(final*rate).denominator==1
    assert v<u
    n=int(final);m=int(final*rate)
    h=[];x=[]
    for i in range(1,n+1):
        # An outgoing ray satisfies z = u(t-i).
        for b,d,tmax in [(v,0,t1),(-v,2*stop,final)]:
            t=(u*i+d)/(u-b)
            if t<=tmax:break
        assert i<=t<=final
        h.append(rate*t)
    for j in range(1,m+1):
        t=j/rate
        z=min(v*t,2*stop-v*t)
        x.append(t+z/u)
    assert h[-1]==m and x[-1]==n
    for y in [h,x]:assert all(b>a for a,b in zip(y,y[1:]))
    return h,x

def plus(a,b):return a[0]+b[0],a[1]+b[1]
def boost(z,v,g):
    e,p=z
    return g*(e+v*p),g*(p+v*e)
def check_vertex(ray,frame,g,launch):
    # In each independent device frame choose a timelike balancing packet.
    e,p=boost(ray,-frame,g)
    assert e>0
    ballast=(abs(p)+1,-p)
    stored=(e+ballast[0],F(0))
    assert ballast[0]**2>p*p
    total=plus(ray,boost(ballast,frame,g))
    if launch:assert boost(stored,frame,g)==total
    else:assert total==boost(stored,frame,g)
    return e

def measurement(g,v,wf,wb):
    assert g*g*(1-v*v)==1
    # Set E=1 in home, identical for the two opposite probes. The local
    # emission energies need not coincide. No change of the packet en route.
    outgoing=(F(1),wf);incoming=(F(1),-wb)
    a=check_vertex(outgoing,0,1,True)/check_vertex(outgoing,v,g,False)
    b=check_vertex(incoming,v,g,True)/check_vertex(incoming,0,1,False)
    if wf==wb:assert 1/a+b==2*g
    return a,b

records=[]
for m in (9,12,15):
    medium=path(F(3,5),F(3,4),3*m,F(3,5))
    direct=path(F(4,5),F(1),4*m,F(3,5))
    assert medium==direct
    h,x=medium
    assert h[m-1]==3*m and x[3*m-1]==9*m
    print('Stop',3*m,'matches',4*m,'on all',len(h)+len(x),'stamps. Slopes',h[0],x[0])
    for way,a,b in zip(['H2X','X2H'],medium,direct):
        records.extend((m,way,i,t1,t2) for i,(t1,t2) in enumerate(zip(a,b),1))
with open('stamps.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['M','direction','pulse','medium','direct'])
    w.writerows(records)
h,x=path(F(5,13),F(3,4),45,F(3,4)*F(12,13))
assert (h[0],x[0])==(F(27,19),F(59,27))
print('Second motion, stop 45:',len(h),len(x),'ticks. Slopes',h[0],x[0])

for name,w1,w2 in [('medium',F(4,3),F(4,3)),('massive',F(3,4),F(3,4)),
                   ('mixed',F(3,4),F(4,3)),('tuned',F(11,9),F(7,3))]:
    for sign in (1,-1):
        # The tuned challenge changes both mode choices when the leg reverses.
        wf,wb=(w2,w1) if name=='tuned' and sign<0 else (w1,w2)
        a,b=measurement(F(5,4),sign*F(3,5),wf,wb)
        if name=='tuned':assert a==b==F(3)**sign and 1/a+b==F(10,3)
        if name=='mixed':assert 1/a+b!=F(5,2)
        print(name,sign,'w',wf,wb,'a',a,'b',b,'1/a+b',1/a+b)

# After inspecting the mixed case, test the cancellation under reversal.
for wf,wb in [(F(3,4),F(4,3)),(F(4,3),F(3,4))]:
    ab=[measurement(F(5,4),s*F(3,5),wf,wb) for s in (1,-1)]
    assert sum(1/a+b for a,b in ab)/2==F(5,2)
print('Fixed mixed modes, reversal average 5/2. The tuned switch evades the average.')
