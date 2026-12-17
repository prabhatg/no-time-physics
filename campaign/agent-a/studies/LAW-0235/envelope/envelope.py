from flint import arb as A,ctx
ctx.prec=128
p=A('.0086543123993')
c=p/(1-2*p)
L=A('1.99177')
def exclude(u,t,jmode,corner):
    if jmode:
        j=t
        x=u*(j+9-12*u)/2
    else:
        x=t
        j=12*u-9+2*x/u
    if x<A('.001') or x>8 or j<6*u-3 or x>6*u*u*(1+c*u):return 1
    V=x/c+2-u**3
    if V<1 or V<u**3:return 1
    if not V>0:return 0
    v=V.root(3)
    k=12*v-9+2*x/v
    K=j*k+3*c*(v*v*j+u*u*k)
    if K<0:return 2
    d=(x+6*c)*j*k-9*c*(u**3*k+V*j)
    m=3*k+9*c*v*v+(x+6*c)*k/u-9*c*V/u
    n=3*j+9*c*u*u+(x+6*c)*j/v-9*c*u**3/v
    if m<0 or n<0:return 2
    if d>(2-L)*x*m and d>(2-L)*x*n:return 3
    if corner and u>A('.509434') and u<A('.509634') and j>A('.057202') and j<A('.057402'):return 5
    g=m*(4*u-2*x/(3*u)+4*c*u*u)-(1+c*u*u)*K
    h=n*(4*v-2*x/(3*v)+4*c*v*v)-(1+c*v*v)*K
    if g<0 or h<0 or g*h < (c*u*v*(2*m+2*n-K))**2:return 4
    return 0
def cover(a,b,d,e,jmode,corner=True):
    pending=[tuple(A(i) for i in [a,b,d,e])]
    count=[0]*6
    while pending:
        l,r,h,k=pending.pop()
        u=l.union(r)
        x=h.union(k)
        code=exclude(u,x,jmode,corner)
        count[code]+=1
        if code:continue
        assert max(r-l,k-h)>A('1e-12') and count[0]<300000,(u,x,count)
        if r-l>(k-h)/4:
            mid=((l+r)/2).mid()
            pending.extend([(l,mid,h,k),(mid,r,h,k)])
        else:
            mid=((h+k)/2).mid()
            pending.extend([(l,r,h,mid),(l,r,mid,k)])
    print('coverage',a,b,d,e,count)
if __name__=='__main__':
    cover('.33','.7','-.02','50',True)
    cover('.7','10','.001','8',False)
