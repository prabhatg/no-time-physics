"""Two closed S3 holonomies after a spanning-tree gauge fix; open spatial boundary."""
from itertools import permutations, product
import math
import numpy as np
from scipy.linalg import expm

TITLE={"T495":"Ramsey return after opening a shared electric edge between magnetic loops","G558":"The outer Wilson identity survives a shared-edge rearrangement","T496":"A coherent probe reads the group commutator of closed loops","G559":"An oriented magnetic pulse distinguishes equal one-loop conjugacy data","T497":"Reading shared electric flux before undoing a magnetic pulse"}
DETAIL={
"T495":"Apply local magnetic potential pulses, a shared-edge electric quench, and the inverse magnetic pulses. Measure return to the uniform invariant state. The rival replaces the shared generator with two independent electric generators, each correct on all functions of either loop alone.",
"G558":"Starting from unit loop holonomies, kick the left loop alone and switch on shared-edge transport. Count whether the outer product AB equals the identity. Individual plaquette changes can cancel on the shared edge. The rival uses independently calibrated independent edge shifts.",
"T496":"Start with two identical reflection holonomies in a simultaneous-conjugacy orbit. Electric evolution on the second loop opens noncommuting branches. Couple a Ramsey reference to 1−W(ABA⁻¹B⁻¹) and measure +y. A commuting-flux rival always assigns zero commutator phase.",
"G559":"Prepare an equal superposition of co-oriented and oppositely oriented three-cycle loops. Apply a phase proportional to the oriented Wilson trace W(AB), then project back onto the same two-orbit superposition. The rival uses W(A)W(B). Each loop separately has the same marginal character. The rival fits the calibration with the other loop equal to the identity.",
"T497":"Create electric-sector coherence in a uniform loop state with a joint magnetic kick. Insert an unread *shared-edge* kinetic-energy meter, then undo the kick and measure uniform-state return. The rival measures both independent edge energies. The two instruments agree in one-loop calibration."}
CAL="Calibrate an electric hopping scale K=0.83 and a magnetic phase scale B=1.12 on one isolated loop. Normalize W(g)=χstandard(g)/2 so W(e)=1, W(reflection)=0, W(three-cycle)=−1/2. The shared edge acts identically to the isolated-edge leg on a function of one loop; outer-oriented and factorized Wilson rules coincide if Bholonomy=e. The commutator meter is independently zeroed on commuting configurations."
METHOD="The forecast uses the dihedral semidirect-product law on pairs (rotation, reflection), projects onto normalized simultaneous-conjugacy orbit sums, and diagonalizes the reduced Hamiltonian. An independently built 36-state benchmark uses explicit permutations of three labels, composes actual permutation maps, evolves by dense scaling-and-squaring, and computes detector projectors in the full gauge-fixed space. The two share couplings, preparations and symmetry requirements."
ASSUME="Finite non-Abelian S3 gauge group, two adjacent plaquettes, tree gauge, residual simultaneous conjugation, chosen three-transposition electric Laplacian, Wilson-character potential, external gate widths and Born rule. ℏ=1. The open-boundary lattice supplies adjacency and orientation but no calibrated physical length. This is a discrete group with two cells. An outer-loop signal on this system does not determine an area law or continuum SU(3) confinement, a running coupling, a macroscopic ruler or an autonomous clock."
SOURCE="https://arxiv.org/abs/2301.12224"
def fixtures(eid):
 return [dict(index=i,x=x,angle=y) for i,(x,y) in enumerate([(0,0),(.37,.76),(.80,1.35),(1.24,1.8),(1.72,2.2),(2.13,2.7),(2.54,3.2),(2.96,3.63)])]
