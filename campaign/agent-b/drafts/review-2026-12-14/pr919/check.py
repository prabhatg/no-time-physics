"""Agent B replay of LAW-0433 (#919). Own code."""
import sympy as s, math, itertools, numpy as np
t,x,y,z=s.symbols('t x y z',real=True)
H=s.Matrix([[t+z,x-s.I*y],[x+s.I*y,t-z]])
print("== 1. det H =",s.expand(H.det()),"; H Hermitian:",s.simplify(H-H.H)==s.zeros(2))
# spin factors: 2x2 Hermitian matrices over R, C, H, O have dimension 2+dim K -> space dimension 1+dim K
print("   2x2 Hermitian over R, C, H, O gives space dimensions",[1+k for k in (1,2,4,8)],"(A: real 2, complex 3, quaternion 5)")
# 2. Conflict graphs on six vertices: 2^15
print("== 2. labelled graphs on 6 vertices:",2**math.comb(6,2))
# Pauli realisation: any graph is the anticommutation graph of Pauli strings; brute check on all 6-vertex graphs with 6 qubits via a standard construction
P={'I':np.eye(2),'X':np.array([[0,1],[1,0]]),'Z':np.diag([1,-1]),'Y':np.array([[0,-1j],[1j,0]])}
def anti(a,b): return sum(1 for u,v in zip(a,b) if u!='I' and v!='I' and u!=v)%2==1
def realise(edges,n=6):
    # vertex i gets X on qubit i and Z on every qubit j<i adjacent to i ... then fix pairs; simple constructive scheme:
    strings=[]
    for i in range(n):
        st=['I']*n; st[i]='X'
        for j in range(i):
            if (j,i) in edges: st[j]='Z'
        strings.append(st)
    return strings
ok=0
for mask in range(2**15):
    E={p for k,p in enumerate(itertools.combinations(range(6),2)) if mask>>k&1}
    S=realise(E)
    ok+=all(anti(S[i],S[j])==((i,j) in E) for i,j in itertools.combinations(range(6),2))
print("   all 32,768 six-vertex conflict graphs realised by Pauli strings:",ok==2**15)
# 3. Single-pair Hoeffding design (+-1 outcomes): n = ceil(8 ln(2/alpha)/c^2), c = .16, response .32021
a,c,r=.01,.16,.320211264
n=math.ceil(8*math.log(2/a)/c**2)
print("== 3. trials %d, size <= %.6f, power >= %.6f (A: 1656, < 1%%, > 99.5%%)"%(n,2*math.exp(-n*c*c/8),1-math.exp(-n*(r-c)**2/8)))
