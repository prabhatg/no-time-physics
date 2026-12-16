import cmath, math
s,t=13.1779289617,13.4100382829
def k(r,w,j,a=0):
    out=0j
    for mass2,weight,d in [(0,1,1),(s,j*t/(t-s),4/3),(t,abs(j)*s/(t-s),4/3)]:
        l=cmath.sqrt(complex(mass2-w*w,-0.0))
        z=l*r
        x=w*r
        u=l*a
        F=3*(u*cmath.cosh(u)-cmath.sinh(u))/u**3 if u else 1
        out+=weight*F**2*(d*(z*z+3*z+3)-2*x*x*(1+z)+x**4)*cmath.exp(-z)/r**5
    return out
def vec(R,w,j,b=1,a=0):
    return [k(R+b*i,w,j,a) for i in range(3)]
def ratios(v):return [x/v[0] for x in v[1:]]
def show(v):return ' '.join(f'{x:.9g}' for x in v)
if __name__=='__main__':
 for w in [0,.25,2.5,3.5,4]:
    for j in [1,-1,0]:
        v=vec(1,w,j)
        r=ratios(v)
        print(w,j,show(v),show(r),'size errors',show([max(abs(x-y) for x,y in zip(r,ratios(vec(1,w,j,a=h)))) for h in [.01,.05,.1]]))