def build(raw):
 if raw:
  gs=list(permutations(range(3)));identity=tuple(range(3))
  def mul(a,b):return tuple(a[b[j]] for j in range(3))
  def invert(a):return tuple(a.index(j) for j in range(3))
  def w(a):return (sum(i==j for i,j in enumerate(a))-1)/2
 else:
  gs=list(product(range(3),range(2)));identity=(0,0)
  def mul(a,b):return ((a[0]+(-1)**a[1]*b[0])%3,a[1]^b[1])
  def invert(a):return ((-(-1)**a[1]*a[0])%3,a[1])
  def w(a):return 1 if a==identity else (0 if a[1] else -.5)
 pairs=list(product(gs,repeat=2)); ind={p:i for i,p in enumerate(pairs)}
 diag=lambda f:np.diag([f(a,b) for a,b in pairs])
 def lap(channel):
  o=np.eye(len(pairs))
  for i,(a,b) in enumerate(pairs):
   for g in (t for t in gs if w(t)==0):
    if channel=='a':q=(mul(a,g),b)
    elif channel=='b':q=(a,mul(g,b))
    else:q=(mul(a,g),mul(g,b))
    o[ind[q],i]-=1/3
  return o
 a,b,s=map(lap,['a','b','s'])
 magnetic=diag(lambda h,k:w(h)+.78*w(k))
 outer=diag(lambda h,k:w(mul(h,k)))
 tag=diag(lambda h,k:float(mul(h,k)==identity))
 comm=diag(lambda h,k:1-w(mul(mul(h,k),mul(invert(h),invert(k)))))
 fact=diag(lambda h,k:w(h)*w(k))
 def state(f):
  q=np.array([float(f(h,k)) for h,k in pairs]);return q/np.linalg.norm(q)
 base=state(lambda h,k:True)
 unit=state(lambda h,k:h==k==identity)
 ref=state(lambda h,k:h==k and w(h)==0)
 plus=(state(lambda h,k:w(h)==-.5 and k==h) +state(lambda h,k:w(h)==-.5 and k==invert(h)))/math.sqrt(2)
 if raw:proj=np.eye(36)
 else:
  orbs=[];seen=set()
  for h,k in pairs:
   if (h,k) in seen:continue
   o={(mul(mul(g,h),invert(g)),mul(mul(g,k),invert(g))) for g in gs};seen.update(o)
   orbs.append(state(lambda h,k:(h,k) in o))
  proj=np.array(orbs).T
 return [proj.T@op@proj for op in [a,b,s,magnetic,outer,tag,comm,fact]],[proj.T@v for v in [base,unit,ref,plus]]
def calc(eid,r,raw=False,rival=False):
 (a,b,s,m,o,tag,c,f),(uniform,unit,ref,plus)=build(raw)
 x=r['x'];t=r['angle'];K=.83;B=1.12
 def gate(h,t):
  if raw:return expm(-1j*t*h)
  val,vec=np.linalg.eigh(h);return (vec*np.exp(-1j*t*val))@vec.T
 def prob(v,w):return float(abs(np.vdot(v,w))**2)
 kinetic=a+b if rival else s
 if eid=='T495':
  v=gate(B*m,x)@uniform
  return prob(v,gate(K*kinetic,t)@v)
 if eid=='G558':
  v=gate(K*kinetic,t)@gate(K*a,.65*x)@unit
  return float(np.vdot(v,tag@v).real)
 if eid=='T496':
  v=gate(K*b,x)@ref
  phase=np.vdot(v,gate(B*c,t)@v)
  return .5 if rival else .5*(1+phase.imag)
 if eid=='G559':return prob(plus,gate(B*(f if rival else o),x)@plus)
 v=gate(B*(m+.47*o),x)@uniform
 def projectors(h):
  val,vec=np.linalg.eigh(h)
  return [vec[:,mask]@vec[:,mask].T for z in np.unique(np.round(val,8)) if np.any(mask:=abs(val-z)<1e-6)]
 zones=[u@z for u in projectors(a) for z in projectors(b)] if rival else projectors(s)
 return float(sum(abs(np.vdot(v,p@v))**2 for p in zones))
def reduced(eid,r,rival=False):return calc(eid,r,rival=rival)
def records(eid,r,fineness=0):return [(calc(eid,r,raw=True),1)]
