from scalar import *
def aux(F,q):
 B,H,Ht,leaves,sol=bg(-m.log(F)/4,m.dps)
 T=m.zeros(8)
 def add(i,j,c):
    T[i,j]+=c/2; T[j,i]+=c/2
 add(2,2,-3*r*H**2);add(2,5,-2*r*H)
 for i,(y,n,E) in enumerate(leaves):
    a=y;rho=E/(B*y)**4;u=H/y;L=n*u;v=Ht/y-H**2*(n-y)/y**2
    h=-p*a**3/n;d=n*a**3*rho/3
    j=i+6
    add(i,i,3*h*L**2+6*d)
    add(i,i+3,2*h*L)
    add(i,j,h*(-6*L*v-9*L*L*u)+2*p*n*a*q*q*u+d*3*u-p*n*a**3*(6/y-9)*u)
    add(2,j,-p*a**3*3*u)
    add(i+3,j,-2*h*v+4*d/n)
    Z=-3*p*u*u+rho/3-p*(2/y-3)
    dZ=-6*p*u*v-4*L*rho/3+2*p*H*(n-y)/y**2
    Dt=3*a**3*((3*L*u+v)*Z+u*dZ)+2*p*a*q*q*(v+L*u)
    add(j,j,h*(3*v*v+18*L*u*v+z('13.5')*L**2*u**2)+p*n*a*q*q*u*u+d*(-z('1.5')*u*u-2*q*q/a**2)-p*n*a**3*(z('4.5')/n+6/y-z('13.5'))*u*u-Dt/2)
    w=p*a**3/(2*(1+n/y)*q*q)
    add(i+3,i+3,w);add(i+3,5,-2*w);add(5,5,w)
 return T
if __name__=='__main__':
 for F in (1,1e4,1e5):
    for q in map(z,['.0001','.01','.1','1','10','100']):
        A=aux(F,q)
        b=-m.log(F)/4; h=z('1e-15');k=q*m.exp(b)
        C=raw(b,k)[10:,10:]-(raw(b+h,k)-raw(b-h,k))[4:6,10:]*bg(b,m.dps)[1]/(2*h)
        err=m.norm((A[6:,6:]-A[6:,:6]*(A[:6,:6]**-1)*A[:6,6:])*m.exp(3*b)-C)
        print(F,float(q),fmt([err,m.det(A)*q**4,m.det(system(F,q)[0])]))
