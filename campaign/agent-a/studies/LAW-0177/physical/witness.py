from flint import arb,ctx
from functools import lru_cache
import flint, sys
ctx.prec=160
print("python",sys.version.split()[0],"flint",flint.__version__,"bits",ctx.prec)
# Bessel arguments for each oriented edge, weight c, difference d.m
scale=int(sys.argv[1])
assert scale in (1,10)
print("kappa",scale,"/20")
sin_table=(0,arb(2).sqrt()/2,1,arb(2).sqrt()/2,0,-arb(2).sqrt()/2,-1,-arb(2).sqrt()/2)
@lru_cache(None)
def J(c,d,n):
    if n<0: return (-1 if n%2 else 1) * J(c,d,-n)
    if not d%4: return arb(int(n==0))
    return (arb(c*scale)/10*sin_table[d%8]).bessel_j(n)
tri=J(1,2,1)*J(-9,1,0)*J(16,1,0)*J(1,1,0)**3
print("triangle either arm",tri)
if scale==1: assert tri > arb("0.01")
else: print("transfer triangle threshold", "PASS" if abs(tri)>arb("0.01") else "FAIL")
def run(M,R):
    # upper bound 2 * sum_{j>R} (x/2)^j / j!, x<=0.1*scale
    tail=2*(arb(scale)/20)**(R+1)/arb.fac_ui(R+1)/(1-arb(scale)/20/(R+2))
    # Union bound over receiver indices. Each coordinate has sum_n J_n^2 = 1.
    outer=6*((arb(4*scale)/5)**(M+1)/arb.fac_ui(M+1))**2/(1-(arb(4*scale)/5/(M+2))**2)
    err=outer+tail*(2+tail)
    print("M",M,"R",R,"relay tail",tail,"outer tail",outer,"mean error <=",err)
    even,odd=arb(0),arb(0)
    for a in range(-M,M+1):
        for b in range(-M,M+1):
            c=1-a-b
            if abs(c)>M: continue
            weight=(J(1,1,a)*J(-9,1,b)*J(16,1,c))**2
            p,q,h=a-1,b,c
            # j = winding of (21) in a relay star
            amps={}
            for j in range(-R,R+1):
                v=J(1,p-q,j)*J(-9,p-h,p-j)*J(-9,q-h,q+j)
                if not v.is_zero(): amps[j]=v
            for j,v in amps.items():
                even+=weight*v*v
                for k in amps:
                    if k<j and (j-k)%2:
                        odd+=2*weight*v*amps[k]*J(1,2*(j-k),j-k)
    left=even+odd+arb(0,err.upper())
    right=even-odd+arb(0,err.upper())
    diff=left-right
    print("loop baseline",left,"shifted",right,"contrast",diff)
    print("plus or minus pi/2",even+arb(0,err.upper()),"contrast from baseline",odd+arb(0,err.upper()))
    return left,right,diff
coarse=run(8,8) if scale==1 else run(33,14)
fine=run(13,13) if scale==1 else run(45,21)
assert all(x.overlaps(y) and y.rad()<arb("1e-10") for x,y in zip(coarse,fine))
assert (fine[-1] if scale==1 else abs(fine[-1])/2)>arb("1e-8")
