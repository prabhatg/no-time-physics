"""Joint score. Arb quadrature including the first rejected targets."""
from clock import reduced, direct, R, pi, root, acb
def Hf(n,j):
    # Integrate via r=T*v, y=T*T-r*r and R_i of 0370. Avoid logs by collecting H-f.
    l=pi*n/24
    def integrand(t,analytic):
        y=1-t*t
        z=l*y*y
        return t*t*(6-5*y-j*(72-44*y-13*y*y)/15)*(1-9*z+8*z*z-4*z**3/3)*(-z).exp()
    lo=R(0) if l<625 else (1-25/l.sqrt()).sqrt()
    v=acb.integral(integrand,lo,1,deg_limit=230,abs_tol=1e-82,rel_tol=1e-82)
    assert v.imag.contains(0)
    return -4*pi*n*R(n).sqrt()/(15*root)*(v.real+R(0,'1e-230'))
def joint(p):
    n=2**p
    d0,d1=[Hf(n,j) for j in [0,1]]
    assert not (d0-d1).contains(0)
    J=d0/(d0-d1)
    for j,g in enumerate((d0,d1)):
        assert (5*g/2-reduced(n,j,-6)).contains(0)
    print('p, H-f endpoints, J',p,*['%.13g'%float(x) for x in (d0,d1,J)])
    if J<0 or J>1:
        print('outside convex hull',p)
        assert p<16
        return
    def mix(x0,x1):return (1-J)*x0+J*x1
    f=mix(*(reduced(n,j,None) for j in [0,1]))
    assert f>0
    for off in [-1,1]:
        assert not (d0+(J+R(off)/1000)*(d1-d0)).contains(0)
    data={}
    for k in [0,4,6,8,12]:
        delta=mix(*(reduced(n,j,-k) for j in [0,1]))
        data[k]=delta
        assert (delta-(k-6)*data[0]/(-6)).contains(0)
        if p<=8:
            a,b=[direct(n,j,-k) for j in [0,1]]
            assert max(abs(delta-mix(a[0],b[0])),abs(f-mix(a[1],b[1])))<R('1e-7')
        a=2*delta/f
        norm=pi*n*delta
        assert max(x.rad() for x in (J,f,delta,a,norm))<R('1e-12')
        if p>=16:
            if k==6:assert delta.contains(0)
            else:assert delta*(k-6)>0
            if p>=36:assert abs(norm-3*R(k-6)/4)<R('.01')
        print(p,k,*['%.12g'%float(x) for x in [f,norm,a,-4*a*10**6,1-2*a]],
          int(abs(norm-R(k-6)/2)<R('.01')),int(a>0 and a<R('.5')),
          int(abs(4*a*10**6)<62),int(abs(4*a*10**6)<43))
    return 2*data[8]/f,J
if __name__=='__main__':
    print('p k f pi*rho*delta alpha alpha1_ppm conditional_Gcos_over_GN original_asymptote healthy_common_cone ppm62 ppm43')
    for p in [4,8,16,20,24,32,36,48,80]:
        joint(p)
