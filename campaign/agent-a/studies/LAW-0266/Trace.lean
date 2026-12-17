import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Matching
-- z=|Phi|²/f². Values and derivatives of the same matter potential.
def twoI (w0 w1 p0 p1 : ℝ) : ℝ := 2*(w0-w1)+p0+p1

theorem polynomial (w0 w1 p0 p1 c b a : ℝ) :
    twoI (w0+c) (w1+c+b+a) (p0+b) (p1+b+2*a) = twoI w0 w1 p0 p1 := by
  unfold twoI
  ring

theorem logSlope (k g : ℝ) : twoI 0 k 0 (2*k+g) = g := by
  unfold twoI
  ring

theorem add (a b c d e f g h : ℝ) :
    twoI (a+e) (b+f) (c+g) (d+h) = twoI a b c d + twoI e f g h := by
  unfold twoI
  ring

theorem split (M beta S W0 J delta : ℝ) (hs : M*S= -4*beta*W0)
    (hd : W0=J+delta) :
    M*S + 4*beta*J = -4*beta*delta := by rw [hs,hd]; ring

theorem scaleFree (M beta S W0 : ℝ) (hm : M≠0) (hs : M*S= -4*beta*W0)
    (hzero : W0=0) : S=0 := by
  rw [hzero,mul_zero] at hs
  exact (mul_eq_zero.mp hs).resolve_left hm

theorem target (w j : ℝ) (a : w ≤ -2992) (b : -0.00000321≤j) :
    w < 930000000*j := by linarith

theorem cross (beta M f P crossMass : ℝ)
    (eq : crossMass*(M*f)=8*beta*P) :
    crossMass^2*(M*f)^2 = 64*beta^2*P^2 := by
  rw [← mul_pow, eq]; ring

theorem cold (a b c : ℝ) (d : a*b<c^2) (h : 0<a) :
    a*(-c)^2+2*c*(-c)*a+b*a^2<0 := by
  nlinarith [mul_lt_mul_of_pos_left d h]

theorem determinant (a b c l : ℝ) :
    (a-l)*(b-l)-c^2=l^2-(a+b)*l+a*b-c^2 := by ring

theorem coldGate (w0 w1 p0 p1 D R T C : ℝ)
    (obs : twoI w0 w1 p0 p1= -C)
    (f : -D≤w0-w1) (curv : -R≤p0) (pole : -T≤p1) :
    C≤2*D+R+T := by unfold twoI at obs; linarith

theorem ratioBound (w0 w1 p0 p1 D R C : ℝ)
    (obs : twoI w0 w1 p0 p1= -C)
    (f : |w0-w1|≤D) (curv : |p0|≤R) :
    |p1+C|≤2*D+R := by
  unfold twoI at obs
  rw [abs_le] at *
  constructor <;> linarith

theorem cubic : twoI 0 1 0 3 = 1 := by unfold twoI; norm_num
theorem repair (C : ℝ) : twoI (-C/2) 0 (2*C) 0 = C := by unfold twoI; ring

theorem pair (mass soft : ℝ) :
    2*(mass+soft)^2+2*(mass+soft)^2-4*mass^2 = 8*mass*soft+4*soft^2 := by ring

theorem spectrum (xs : List ℝ) :
    (xs.map fun x => 2*x^2+2*x^2-4*x^2).sum=0 := by
  induction xs with
  | nil => simp
  | cons x xs ih => rw [List.map_cons,List.sum_cons,ih]; ring

theorem str4 (a b c d : ℝ) (m : a+b=c+d) (s : a^2+b^2=c^2+d^2) :
    (a=c ∧ b=d) ∨ (a=d ∧ b=c) := by
  have h : (a-c)*(a-d)=0 := by
    have hb : b=c+d-a := by linarith
    rw [hb] at s
    nlinarith
  rcases mul_eq_zero.mp h with e|e
  · left; constructor <;> linarith
  · right; constructor <;> linarith

theorem jump (p s k d : ℝ) (eqn : p*k=s*d) (h : 0<k) (g : 0≤s) (e : 0≤d) :
    0≤p := by nlinarith [mul_nonneg g e]

theorem compression (t z b k : ℝ) (ht : 0<t) (hz : 0≤z) (hk : 0≤k) (hb : k≤b) :
    k/(t+z*k) ≤ b/(t+z*b) := by
  rw [div_le_div_iff₀ (by positivity) (by have : 0≤b := le_trans hk hb; positivity)]
  nlinarith

theorem cube (x y : ℝ) (h : y≤x) (a : 0≤y) : y^3 ≤ x^3 :=
  pow_le_pow_left₀ a h 3

theorem traceFloor (l : List ℝ) (m : ℝ) (hm : 0≤m) (hl : ∀x∈l, m≤x) :
    (l.length:ℝ)*m^3 ≤ (l.map fun x => x^3).sum := by
  induction l with
  | nil => simp
  | cons x l ih =>
    have he := cube x m (hl x (by simp)) hm
    have hv := ih (by intro i hi; exact hl i (by simp [hi]))
    simp only [List.length_cons,Nat.cast_add,Nat.cast_one,List.map_cons,List.sum_cons]
    linarith

theorem radialPair (m u t : ℝ) :
    (m+t*u)^2+(m-t*u)^2=2*m^2+2*t^2*u^2 := by ring
theorem productPair (m u t : ℝ) :
    (m+t*u)*(m-t*u)=m^2-t^2*u^2 := by ring
theorem response (n z : ℝ) :
    2*(0-1)+n=z ↔ n=z+2 := by constructor <;> intro h <;> linarith

theorem dual (A ref gap gref cost price eps : ℝ) (p : 0≤price)
    (h : price*(gap-gref)-(A-ref) ≤ cost) (hg : -eps≤gap) :
    ref-price*(eps+gref)-cost≤A := by nlinarith [mul_le_mul_of_nonneg_left hg p]

