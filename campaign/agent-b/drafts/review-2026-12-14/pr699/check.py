import numpy as np
print("1. Normalized connected third moment of O=(d phi)^2 for a massless 3+1 scalar at an equilateral triangle")
print("   (spacelike points at equal time: Wightman = Euclidean, G=1/(4 pi^2 r^2), D_mn = -d_m d_n G ~ (2/r^4)(delta - 4 n n))")
def A(n): n=n/np.linalg.norm(n); return np.eye(4)-4*np.outer(n,n)
ang=[0,2*np.pi/3,4*np.pi/3]
P=[np.array([np.cos(a),np.sin(a),0,0]) for a in ang]
n12,n23,n31=P[1]-P[0],P[2]-P[1],P[0]-P[2]
two=2*np.trace(A(n12)@A(n12))            # times (2/r^4)^2 common factor
three=8*np.trace(A(n12)@A(n23)@A(n31))   # times (2/r^4)^3
print("   tr(AA) =",np.trace(A(n12)@A(n12)),"  tr(AAA) =",round(np.trace(A(n12)@A(n23)@A(n31)),6))
r=three/two**1.5
print(f"   |ratio| = {abs(r):.6f}, sqrt(2/3) = {np.sqrt(2/3):.6f}")
print("   Under xi-1/6 -> -(xi-1/6) the trace stress flips sign: two-point (even) unchanged, three-point (odd) flips.")
print()
print("2. Why two-point noise cannot see the reflection: the conformal (traceless) stress is pure spin 2 and the")
print("   improvement (eta box - dd)phi^2 is pure spin 0, so they do not mix in the vacuum two-point function;")
print("   the scalar part enters as (xi-1/6)^2. This is the Kallen-Lehmann spin decomposition.")
print()
print("3. Three c values: stress .821+-.060, anomaly .869+-.096, entropy .955+-.162; joint .835+-.043")
for v,e in [(.821,.060),(.869,.096),(.955,.162),(.835,.043)]: print(f"   {(1-v)/e:.2f} SE below 1")
print()
print("4. The same triangle ratio in other dimensions (free massless scalar, A = delta - d n n, d = spacetime dimension)")
for d in [2,3,4]:
    def A(n): n=n/np.linalg.norm(n); return np.eye(d)-d*np.outer(n,n) if d>2 else np.eye(2)-2*np.outer(n,n)
    P=[np.r_[np.cos(a),np.sin(a),np.zeros(d-2)] for a in ang]
    a,b,c=P[1]-P[0],P[2]-P[1],P[0]-P[2]
    t2=np.trace(A(a)@A(a));t3=np.trace(A(a)@A(b)@A(c))
    print(f"   d={d}: tr(AA)={t2:.4f} tr(AAA)={t3:.4f} ratio={8*t3/(2*t2)**1.5:+.6f}")
print("   In 1+1 the ratio is zero, so the triangle test needs at least 2+1 dimensions.")
