"""Exact three-pulse characteristic geometry. Arguments in ray labels."""
from fractions import Fraction as R
from itertools import product
from csv import writer
bits=(0,1)
def cases():
    return product(bits,bits,range(1,4),bits)
def offsets(d):
    return R(d,4),R(1-d,4)
def clip(a,width):
    return min(width,max(0,a))
def geometry(high,d,g):
    df,dg=offsets(d)
    return [(32+df,4),(36+df+g,2+6*high)],[(dg,9)]
def phase(t,pulses):
    # k times cumulative energy
    return sum((clip(t-a,w) for a,w in pulses),R(0))/4
def inv(z,pulses):
    # invert l - k integral energy(l), positive slope at every kink
    for a,w in pulses:
        r=a-phase(a,pulses)
        if z<r:return a+z-r
        if z<=r+R(3,4)*w:return a+(z-r)*R(4,3)
    return z+sum((R(w) for _,w in pulses),R(0))/4
def time_at(x,label,F,G,left):
    if left:
        s=label;r=inv(s-phase(s,F)-2*x,G)
    else:
        r=label;s=inv(2*x+r-phase(r,G),F)
    u=s+phase(r,G);v=r+phase(s,F)
    assert u-v==2*x
    return (u+v)/2
def overlap(x,d,g,i,width):
    # z=y+off between incoming labels, affine on each collision rectangle
    df,dg=offsets(d)
    off=R(4,3)*(df-dg-2*(x-16)+(3+g)*i)
    return max(0,min(width,9-off)-max(0,-off))
def probe(x,d,g,w):
    return sum((overlap(x,d,g,i,l) for i,l in enumerate([4,w])),R(0))/6
def endpoints(x,d,g,w):
    # independent clipping by four boundary-crossing times
    F,G=geometry(int(w==8),d,g)
    return sum(max(0,min(time_at(x,f+width,F,G,True),time_at(x,G[0][0]+9,F,G,False))-
                   max(time_at(x,f,F,G,True),time_at(x,G[0][0],F,G,False))) for f,width in F)*R(2,15)
def run():
    with open('stations.csv','w') as out,open('exits.csv','w') as out2:
        w=writer(out,lineterminator='\n');v=writer(out2,lineterminator='\n')
        w.writerow(['high','dF_bit','gap','x','trace_F1','trace_F2','trace','bare_integral_T','bare_integral_E','tapped_integral_T','tapped_integral_E'])
        v.writerow(['high','dF_bit','gap','xmin','xmax','trace16','trace18','trace_area','F1_front','G_front','F2_front','F_delay','G_delay','support_impulse'])
        for high,d,g in product(bits,bits,range(1,4)):
            F,G=geometry(high,d,g)
            width=F[1][1]; IF=R(4+width,8); IG=R(9,8)
            corner=[]
            for s,l in F:
                for u,r in product((s,s+l),(G[0][0],G[0][0]+9)):
                    corner.append((u+phase(r,G)-r-phase(u,F))/2)
            assert 4<min(corner)<=max(corner)<28
            # independent piecewise-linear spatial quadrature with exact knots
            points=sorted(set([R(0),R(2),R(30),R(32),*corner,R(16),R(18),R(287,16),R(289,16)]))
            vals=[]
            for x in points:
                a=R(overlap(x,d,g,0,4),6);b=R(overlap(x,d,g,1,width),6)
                z=probe(x,d,g,width)
                assert z==endpoints(x,d,g,width)
                vals.append(z)
                if abs(x-18)<=R(1,16):
                    assert a==0 and (R(35,36)<=z<=R(4,3) if high else R(1,4)<=z<=R(1,3))
                T=IF+IG-(IF/8 if x<4 else IG/8 if x>28 else 0)
                w.writerow([high,d,g,x,a,b,z,IF+IG,IF+IG+z,T,T+z])
            area=sum((b-a)*(s+t)/2 for a,b,s,t in zip(points,points[1:],vals,vals[1:]))
            assert area==4*IF*IG
            f1=time_at(0,F[0][0],F,G,True)
            f2=time_at(0,F[1][0],F,G,True)
            gt=time_at(32,G[0][0],F,G,False)
            v.writerow([high,d,g,min(corner),max(corner),probe(16,d,g,width),probe(18,d,g,width),area,f1,gt,f2,2*IG,2*IF,IF-IG])
            # every direction post-collision keeps all the original profile labels
            for left,pulses,delay,exit_x in [(True,F,2*IG,0),(False,G,2*IF,32)]:
                for a,l in pulses:
                    for m in range(33):
                        t=a+R(m*l,32)
                        assert time_at(exit_x,t,F,G,left)==t+(0 if left else 32)+delay
            print(high,d,g,'x-range',min(corner),max(corner),'trace16,18',probe(16,d,g,width),probe(18,d,g,width),'area',area)
if __name__=='__main__':run()
