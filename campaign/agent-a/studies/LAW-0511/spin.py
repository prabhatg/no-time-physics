"""Independent Peierls tests. Run python3 -B spin.py with mpmath."""
import mpmath as m
m.mp.dps=55
t=m.mpf('0.5')
d=1-t
P=m.zeros(5)
P[4,4]=1
def B(r,f):
    A=m.diag([t,1,1,1,1])
    for j in range(4):
        A[j,j+1]=A[j+1,j]=-r*(f if j==3 else 1)
    return A

def show(label,*xs):
    print(label,*[m.nstr(z,12) for z in xs])

def check(rs):
    r=m.mpf(rs)
    A=B(r,7)
    ev,L=m.eigsy(A)
    b=ev[0]
    v=L[:,0]
    if v[0]<0:v=-v
    assert min(v)>0 and b>0
    G=(b*m.eye(5)+A)**-1
    e4=m.eye(5)[:,4]
    dot=lambda x,y:m.fdot(x,y)
    D=2*r*v[3]*v[4]
    S=r**2*v[4]**2*G[4,4]
    h=D+S
    c=m.sqrt(2*b*h)
    j=r*v[4]**2
    g=2*S/h
    print('r',rs)
    show('gap curvature ccurv',b,2*h,c)
    show('D S g',D,S,g)
    show('jlight jlight/c fraction_light_of_S',j,j/c,j*j/(2*b*S))
    show('h g jlight relative_to_leading',h/(14*r**8/d**7),
          g/(7*r*r/((1+t)*d)),j/(49*r**9/d**8))
    # Gap-independent upper bound on the pair vertex and P3 saturating example.
    U0=(b+ev[4])*S/(r*c)
    assert j/c<=U0
    show('j_over_c_upper_with_S',U0)
    S3=r*r*v[3]**2*G[3,3]
    j3=r*v[3]**2
    c3=m.sqrt(2*b*S3)
    assert j3/c3<=(b+ev[4])*S3/(r*c3)
    show('sharp_S3/r8 j3/c3/r3',S3/r**8,j3/c3/r**3)
    # Rotate the large-current direction in the high-energy sector.
    rho=m.sqrt(v[3]**2+v[4]**2)
    U=m.matrix([0,0,0,-v[4],v[3]])/rho
    V=m.matrix([0,0,0,v[3],v[4]])/rho
    aa=r*r*rho*rho*dot(U,G*U)
    bb=r*r*rho*v[4]*dot(U,G*e4)
    w=(-bb+m.sqrt(bb*bb+aa*D))/aa
    R=P+w*(U*V.T+V*U.T)
    show('matched_rival_w',w)
    # An explicitly weak velocity eigenvalue can repair the pair vertex.
    Qout=(c/r)*(v*v.T)
    assert abs(r*dot(v,Qout*v)/c-1)<m.mpf('1e-45')
    assert abs(r*r*dot(Qout*v,G*Qout*v)/h-1)<m.mpf('1e-45')
    show('outside_class_delta',c/r)
    p=m.mpf('1e-9')
    for name,Q in [('original',P),('rival',R)]:
        # All zero-spatial-momentum interband current elements from the light doublet.
        J=r*(L.T*Q*v)
        spectral=m.fsum(J[k]**2/(ev[k]+b) for k in range(5))
        assert abs(abs(J[0])-j)<m.mpf('1e-47')
        assert abs(spectral/(S if name=='original' else h)-1)<m.mpf('1e-44')
        assert abs(dot(J,J)-r*r*dot(Q*v,Q*v))<m.mpf('1e-48')
        show(name+' absolute_J',*[abs(x) for x in J])
        show(name+' g sum_J2',2*spectral/h,dot(J,J))
        # Full real ten-component spin block at two momenta, without a projected expansion.
        def energy_and_current(x):
            z=1-m.cos(x)
            f=7-2*z if name=='original' else 7-z**2/6
            df=-m.sin(x)*(2 if name=='original' else z/3)
            C=B(r,f)
            Cp=m.zeros(5)
            Cp[3,4]=Cp[4,3]=-r*df
            H=m.zeros(10)
            Hp=m.zeros(10)
            H[:5,:5],H[5:,5:]=C,-C
            Hp[:5,:5],Hp[5:,5:]=Cp,-Cp
            H[:5,5:]=H[5:,:5]=r*m.sin(x)*Q
            Hp[:5,5:]=Hp[5:,:5]=r*m.cos(x)*Q
            levels,states=m.eigsy(H)
            assert levels[5]>b and levels[4]<-b
            vec=states[:,5]
            return levels[5],dot(vec,Hp*vec)
        E,I=energy_and_current(p)
        ratio=(E-b)/(p*p*h)
        assert abs(ratio-1)<m.mpf('1e-16')
        assert abs(I/(2*h*p)-1)<m.mpf('1e-16')
        Epi,Ipi=energy_and_current(m.pi)
        assert abs(Ipi)<m.mpf('1e-45')
        show(name+' FD_ratio current_ratio edge_gap_over_h',ratio,I/(2*h*p),(Epi-b)/h)

for r in ['.01','.025','.05']:
    check(r)
print('All spectral and curvature checks passed')
