import Std
namespace LocalGauge
set_option maxHeartbeats 4000000
macro "norm177" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
-- Abelian electric faces, arbitrary lifts.  No choice of metric enters.
theorem frame (a b c i j k : Int) :
    (a+i-j)+(b+j-k)-(c+i-k) = a+b-c := by omega
-- actual x=21+10-20, y=32+21-31, z=32+20-30, w=31+10-30
theorem fourFaces (a b c d e f : Int) :
    (a+b-c)+(d+c-f) = (d+a-e)+(e+b-f) := by omega
theorem conserved (u v : Int) : -v + (-u) + (u+v) = 0 := by omega
theorem probe (u v : Int) : -u + 2*(u+v) = u+2*v := by omega
theorem second (k : Int) : k*k+(-18*k)*(-18*k)+(-9*k)*(-9*k) = 406*(k*k) := by norm177
theorem signed (k m : Int) :
    -6*k*(-18*k)*(-9*k)*m = 4*(-243*k*k*k*m) := by norm177
-- Fourier charge selection on the incoming torus
theorem survive (a b c : Int) (y : a-c=0) (z : b+c=0) : a=c ∧ b= -c := by omega
theorem low (a b c : Int) (y : a-c=0) (z : b+c=0)
    (lo : a-b+c ≥ -2) (hi : a-b+c ≤ 2) : a=0 ∧ b=0 ∧ c=0 := by omega
theorem impulse (q k r : Int) :
    (q+k*r)*(q+k*r)-q*q = 2*q*k*r+k*k*(r*r) := by norm177
theorem cross (a b : Int) : (a+b)*(a+b)+(a-b)*(a-b)=2*(a*a+b*b) := by norm177
-- Units of 1/12 on each edge, three edges, SU(2) doublet and SU(3) triplet.
theorem casimir (w : Int) : 3*(6*w+9*w+8*w) = 69*w := by omega
theorem gap (p e : Int) (h : 3*p ≤ 4*e) (cap : e ≤ 0) (hp : 0 ≤ p) : p=0 := by omega
-- Thinning/normalization exponents, h=R^(-1/t). p=R^(4/t-1).
theorem varianceGate (t : Int) (lower : 2*(4-t)+12 ≤ 0) : 3*(4-t)+8 ≤ -10 := by omega
theorem smeared (t : Int) (upper : 20-t < 0) : 3*t+6*(4-t)-4 < -40 := by omega
-- Collapse comparison after clearing h^12, valid for any scaling including non-powers.
theorem collapse (p h : Int) :
    p*p*p*(h*h*h*h)=(p*p)*(p*h*h*h*h) := by norm177
theorem energyPower (p r n : Int) :
    (r*r*r)*(p*p*p)*(p*p*p)*n=(r*p)*(r*p)*(r*p)*n*(p*p*p) := by norm177
theorem abelLocal (x t : Int) :
    -(x*t+t*x) - (x*x+x*x) = -2*x*(t+x) := by norm177
theorem pulse (a b : Int) :
    (2*a+b)*(2*a+b)=4*a*a+4*a*b+b*b := by norm177
theorem fanInvariant (a b u : Int) : (a-u)-(b-u)=a-b := by omega
theorem traceCancel (r s t u : Int) : (r+t)-(s+t)=(r+u)-(s+u) := by omega
-- Fixed count never resolves a common phase.
theorem phaseCancel (n l a b : Int) : (a+n*l)-(b+n*l)=a-b := by omega
theorem area (d n : Int) (pos : d > 0) (eq : n+d=n) : False := by omega
-- Strictly retarded chains and the diagonal of a product over increasing paths.
inductive Trail : Nat → Nat → Prop
| step {i j : Nat} : i<j → Trail i j
| extend {i j k : Nat} : Trail i j → j<k → Trail i k
theorem forward {i j : Nat} (t : Trail i j) : i<j := by
  induction t with
  | step h => exact h
  | extend _ h ih => exact Nat.lt_trans ih h
theorem noClosed (i : Nat) : ¬Trail i i := fun t => (Nat.lt_irrefl i) (forward t)
-- Any permutation whose single nonzero choices lie weakly below the diagonal is fixed.
theorem diagStep (a b c d : Nat) (u : a ≤ b) (v : c ≤ d)
    (eq : a+c=b+d) : a=b ∧ c=d := by omega
theorem diagList (v : List (Nat × Nat)) (ord : ∀ x ∈ v, x.1 ≤ x.2)
    (eq : (v.map Prod.fst).sum = (v.map Prod.snd).sum) : ∀ x ∈ v, x.1=x.2 := by
  induction v with
  | nil => simp
  | cons a l ih =>
    simp only [List.map_cons, List.sum_cons] at eq
    have hl : ∀ x ∈ l, x.1 ≤ x.2 := by
      intro x hx
      exact ord x (List.mem_cons_of_mem _ hx)
    have hsum : ∀ t : List (Nat × Nat), (∀ x ∈ t, x.1 ≤ x.2) →
        (t.map Prod.fst).sum ≤ (t.map Prod.snd).sum := by
      intro t
      induction t with
      | nil => simp
      | cons p t ht =>
        intro u
        simp only [List.map_cons,List.sum_cons]
        exact Nat.add_le_add (u p (by simp)) (ht (fun x hx => u x (List.mem_cons_of_mem _ hx)))
    have z := diagStep _ _ _ _ (ord a (by simp)) (hsum l hl) eq
    intro x hx
    rcases List.mem_cons.mp hx with h | h
    · exact h.symm ▸ z.1
    · exact ih hl z.2 x h
theorem fanDark (w : Int) : 4+6*w-6*w=4 := by omega
theorem fanBright (w : Int) : 4+6*w+6*w=4+12*w := by omega
-- Weyl multiplication phase Im(a b*), for four displacements a,b,-a,-b.
theorem kick (a b c d : Int) :
    (b*c-a*d)+((b+d)*(-a)-(a+c)*(-b))+(d*(-c)-c*(-d))=2*(b*c-a*d) := by norm177
theorem mediator (a b c d : Int) :
    b*d-a*(-c)=a*c+b*d := by norm177
theorem remnant (n m a b : Int) :
    n*a+n*b-(n-m)*a-n*b=m*a := by norm177
theorem split (i n : Nat) (u : i ≤ 4) (v : n-i ≤ 4) : n ≤ 8 := by omega
theorem center3 (m n : Int) (a : 3*m = 3*n+1) : False := by omega
#print axioms frame
#print axioms fourFaces
#print axioms conserved
#print axioms probe
#print axioms second
#print axioms signed
#print axioms survive
#print axioms low
#print axioms impulse
#print axioms cross
#print axioms casimir
#print axioms gap
#print axioms varianceGate
#print axioms smeared
#print axioms collapse
#print axioms energyPower
#print axioms abelLocal
#print axioms pulse
#print axioms fanInvariant
#print axioms traceCancel
#print axioms phaseCancel
#print axioms area
#print axioms forward
#print axioms noClosed
#print axioms diagStep
#print axioms diagList
#print axioms fanDark
#print axioms fanBright
#print axioms kick
#print axioms mediator
#print axioms remnant
#print axioms split
#print axioms center3
end LocalGauge
