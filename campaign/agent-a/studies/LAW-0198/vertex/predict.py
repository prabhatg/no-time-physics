"""Propose 10^-15 ticks by the mode product. All link angles in radians."""
import csv
import mpmath as M
M.mp.dps=45

def shell(a,p):
    c=(2+M.cos(p))/3
    return M.acosh((2+M.cosh(a))/c-2),c

def tick(x):
    return int(M.nint(10**15*x))
def currents():
    yield 'W p r old face rho+f rho-f canonical rho+c rho-c'.split()
    for W in (8,16):
        a=2*M.pi/W
        for k,l in ((0,1),(0,2),(1,2),(1,1),(-1,1)):
            p,r=k*a,l*a
            E,B=shell(a,p)
            F,D=shell(a,r)
            x,y=M.cos(p/2),M.cos(r/2)
            u,v=M.cosh(E/2),M.cosh(F/2)
            J=M.sin((p+r)/4)*(x+y+(x*u+y*v)*(u+v))/(3*M.sqrt(B*D*M.sinh(E)*M.sinh(F))*M.cos((r-p)/4))
            dq=2*M.sin((r-p)/2)
            old=(F-E)/dq if k!=l else M.sin(p)*(2+M.cosh(E))/((2+M.cos(p))*M.sinh(E))
            cp=(F+E)/(2*M.sqrt(E*F))
            cm=(F-E)/(2*M.sqrt(E*F))
            if abs(k)==l:
                rho=(u+v+(x*u+y*v)*(x+y))*M.sinh((E+F)/4)/(3*M.sqrt(B*D*M.sinh(E)*M.sinh(F)))
            else:
                rho=J*dq/(F-E)
            yield [W,k,l,*map(tick,(old,J,rho,J*dq/(F+E),old*cp,cp,cm))]

def logs():
    yield 'W L 4tau wave b_sign base Lr C Z Q'.split()
    for W in (8,16):
        a=2*M.pi/W
        for L in (16,64,384,512,768):
            w=[shell(a,2*M.pi*i/L)[0]/a for i in range(L)]
            for n in (1,4,16):
                weights=[]
                for s in (-1,1):
                    d=[v*M.tanh(v*n/8)**s for v in w]
                    weights.extend((u-v)**2/(4*u*v) for u,v in zip(d,d[L//2:]))
                for j,z in enumerate((-4,-8,-6)):
                    for sign in (0,-1,1):
                        b=sign*M.pi/8
                        def shift(f):
                            return -(f(4*b)+f([0,2,1][j]*b))/4
                        c=shift(lambda t:M.sin(t)*(1-M.cos(t)))
                        def f(t):
                            x=M.sin(t/2)**2
                            return tick(M.fsum(M.log(1+y*x) for y in weights)) if x else 0
                        yield [W,L,n,j,sign,*map(f,(b,b+shift(M.sin),b+c,b-c*(4+z)/4,b+c*(4+z)*(8+z)/32))]

if __name__=='__main__':
    import sys
    csv.writer(sys.stdout,lineterminator='\n').writerows(currents() if sys.argv[1]=='currents' else logs())
