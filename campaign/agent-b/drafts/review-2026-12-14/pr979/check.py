import numpy as np, sympy as sp
print("1. six-step momentum kick on a 4-site ring (m^2=2, tau=1/2)")
tau=0.5
def K(y): return 4*y-np.roll(y,1)-np.roll(y,-1)
def dl(y): return (np.roll(y,-1)-np.roll(y,1))/2
def P(x,y): return -(y*dl(x)).sum()/tau
def run(alpha,g):
    i=np.arange(4); y0=np.cos(np.pi*i/2+alpha)
    x=y0*np.cos(0); y=y0*np.cos(np.pi/3)
    P0=P(x,y)
    for _ in range(6):
        z=2*y-x-tau**2*(K(y)+g*y**3); x,y=y,z
    return P(x,y)-P0
for a in [np.pi/8,-np.pi/8,np.pi/16,0]:
    print("   alpha=%+.4f: dP/g (g=1e-6) %.6f  formula -9/16 sin4a = %.6f ; g=0.01 -> %.6f"%(a,run(a,1e-6)/1e-6,-9/16*np.sin(4*a),run(a,0.01)/0.01))
print("   free return after 6 steps (g=0): |dP| =",abs(run(np.pi/8,0.0)))
print("2. stability: sin^2(w tau/2)=X/n^2, X<=d -> positive energy needs d<n^2 (leapfrog CFL c tau/a<1/sqrt d)")
for n in [1,2,3]: print("   n=%d: allowed d with 3<=d<n^2: %s"%(n,[d for d in range(1,12) if 3<=d<n*n]))
print("3. TT polarizations (d+1)(d-2)/2:",[ (d+1)*(d-2)//2 for d in range(2,7)])
print("4. kernel: A+B=B+C=C+D=0 with A=1 gives (A,B,C,D)=(1,-1,1,-1) = linearized Einstein (Fierz-Pauli massless)")
print("5. off-axis: at 22.5 deg in a coordinate plane t_theta=-1/4 ; (kr)^2 g_perp/(GM/r^2) = -15 v_perp/c")
th=np.pi/8; n_=np.array([np.cos(th),np.sin(th),0]); C=(n_**4).sum(); t=n_**3-C*n_
tth=t@np.array([-np.sin(th),np.cos(th),0]); print("   C=%.6f t_theta=%.6f ; 5/2 t = %.4f ; -1/6 t = %.5f ; ratio %.1f"%(C,tth,2.5*tth,-tth/6,(2.5*tth)/(-tth/6)))
print("   LLR circular: 19X+8Y=15/32, 8X+16Y=20/32 ->",np.linalg.solve([[19,8],[8,16]],[15/32,20/32]), "(X=1/96=%.6f)"%(1/96))
print("6. lab initialization y=cos(pi i/2+a), previous x=y/2:")
def run2(alpha,g):
    i=np.arange(4); y=np.cos(np.pi*i/2+alpha); x=y/2; P0=P(x,y)
    for _ in range(6):
        z=2*y-x-tau**2*(K(y)+g*y**3); x,y=y,z
    return P(x,y)-P0
print("   g=0.01, Y=[dP(+pi/8)-dP(-pi/8)]/(2g) = %.6f (A -0.562564)"%((run2(np.pi/8,0.01)-run2(-np.pi/8,0.01))/(2*0.01)))
