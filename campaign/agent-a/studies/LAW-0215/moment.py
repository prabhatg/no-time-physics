from paths import rows,A,B,P,pr
D=P/3
for a,U,y,H,j,h in rows:
    assert h==0
    J=U*U*y/2-a*(U*y+a*H)/4
    M=U**3*y**3/3-a*J/2
    assert M>0
    D+=j*M
D/=B
pr('M2, scaled two-frequency limit',D,D/2)
assert D/2>A('.03')
for n in ['4.67328653325','.2720096302']:
 c=4*(A(n)/6).sqrt()*D
 pr('n, ordinary and signed leading Q^-2 coefficient of deficit',A(n),c,4*c)
