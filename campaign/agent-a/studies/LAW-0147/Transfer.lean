import Std
namespace Transfer
set_option maxHeartbeats 1000000
theorem exactSeq (a b r h : Nat) (h1 : r ≤ b) (h2 : h + r = a+b) :
    h = a + (b-r) := by omega
theorem net (k n p : Nat) (i : n = p+3) (rk : k ≤ p) :
    n-k = p-k+3 := by omega
theorem twisted (l s : Nat) (a : l ≤ 2) (b : s ≤ 1) :
    (9-l)-(6-l)=3 ∧ (7-s)-(4-s)=3 ∧ 6-l+2*(4-s)≥10 := by omega
theorem exactPure (l s : Nat) (a : l=0) (b : s=1) :
    9-l=9 ∧ 7-s=6 ∧ 4-s=3 := by omega
theorem exactJoint (l s : Nat) (a : l=2) (b : s=1) :
    9-l=7 ∧ 7-s=6 ∧ 6-l=4 ∧ 4-s=3 := by omega
theorem limitPlane (n r t : Nat) (e : n=26) (a : r=8) (b : t=2) :
    n-r-t=16 ∧ n-r>16 := by omega
theorem outside (n : Nat) (lower : 7 ≤ n) (mass : n=6) : False := by omega
theorem linearBound (l q c : Nat) (h : (l≤4 ∧ q≤1 ∧ c≤1) ∨ (l≤3 ∧ q≤2 ∧ c≤2)) :
    l+q+c ≤ 7 ∧ l < 6 := by omega
theorem downBound (r s t : Nat) (a : r≤4) (b : s≤4) (c : t≤4) :
    r+s+t≤12 ∧ 15-(r+s+t)≥3 := by omega
theorem slopeBound (d u q : Int) (a : d≥3) (b : u≥0) (c : q≥0) :
    -3+2*q+u+d≥0 := by omega
-- Symmetric Hessian argument for any bilinear pairing H over an additive target.
theorem mixed {V : Type} (H : V → V → Int) (x z : V) (g : Int)
    (symm : ∀ a b, H a b = H b a) (tangent : ∀ v, H v x=0)
    (correct : H x z + g=0) : g=0 := by
  rw [symm x z, tangent z] at correct
  omega
theorem pole (t v : Int) (cancel : t*v=1) : t≠0 ∧ v≠0 := by
  constructor
  · intro h; rw [h,Int.zero_mul] at cancel; omega
  · intro h; rw [h,Int.mul_zero] at cancel; omega
theorem mixedSlice (s x y : Int) (a : s+x*y=0) (b : -2*(x*y)=0) :
    s=0 ∧ x*y=0 := by omega
theorem absolute (l q r bL bR bC : Int) (a : bL=3*(l+q)) (b : bR=3*(l+r))
    (c : bC=3*(q+r)) : 6*l=bL+bR-bC ∧ 6*q=bC+bL-bR ∧ 6*r=bC+bR-bL := by omega
theorem prediction (l q r bL bR bC : Int) (a : bL=3*(l+q)) (b : bR=3*(l+r))
    (c : bC=3*(q+r)) (eq : q=r) : bR=bL ∧ bC=2*bL-6*l := by omega
theorem shift (l q r : Int) : 3*(q+r)-3*(l+q)=3*((q+1)+(r+1))-3*((l+1)+(q+1)) := by omega
theorem thermal (l q r w g : Int)
    (d : w = 27+3*(l+q)+3*(l+r)+3*(q+r))
    (e : g=15*(24+9*(9+2*(l+q+r)))) : g=15*(24+3*w) := by omega
theorem calorimeter (w g : Int) (h : g=15*(24+3*w)) : 45*w=g-360 := by omega
theorem pure (l b w c : Int) (p : l=6) (b1 : b=27)
    (b2 : c=2*b-6*l+9) (sum : w=c+2*(b+9)) : c=27 ∧ w=99 ∧ 11*c=3*w := by omega
theorem joint (l b w c : Int) (p : l=4) (b1 : b=21)
    (b2 : c=2*b-6*l+9) (sum : w=c+2*(b+9)) : c=27 ∧ w=87 ∧ 29*c=9*w := by omega
theorem unequal : (3:Nat)*29 ≠ 9*11 := by decide
-- A no-record branch may have arbitrary depth. Its partial sums inherit the mark ratio.
theorem markRatio (c n : Nat → Nat) (a b : Nat)
    (rate : ∀ i, b*c i = a*n i) (k : List Nat) :
    b*(k.map c).sum = a*(k.map n).sum := by
  induction k with
  | nil => simp
  | cons i k ih =>
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    rw [ih, rate]
theorem restrict (ci cf ni nf a b : Nat) (h : b*(ci+cf)=a*(ni+nf))
    (j : b*ci=a*ni) : b*cf=a*nf := by
  rw [Nat.mul_add, Nat.mul_add, j] at h
  omega
theorem distinguish (a b c d : Nat) (h : a*d≠c*b) (m s : Nat)
    (hpos : s>0) (x : m * b=s*a) (y : m * d=s*c) : False := by
  apply h
  apply Nat.eq_of_mul_eq_mul_left hpos
  rw [← Nat.mul_assoc, ← Nat.mul_assoc, ← x, ← y, Nat.mul_assoc, Nat.mul_assoc, Nat.mul_comm b d]
theorem hidden (n m p q : Nat) (a : n+m=3) (b : p+q=8)
    (c : n+p=3) : n≤3 ∧ m=p ∧ q≥5 := by omega
theorem coupling : (0+3=3 ∧ 3+5=8 ∧ 0+3=3) ∧ (3+0=3 ∧ 0+8=8 ∧ 3+0=3) := by decide
theorem tensorFlip (x y : Int) (h : 16*x=9*y) (j : 4*y=x) : x=0 ∧ y=0 := by omega
theorem conservation (hit dark rev pending n : Nat) (a : hit+dark+rev+pending=n) :
    hit≤n ∧ n-hit=dark+rev+pending := by omega
theorem loss (n hit c : Nat) (a : 4*hit=3*n) (b : 11*c=3*hit) : 44*c=9*n := by omega
theorem irrevocable (f : Nat → Nat) (inj : ∀ x y, f x=f y → x=y)
    (x y : Nat) (xy : x≠y) (set : f x=y) (keep : f y=y) : False := by
  exact xy (inj x y (set.trans keep.symm))
#print axioms exactSeq
#print axioms net
#print axioms twisted
#print axioms exactPure
#print axioms exactJoint
#print axioms limitPlane
#print axioms outside
#print axioms linearBound
#print axioms downBound
#print axioms slopeBound
#print axioms mixed
#print axioms pole
#print axioms mixedSlice
#print axioms absolute
#print axioms prediction
#print axioms shift
#print axioms thermal
#print axioms calorimeter
#print axioms pure
#print axioms joint
#print axioms unequal
#print axioms markRatio
#print axioms restrict
#print axioms distinguish
#print axioms hidden
#print axioms coupling
#print axioms tensorFlip
#print axioms conservation
#print axioms loss
#print axioms irrevocable
theorem gain (scale err : Nat) (small : 11*err < scale) :
    5*(scale+err)<6*(scale-err) := by omega
theorem mixedRange (x y total : Nat) (trace : x+y=total) :
    x≤total ∧ y≤total := by omega
theorem parityRival : 6*11 ≠ 9*(3:Nat) := by decide
theorem rangeWitness (a b : Nat) (h : a ≤ b) : a+(b-a)=b := by omega
#print axioms gain
#print axioms mixedRange
#print axioms parityRival
#print axioms rangeWitness
end Transfer
