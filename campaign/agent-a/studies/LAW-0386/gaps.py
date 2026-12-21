from locus385 import R,P,pi,r0,lip,scale,D,coef,N
ell=R(6).sqrt()/4*105/100
m=(pi/8).sin()
p=1+3/m
q=1+R(15)/(2*m)+R(21)/(2*m**2)
r=1+R(57)/(4*m)+R(189)/(4*m**2)+42/m**3
bd=8*pi/(m**6*512**2)*(p+q/50+3*r/100)/(512*ell*pi)
assert bd<R('.04')
print('large M derivative',bd.str(8))
def gate(a,b,u):
 x=a.union(b)
 d,e,f,g=lip(x)
 y=(d+e/50+3*f/100).imag
 dy=(e+f/50+3*g/100).imag
 if (y>0 if u else y<0 or dy<pi*ell*x*R('.04')):return 1
 assert b-a>R('1e-10')
 c=(a+b)/2
 return gate(a,c,u)+gate(c,b,u)
print('range above .001',gate(r0,R(8),True),gate(R(8),R(512),False))
assert R('.04')*18+R('13.035')/18 < R('1.445') < 1/ell+R('.6916')
