# Agent B new result: the radiation trace is quadratic, R_L ~ -(8/3) f(1-2f) E^2/p, i.e. a relative
# trace of order H^2/(p m^2). It is observable only when H approaches the graviton mass, which is
# exactly where the small-deformation (stable Fierz-Pauli) regime ends.
import mpmath as mp
mp.mp.dps=40
p=mp.mpf('0.0086543123993'); r=1-2*p; n=4
def state(E,f):
    e=[(1-f)*E, f*E]
    def F(x,a,b):
        ys=(a,b)
        return [x-(p/r)*sum(y**3-1 for y in ys)]+[x-(ei*y**(2-n)/p+3*y-3*y*y) for ei,y in zip(e,ys)]
    x,a,b=mp.findroot(F,(E,1+(e[0]/p-E)/3,1+(e[1]/p-E)/3))
    # derivatives by implicit differentiation, e'=-n e
    J=mp.matrix([[1,-(p/r)*3*a*a,-(p/r)*3*b*b],
                 [1,-(e[0]*(2-n)*a**(1-n)/p+3-6*a),0],
                 [1,0,-(e[1]*(2-n)*b**(1-n)/p+3-6*b)]])
    rhs=mp.matrix([0,-n*e[0]*a**(2-n)/p,-n*e[1]*b**(2-n)/p])
    xp,ap,bp=mp.lu_solve(J,rhs)
    out=[]
    for y,yp in ((a,ap),(b,bp)):
        N=y+yp; out.append((4*x+xp+2*x*yp/y)/(y*N))
    return x,a,b,out
f=mp.mpf('0.84375')
print("f_R=%.5f  predicted lim R_L/(s E^2) = -(8/3)f(1-2f)/p = %.6f"%(f,-(8*f*(1-2*f))/(3*p)*(-1)*(-1)))
for E in ['1e-4','1e-5','1e-6','1e-7']:
    E=mp.mpf(E); x,a,b,(RL,RR)=state(E,f)
    print("E=%.0e  R_L/(sE^2)=%.6f  R_R/(sE^2)=%.6f  2H^2/m^2=%.2e  yL-1=%.3e yR-1=%.3e"%(E,RL/E**2,RR/E**2,2*x/3,a-1,b-1))
# Larger loading: where does the deformation become O(1)?
print("E/p   yL      yR      C_L")
for Ep in ['0.01','0.1','0.3','1']:
    E=mp.mpf(Ep)*p
    try:
        x,a,b,(RL,RR)=state(E,f)
        HL2=x*(1/a**2)/3   # H_L^2/s = (x/3)/y^2
        print("%-5s %.5f %.5f %.5f"%(Ep,a,b,RL/(3*HL2)))
    except Exception as ex: print(Ep,"no root near proportional branch:",ex.__class__.__name__)
