"""Agent B independent count of LAW-0176 charges/README.md raw anomaly solutions.
Integer charges q,u,d,l,e,(n) in [-18,18] for Q(3,2),U(3b,1),D(3b,1),L(1,2),E(1,1),N(1,1):
 SU(3)^2 U(1): 2q+u+d=0 ; SU(2)^2 U(1): 3q+l=0 ; grav: 6q+3u+3d+2l+e+n=0 ;
 U(1)^3: 6q^3+3u^3+3d^3+2l^3+e^3+n^3=0.  Brute force over q,u,e (others fixed by linear eqs)."""
B=18
def count(withN):
    sols=[]
    for q in range(-B,B+1):
        l=-3*q
        if abs(l)>B: continue
        for u in range(-B,B+1):
            d=-2*q-u
            if abs(d)>B: continue
            for e in range(-B,B+1):
                n=-(6*q+3*u+3*d+2*l+e) if withN else 0
                if withN and abs(n)>B: continue
                if not withN and 6*q+3*u+3*d+2*l+e!=0: continue
                if 6*q**3+3*u**3+3*d**3+2*l**3+e**3+n**3==0:
                    sols.append((q,u,d,l,e,n))
    return sols
s0=count(False); s1=count(True)
print("raw without N:",len(s0)," with N:",len(s1)," total:",len(s0)+len(s1))
print("SM hypercharge x6 (1,-4,2,-3,6) in no-N list:", (1,-4,2,-3,6,0) in s0)
print("(1,-4,2,-3,6,0) with N:", (1,-4,2,-3,6,0) in s1)
