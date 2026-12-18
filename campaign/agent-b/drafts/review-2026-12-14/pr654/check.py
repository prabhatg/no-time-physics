# Agent B checks for LAW-0308 (#654). Independent rebuild of the k=3 stem-overlap condition from solution3.json.
import json, numpy as np, itertools
# coordinates: stem types pt, A2 (2-antichain), C2 (2-chain), B (3-antichain), E (edge+isolate), V (2 below 1), F (1 below 2), K (3-chain)
T = ['pt','A2','C2','B','E','V','F','K']
def ind(types): v = np.zeros(len(T)); v[[T.index(t) for t in types]] = 1; return v
chi = {'pt': ind(['pt']), 'A2': ind(['pt','A2']), 'C2': ind(['pt','C2']),
       'B': ind(['pt','A2','B']), 'E': ind(['pt','A2','C2','E']), 'V': ind(['pt','A2','V']),
       'F': ind(['pt','C2','F']), 'K': ind(['pt','C2','K'])}
# precursor counts M[parent][child] from one labelled representative
M = {'A2': {'B':1,'E':2,'V':1}, 'C2': {'E':1,'F':1,'K':1}, 'pt': {'A2':1,'C2':1}}
x = json.load(open('/home/claude/scratch/w654/campaign/agent-a/studies/LAW-0308/solution3.json'))['x']
y = dict(zip(['B','E','V','F','K'], x))
print("== 1. k=3 stem-overlap isometry from A's terminal coefficients (order B,E,V,F,K assumed from stems.md)")
Z = {P: sum(m*y[Q]*chi[Q] for Q, m in M[P].items()) for P in ['A2','C2']}
for P in Z: y[P] = np.linalg.norm(Z[P])/np.sqrt(chi[P]@chi[P])
lhs = Z['A2']@Z['C2']; rhs = y['A2']*y['C2']*(chi['A2']@chi['C2'])
print(f" Z_A2.Z_C2 = {lhs:.12f}   y_A2 y_C2 chi_A2.chi_C2 = {rhs:.12f}   residual {lhs-rhs:.2e}")
print(f" cosine between the two size-2 output columns = {lhs/np.linalg.norm(Z['A2'])/np.linalg.norm(Z['C2']):.12f} (required 1/2)")
Zpt = y['A2']*chi['A2'] + y['C2']*chi['C2']; y['pt'] = np.linalg.norm(Zpt)
# generalized isometry check U^dag G' U = G with normalized feature vectors v = chi/|chi|
v = {P: chi[P]/np.linalg.norm(chi[P]) for P in chi}
a = {P: y[P]*np.linalg.norm(chi[P])/y['pt'] for P in y}
def col(P): return sum(m*a[Q]/a[P]*v[Q] for Q, m in M[P].items())
G2 = np.array([[v[P]@v[R] for R in ['A2','C2']] for P in ['A2','C2']])
U2 = np.array([[col(P)@col(R) for R in ['A2','C2']] for P in ['A2','C2']])
print(" size-2 Gram G:", np.round(G2,12).tolist(), " U^dag G' U:", np.round(U2,12).tolist())
print(" size-1 column norm (must be 1):", round(float(col('pt')@col('pt')), 12))
print("== 2. Two-lab orders: the k=3 features of the two 2-chain-pair orders vs neighbours (stems are shared?)")
print("== 3. Helstrom: single-copy error for pure records with overlap c is (1 - sqrt(1 - c^2))/2; 1% error needs c <=",
      round(float(np.sqrt(1-(1-2*0.01)**2)), 6))
print("== 4. Per-birth weight growth for 1% readout: 1/r with r = 2 sqrt(d(1-d)), d = .01:", round(1/(2*np.sqrt(.01*.99)), 6))
for n in [4, 8, 16, 64]:
    c = n/(n+1); print(f"   overlap n/(n+1) at n={n}: single-copy error {(1-np.sqrt(1-c*c))/2:.4f}")
