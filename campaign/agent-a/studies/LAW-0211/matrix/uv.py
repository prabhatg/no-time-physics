import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from score import R,Z,m,n,W,L,C,A,pr
def third(row):
    a,u,c,d=row
    y=(1-a/u).sqrt()
    r=[y,((1+y)*(u/a).sqrt()).log()]
    for j in range(2,5):
        r.append((y*(u/a)**(j-1)+(2*j-3)*r[-1])/(2*j-2))
    return 2*a**3*(c*(r[4]-r[3])+d*(r[4]-2*r[3]+r[2]))
p=sum(map(third,R))/Z
pr('third, endpoint decrement, allowed upper',p,m*p/n**2-1,1-1/W)
def fourth(row):
    a,u,c,d=row
    y=(1-a/u).sqrt()
    r=[y,((1+y)*(u/a).sqrt()).log()]
    for j in range(2,6):
        r.append((y*(u/a)**(j-1)+(2*j-3)*r[-1])/(2*j-2))
    return 2*a**4*(c*(r[5]-r[4])+d*(r[5]-2*r[4]+r[3]))
f=sum(map(fourth,R))/Z
# y=m-n z+p z²-f z³, chi=m y z/(m-y), delta=(m-y)/m
# z=m/n δ + p m²/n³ δ² + (2 p²/n⁵-f/n⁴)m³ δ³
d=m*p/n**2
k=2*d*d-m*m*f/n**3-d
pr('fourth, normalized second, floor, cap',f,k,(d-1)**2,d-1)
