import mpmath as mp, numpy as np
mp.mp.dps=30
def J(s):  # direct quadrature, principal branch of log(1+s v)
    return mp.quad(lambda v: mp.sqrt(1-4*v)*mp.log(1+s*v),[0,mp.mpf(1)/4])
def Jc(s):
    a=1+4/s; B=mp.atanh(1/mp.sqrt(a))/mp.sqrt(a); return (-mp.mpf(1)/3-a+a*a*B)/3
k=3/mp.log(2)
D=lambda z,c: 1/z+c+k*sum(J(z/n) for n in (1,2,4))
print("== poles")
for s in (2,0.5+1j,-3+2j): print("J closed vs quad",s,mp.nstr(Jc(mp.mpc(s))-J(mp.mpc(s)),3))
z0=mp.findroot(lambda z: D(z,0),mp.mpc(-0.2,2.8)); print("c=0 zero",z0," scale",mp.sqrt(abs(z0)))
for c,g in ((1,-1.19),(-1,1.16),(-1,10.2)): print("c=",c,"real zero",mp.findroot(lambda z: D(z,c),g))
# transitions: D'=0 then c=-D(x,0)
for g in (3.2,-2.37):
    x=mp.findroot(lambda x: mp.diff(lambda y: D(y,0),x),g); print("transition x",x,"c",-D(x,0))
print("D(-4+) threshold c_e", -D(mp.mpf(-4)+mp.mpf('1e-25'),0))
# scan c for pole type on a grid
def zeros(c):
    out=[]
    for g in [mp.mpc(-0.2,2.8),mp.mpc(-0.2,-2.8),-1.2,1.16,3,10,-3]:
        try:
            z=mp.findroot(lambda z: D(z,c),g)
            if all(abs(z-w)>1e-8 for w in out) and abs(D(z,c))<1e-15: out.append(z)
        except Exception: pass
    return [mp.nstr(z,6) for z in out]
for c in (-2,-0.7,-0.5,0,0.5,0.75,0.8,1.5): print("c",c,zeros(c))
print("== collective eigenvalues")
for t in (0.1,0.01): lam=320*(1+np.cos(t/2)); print(t,(640-lam)/t**2,(1-lam/640)/t**2)
print("== flux", 1024/46875, 4*1024/46875)
print("== Fierz-Pauli codimension in F4 class: uniform 2 + O(4) ratios 3 + F4 extra 1 =",2+3+1)
