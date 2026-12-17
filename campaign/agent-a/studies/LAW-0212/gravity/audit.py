from six import *
for m in [False,True]:
    l,h=map(A,['.4157692','.4157696'] if m else ['.44306157','.44306159'])
    left,right=result(l,m),result(h,m)
    assert left>0>right
    y,z,q,V=apply(l.union(h),m)
    assert 0<y<1 and ((0<z<1) if m else z==0)
    u=q*pi**2*V[5]/V[4]**2
    assert u>1
    pr('five x low high, opposite signs, extra spinless',l,h,left.lower(),right.upper(),u)
l=A('.4162526');h=A('.4162531')
assert solve6(l)[0]>0>solve6(h)[0] and solve6(l.union(h))[1]
pr('six x low high, opposite signs',l,h,solve6(l)[0].lower(),solve6(h)[0].upper())
for row in light:
    assert row[0]<A('.0001')<A('.02')<row[1]
# Independent differentiation of the substituted shear antiderivative.
import sympy as sym
y,a,q=sym.symbols("y a q", positive=True)
L=sym.atanh(y)
k=sym.sqrt(1+a/q)
v=2*(L-k*sym.atanh(y/k))
t=a/(1-y*y)
for n in (1,3,5):
    if n>1:v=(1+a/q)*v-2*a/q*(L-sum(y**i/i for i in range(1,n-1,2)))
    assert sym.cancel(sym.diff(v,y)-y**n*sym.diff(t,y)/(t+q))==0
    assert v.subs(y,0)==0
print('shear primitives 1,3,5 independently differentiated')
