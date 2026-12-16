from score import A,old,reading,X,n,m,d,norm,emit
def moments(cutoff):
    w=[(x/cutoff).expint(2)*cutoff for x in X]
    return (sum(2*(s+t)*j for s,t,j in zip(n,m,w))/norm,
            sum(2*A(str(v))*j for v,j in zip(d,w))/norm)
e,c=moments(A(1))
f,g=moments(A(2))
det=e*g-c*f
assert abs(det)>0
base=reading(old.w,1)
rival=reading(old.v,1)
u=rival[0]-base[0]
v=rival[2]-base[2]
s=A('.04')
a=s+(u*g-f*v)/det
b=s+(e*v-u*c)/det
emit('det,base1,base2,rival1,rival2',det,a,b,"400000000","400000000")
emit('max_divided_by_100', (old.a[10]+a+b)/100, (old.b[10]+s+s)/100)
assert a>0 and b>0 and old.a[10]+a+b<1 and old.b[10]+s+s<1
E=base[0]+a*e+b*f
K=base[2]+a*c+b*g
assert E.overlaps(rival[0]+s*(e+f))
assert K.overlaps(rival[2]+s*(c+g))
emit('same_entropy,contact,net',E,K-E,K)
