import mpmath as mp
mp.mp.dps=30
print("== 1. BD 4D nonlocality function and its Mellin moment")
F=lambda z: mp.e**(-z)*(1-9*z+8*z**2-mp.mpf(4)/3*z**3)
M=lambda p: -mp.gamma(p)*(p-1)*(2*p-3)*(2*p-1)/3
for p in (mp.mpf('0.5'),1,mp.mpf('1.5'),2,mp.mpf('2.5')):
    num=mp.quad(lambda z: z**(p-1)*F(z),[0,1,10,mp.inf])
    print(f" p={float(p)}: numeric {mp.nstr(num,12)}  closed form {mp.nstr(M(p),12)}")
print("== 2. H(y): closed form against direct integral")
def Hdirect(y): return mp.quad(lambda T:(1-T)*(-52*T**4+34*T**2*y+25*y**2)/(2*mp.sqrt(T**2-y)),[mp.sqrt(y),1])
def Hclosed(y): return mp.sqrt(1-y)*(-mp.mpf(13)/10+y/60-mp.mpf(299)/30*y**2)+mp.mpf(45)/4*y**2*mp.acosh(1/mp.sqrt(y))
for y in ('0.01','0.2','0.7'):
    y=mp.mpf(y); print(f" y={float(y)}: direct {mp.nstr(Hdirect(y),14)} closed {mp.nstr(Hclosed(y),14)}")
print("== 3. Shear coefficient from the integral formula, against A's table and the asymptote")
k=mp.pi/24
A2=lambda r: 4*mp.pi*r**mp.mpf(1.5)/(90*mp.sqrt(6))*mp.quad(lambda y: Hclosed(y)*F(k*r*y*y),[0,mp.mpf(1)/mp.sqrt(r),mp.mpf(4)/mp.sqrt(r),1])
asym=lambda r: 1-144/(5*mp.sqrt(6)*mp.pi*mp.sqrt(r))
for r,a in ((16,-0.35973503),(256,0.737050725),(4096,0.940010727),(65536,0.985289942)):
    v=A2(mp.mpf(r)); print(f" rho={r}: integral {mp.nstr(v,9)}  A {a}  asymptote {mp.nstr(asym(r),9)}  (A2-asym)*rho {mp.nstr((v-asym(r))*r,5)}")
print("== 4. Clock errors against inner resolution: per-doubling drop")
e=[30.575,26.569,22.559]; print(" drops", round(e[0]-e[1],3), round(e[1]-e[2],3)," -> linear in log n, no geometric convergence to extrapolate")
print("== 5. Implied discreteness scale if the BD coupling is fixed by entanglement")
for name,g in (("prescription A",11.545),("prescription B",18.419)):
    print(f" {name}: G/l^2 = {g} -> discreteness length l = l_P / {mp.nstr(mp.sqrt(g),4)}")
