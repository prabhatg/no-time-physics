from switch import *
from flint import arb_mat
a8,b8,c8,d8,j8,h8=new[2]
assert a8==8
extra=(a,A('.0001'),A(2),A(0),A(1)/6,A(0))
fix=(a8,b8,A(0),A(-2),A(0),A(0))
adj=record(fix)
s=record(extra)
ix=[0,1,3]
L=arb_mat([[gain[i],-heavy[i],s[i]] for i in ix])
assert not L.det().contains(0)
def solve6(x,log=False):
    base0=add(base_g,base_e,adj,mult(-x,add(lose_g,lose_e)))
    sol=L.solve(arb_mat([[target-base0[i]] for i,target in zip(ix,(B,B4,Z))]))
    y,z,h=[sol[i,0] for i in range(3)]
    V=add(base0,mult(y,gain),mult(-z,heavy),mult(h,s))
    assert all(V[i].overlaps(v) for i,v in zip(ix,(B,B4,Z)))
    def wave6(Q):return wave(Q,x,y,z)-Q*h*signal(extra,Q)/B
    c=A('.0652038379215')*V[2].sqrt().sqrt()
    Q=c*c
    gap=wave6(4*Q)-4*wave6(Q)+3-A('.05')
    if log:
        pr('x, y, z, sixth, causal, excess',x,y,z,h,c/MP,gap)
        pr('relative wave differences .25 1 4',*[wave6(u)/shear(5,old,g,u)-1 for u in (A('.25'),A(1),A(4))])
        v=pi**2*V[5]/V[4]**2
        D=Z/V[6]-Z/V[4]
        pr('spinless, transverse, relative QD_P(1) difference',v,(A('1.5')+2/pi**2)*v,D/(1/current(A(1),R)-Z/inputs()[5])-1)
    return gap,all(0<w<1 for w in (y,z,h))
if __name__=='__main__':
    l=A('.01');r=A(1)
    for x in [l,A('.25'),A('.5'),r]:
        print('admissible',solve6(x,True)[1])
    assert solve6(l)[0]>0>solve6(r)[0]
    for i in range(35):
        m=(l+r)/2
        v=solve6(m)[0]
        if v>0:l=m
        elif v<0:r=m
        else:
            print("inconclusive midpoint",i)
            break
    print('root admissible',solve6(l.union(r),True)[1])
    print('signs',solve6(l)[0]>0,solve6(r)[0]<0)
