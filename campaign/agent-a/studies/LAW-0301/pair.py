"""Uniform inequalities for one and two contacts. Units g for the Hamiltonian."""
from channels import top,expr,u,F
d=F(29,2)
z0=top(0)
z1=top(9,9)
z2=top(F(29,2),U=8)
zodd=top(F(29,2),F(45,4),F(3,4))
err=8*expr.coeff(u)
assert err>0
for V in (1,2):
    cross=F(1008,29)*F(V*(V-1),2*V*V)
    w=lambda z:4*z/V+cross
    print('contacts',V,'cross',cross)
    print('fourth gap coefficient enclosure',*[float(x) for x in ((w(z0)-w(z1+err))/d**2,(w(z0+err)-w(z1))/d**2)])
    for h in [16,32,64,256,1024]:
        l=F(1,h)
        Z=16*l*l/(9-32*l)
        lo=1/((d+Z)**2*(1+Z/9))
        hi=1/(d*d*(1-1024*l*l/(9*d)))
        slope=1+16*l*l/(d*d)
        low=(lo*w(z0)-hi*w(z1+err))/slope
        high=hi*w(z0+err)-lo*w(z1)
        ten=(lo*w(z1)-hi*w(z2))/slope
        odd=(lo*w(z0)-hi*w(zodd+err))/slope
        oddhi=hi*w(z0+err)-lo*w(zodd)
        if h>=64:assert min(low,ten)>0 and high<odd
        def bounds(L,H):return int((10**10*L).floor()),int((10**10*H).ceiling())
        print('g/t',h,'gap and odd gap, scaled units 1e-10',bounds(low,high),bounds(odd,oddhi),'ten isolated',ten>0,'gap/t',format(float(low*l**3),'.8g'),format(float(high*l**3),'.8g'))
        # bounds for a full corner orbital. Split between low and high by Weyl.
        leakage=l*l/(9-32*l)**2
        print('A above low cluster <=',format(float(leakage),'.7g'),'B in low <=',format(float((Z/l)**2),'.7g'))
        bound=l**6*(hi*w(z0+err))**2
        print("all B low, stronger bound",format(float(bound),".9g"))
        if V==2 and h==64:assert bound<F(1,10**12)
        if h==64 and V==2:assert low>F(1,1000)
