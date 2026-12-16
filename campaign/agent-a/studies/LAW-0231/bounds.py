"""Rigorous enclosure for continuous ranges. Arithmetic in midpoint radii."""
from flint import arb as F,acb as C,ctx
ctx.prec=120
s,t=F('13.1779289617'),F('13.4100382829')
def part(r,w,m):
    x=w*r
    z=(m-w*w).sqrt()*r if m else C(0,-x)
    return ((F(4)/3 if m else 1)*(z*z+3*z+3)-2*x*x*(1+z)+x**4)*(-z).exp()/r**5
def fields(R,w,b,j):
    for r in [R,R+b,R+2*b]:
        f=part(r,w,0)
        if j:f+=(j*t*part(r,w,s)+s*part(r,w,t))/(t-s)
        yield f
def ref(j,w=F(5)/2):
    u,v,z=fields(F(1),w,F(1),j)
    return v/u,z/u
def cert(truth,j,lo,hi):
    target=ref(truth)
    tol=F(2)/1000
    stack=[((lo,hi),(-1,1),(-1,1))]
    tested=0
    # binary floats on a dyadic subdivision only
    while stack:
        box=stack.pop()
        tested+=1
        R,f,d=[F((a+b)/2,(b-a)/2) for a,b in box]
        u,v,z=fields(R,(1+f/1000)*5/2,1+d/1000,j)
        if any(abs(y-x*u)>tol*abs(u) for x,y in zip(target,[v,z])):continue
        sizes=[(b-a)*c for (a,b),c in zip(box,[1,.0025,.001])]
        if max(sizes)<.00001 or tested>80000:
            print('unresolved box',box)
            return False,tested
        k=sizes.index(max(sizes))
        a,b=box[k]
        mid=(a+b)/2
        for pair in [(a,mid),(mid,b)]:stack.append(box[:k]+(pair,)+box[k+1:])
    return True,tested
if __name__=='__main__':
 for truth in [1,-1]:
    print('reference',truth,*ref(truth))
    for j in [1,-1,0]:
        for lo,hi in ([(.25,.953125),(1.046875,8)] if j==truth else [(.25,8)]):
            print('truth test range excluded boxes',truth,j,lo,hi,*cert(truth,j,lo,hi))
