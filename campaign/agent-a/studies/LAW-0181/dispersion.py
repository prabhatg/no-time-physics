from math import log1p,sinh,sin,asinh,sqrt,pi,cos
for m in (.4,.2,.1,.05,.01,0):
    h=log1p(m)
    a=sqrt(h/(1+m)*(1+1/sinh(h))) if m else 1.
    print('mass',m,'rest %.10g rest-subtracted limiting coefficient %.10g'% (h,a))
    for k in (16,32,64,128,256):
        for d in (1,2,3):
            p=2*pi/k
            s=d*sin(p)**2
            M=m+d*(1-cos(p))
            A=s+M*M
            B=1+M
            E=2*asinh(.5*sqrt(A/B))
            q=2*sqrt(d)*sin(p/2)
            w=2*asinh(q/2)
            vf=sqrt(d)*sin(p)*(2*B*(cos(p)+M)-A)/(2*B*B*sinh(E))
            vg=sqrt(d)*sin(p)/sinh(w)
            v=sqrt(E**2-h**2)/w
            print(k,d,'photon %.9f carrier %.9f ratio %.8f groups %.8f %.8f pass'%(w,E,v,vg,vf),abs(v-1)<.01)
            assert E>=h and w>0