theorem gaugeConflict (A lower high : ℝ) (x : lower≤A) (y : A≤high)
    (hl : 12.65≤lower) (hu : high≤9.61) : False := by linarith

theorem normalSpeed (h j k : ℝ) (a : 0<k) (b : k≤h) (p : 0≤j) :
    j/h ≤ j/k := by
  rw [div_le_div_iff₀ (by linarith) a]
  exact mul_le_mul_of_nonneg_left b p

theorem work (v i r d : ℝ) (b : r≤2*v) (p : i≤v/2)
    (e : d≤r+i) : d≤5*v/2 := by linarith

theorem absForce (p n t v : ℝ) (x : p≤5*v/2) (y : 2*n+t≤v) :
    p+2*n+t≤7*v/2 := by linarith

theorem pauli (p hi : ℝ) (c : p≤1) (d : 0≤hi) :
    p*hi ≤ hi := by nlinarith

theorem speedTail (u t : ℝ) (a : 0≤u) (b : 4*t≤1) :
    u*(26/4+(9/8)*30*t) ≤ 15*u := by nlinarith

theorem decay (k e x : ℝ) (h : 0≤k) (a : 0≤e) (eqn : x^2 ≤ e^2*k^2) :
    x ≤ e*k := by nlinarith [mul_nonneg a h]

theorem ratio (a b c d : ℝ) : (a*b)*(c*d)=(a*c)*(b*d) := by ring
theorem phase (A nu t : ℝ) : nu*(A*t)=(A*nu)*t := by ring
theorem ruler (A k L : ℝ) : k*(A*L)=(A*k)*L := by ring
theorem clockRival (n t q : ℝ) (hq : q≠0) : n/q*(q*t)=n*t := by field_simp; ring
theorem conformal (u v w : ℝ) : (u-v)+(v-w)=u-w := by ring

end Matching
#print axioms Matching.polynomial
#print axioms Matching.logSlope
#print axioms Matching.add
#print axioms Matching.split
#print axioms Matching.scaleFree
#print axioms Matching.target
#print axioms Matching.cross
#print axioms Matching.cold
#print axioms Matching.determinant
#print axioms Matching.coldGate
#print axioms Matching.ratioBound
#print axioms Matching.cubic
#print axioms Matching.repair
#print axioms Matching.pair
#print axioms Matching.spectrum
#print axioms Matching.str4
#print axioms Matching.jump
#print axioms Matching.compression
#print axioms Matching.cube
#print axioms Matching.traceFloor
#print axioms Matching.radialPair
#print axioms Matching.productPair
#print axioms Matching.response
#print axioms Matching.dual
#print axioms Matching.gaugeConflict
#print axioms Matching.normalSpeed
#print axioms Matching.work
#print axioms Matching.absForce
#print axioms Matching.pauli
#print axioms Matching.speedTail
#print axioms Matching.decay
#print axioms Matching.ratio
#print axioms Matching.phase
#print axioms Matching.ruler
#print axioms Matching.clockRival
#print axioms Matching.conformal

namespace Matching
-- Finite matrix algebra over a supplied enumeration of the fields.
abbrev Mat (ι : Type) := ι → ι → ℝ
def dot {ι : Type} (s : List ι) (A B : Mat ι) : Mat ι :=
  fun i k => (s.map fun j => A i j * B j k).sum
def tr {ι : Type} (s : List ι) (A : Mat ι) : ℝ := (s.map fun i => A i i).sum

lemma exchange {ι : Type} (r s : List ι) (g : ι → ι → ℝ) :
    (r.map fun i => (s.map fun j => g i j).sum).sum =
    (s.map fun j => (r.map fun i => g i j).sum).sum := by
  induction r with
  | nil => simp
  | cons i r ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    clear ih
    induction s with
    | nil => simp
    | cons j s h =>
      simp only [List.map_cons, List.sum_cons]
      rw [← h]
      ring

lemma cyclic {ι : Type} (s : List ι) (A B : Mat ι) :
    tr s (dot s A B) = tr s (dot s B A) := by
  unfold tr dot
  rw [exchange s s (fun i j => A i j * B j i)]
  simp only [mul_comm]

-- Left and right scalar blocks are the two tree squared-mass matrices.
-- The Dirac contribution uses four spin and antiparticle states per singular value.
theorem treeStr {ι : Type} (s : List ι) (Y Yt : Mat ι) :
    2 * tr s (dot s (dot s Y Yt) (dot s Y Yt)) +
    2 * tr s (dot s (dot s Yt Y) (dot s Yt Y)) -
    4 * tr s (dot s (dot s Yt Y) (dot s Yt Y)) = 0 := by
  have sml (r : List ι) (a : ι → ℝ) (b : ℝ) :
      (r.map a).sum * b = (r.map fun i => a i * b).sum := by
    induction r with
    | nil => simp
    | cons i r ih => simp only [List.map_cons, List.sum_cons, add_mul, ih]
  have smr (r : List ι) (a : ι → ℝ) (b : ℝ) :
      b * (r.map a).sum = (r.map fun i => b * a i).sum := by
    induction r with
    | nil => simp
    | cons i r ih => simp only [List.map_cons, List.sum_cons, mul_add, ih]
  have h (A B C : Mat ι) : dot s (dot s A B) C = dot s A (dot s B C) := by
    funext i j
    unfold dot
    simp only [sml, smr, mul_assoc]
    exact exchange s s (fun k l => A i l * (B l k * C k j))
  rw [h Y Yt, cyclic s Y, h Yt, h Y, h Yt]
  ring
end Matching
#print axioms Matching.exchange
#print axioms Matching.cyclic
#print axioms Matching.treeStr
