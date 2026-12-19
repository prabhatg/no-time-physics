import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity

namespace Response
section
variable {R : Type*} [Ring R]
-- Absorb the scalar g²/ρ into A. B is its transpose.
theorem feedback (A L : R) (e : L*(1+A)=1) : L*A=1-L := by
  rw [mul_add,mul_one] at e
  exact eq_sub_of_add_eq (by rw [add_comm,e])

theorem congruence (A B L M : R) (e : L*(1+A)=1) (f : (1+B)*M=1) :
    L*(A-B)*M = M-L := by
  have h : B*M=1-M := by
    rw [add_mul,one_mul] at f
    exact eq_sub_of_add_eq (by rw [add_comm,f])
  rw [mul_sub,sub_mul,feedback A L e,mul_assoc,h,mul_sub,sub_mul,mul_one,one_mul]
  abel

theorem solve (A L h : R) (e : (1+A)*L=1) : (1+A)*(L*h)=h := by
  rw [← mul_assoc,e,one_mul]
theorem unique (A L x y : R) (e : L*(1+A)=1) (h : (1+A)*x=y) : x=L*y := by
  rw [← h,← mul_assoc,e,one_mul]

theorem ward (B D x : R) (closed : B*D=0) : B*(D*x)=0 := by
  rw [← mul_assoc,closed,zero_mul]
theorem fullRank (D U x : R) (left : U*D=1) (stat : D*x=0) : x=0 := by
  calc
    x = (U*D)*x := by rw [left,one_mul]
    _ = 0 := by rw [mul_assoc,stat,mul_zero]

theorem cancel (a b u v : R) (h : v*u=1) : (b*v)*(u*a)=b*a := by
  rw [mul_assoc,← mul_assoc v,h,one_mul]

theorem swap (a b u v : R) (h : u*v=v*u) : a*(u*(v*b))=a*(v*(u*b)) := by
  rw [← mul_assoc u,h,mul_assoc v]
end

theorem maxwell (e h g q : ℝ) :
    e^2/2-e*h-g*e*q = (e-(h+g*q))^2/2-(h+g*q)^2/2 := by ring

-- Terms for one later/earlier pair of Weyl branch parameters.
theorem phase (a b c d : ℝ) :
    (a*b-c*d-c*b+d*a)/2 = (a-c)*((b+d)/2) := by ring
theorem nonzero (k g : ℝ) (hk : 0<k) (hg : 0<g) : 0<g^2*k := by positivity
theorem responseNoise (u v c t : ℝ) (hu : 0 < u)
    (pos : ∀ x y : ℝ, 0 ≤ u*(x^2+y^2)+2*(c*x+t*y)+v) :
    c^2+t^2 ≤ u*v := by
  have h := pos (-c/u) (-t/u)
  have e : u*( (-c/u)^2+(-t/u)^2)+2*(c*(-c/u)+t*(-t/u))+v = (u*v-c^2-t^2)/u := by field_simp;ring
  rw [e] at h
  have hh := (le_div_iff₀ hu).mp h
  linarith
theorem saturate (b : ℝ) :
    1/4*((1+b^2)/4) - (-b/4)^2 = 1/16 := by ring
theorem rootCost (k q b d w : ℝ) (hk : 0 < k) (hq : 0 < q)
    (h : 1/16 ≤ w*((b-d)*(1/k+1/q))) :
    k*q ≤ 16*w*(b-d)*(k+q) := by
  field_simp at h
  have hh := (le_div_iff₀ (mul_pos hk hq)).mp h
  linarith
theorem starLimit (k b d w : ℝ) (hd : 0 ≤ d) (hw : 0 ≤ w)
    (allq : ∀ q : ℕ, 0 < q → k*q ≤ 16*w*(b-d)*(k+q)) :
    k ≤ 16*w*b := by
  by_contra! bad
  obtain ⟨n,hn⟩ := exists_nat_gt (max 0 (16*w*(b-d)*k/(k-16*w*b)))
  have hn0 := lt_of_le_of_lt (le_max_left _ _) hn
  have hp : 0 < n := by exact_mod_cast hn0
  have hh := (div_lt_iff₀ (by linarith : 0 < k-16*w*b)).mp (lt_of_le_of_lt (le_max_right _ _) hn)
  linarith [allq n hp, show 0 ≤ w*d*(n:ℝ) by positivity]

theorem squeezed (b : ℝ) (hb : 0 < b) (k : ℝ) :
    16*b*(b+k/(16*b))=16*b^2+k := by field_simp;ring
theorem contrast (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (h : 1 ≤ 4*p*q) :
    1 ≤ p+q := by nlinarith [sq_nonneg (p-q)]
theorem generator (a b : ℝ) : (a+b)^2-(a-b)^2=4*a*b := by ring
theorem spin (s c z : ℝ) : (1+z)/2*(-s-c)+(1-z)/2*(-s+c) = -s-z*c := by ring
theorem spinLoss (s : ℝ) (h : s<1/2) : -(1-s)/2 < -(1/4:ℝ) := by linarith
theorem starStep (a b c s : ℝ) : ((a*c-b*s)+(a*c+b*s))/2=a*c := by ring
theorem boundary (u a v : ℝ) (e : v-u= -v+u+a*v) :
    (2-a)*v=2*u := by linarith

theorem corners (u v p q : ℝ) : u*v-u*q-p*v+p*q=(u-p)*(v-q) := by ring
theorem overlap (a b n : ℝ) : (a+b-(a+b-2*n))/2=n := by ring
theorem thinning (x : ℝ) : (2*x)^2/4=x^2 := by ring
theorem boost (u v b : ℝ) (hb : 0 < b) : (b*u)*(v/b)=u*v := by field_simp;ring
theorem length (t l : ℝ) (ht : 0 ≤ t) (h : l ≤ t) :
    Real.sqrt (t^2)-Real.sqrt ((t-l)^2)=l := by
  rw [Real.sqrt_sq ht,Real.sqrt_sq (by linarith : 0 ≤ t-l)]
  ring
end Response
#print axioms Response.feedback
#print axioms Response.congruence
#print axioms Response.solve
#print axioms Response.unique
#print axioms Response.ward
#print axioms Response.fullRank
#print axioms Response.cancel
#print axioms Response.swap
#print axioms Response.maxwell
#print axioms Response.phase
#print axioms Response.nonzero
#print axioms Response.responseNoise
#print axioms Response.saturate
#print axioms Response.rootCost
#print axioms Response.starLimit
#print axioms Response.squeezed
#print axioms Response.contrast
#print axioms Response.generator
#print axioms Response.spin
#print axioms Response.spinLoss
#print axioms Response.starStep
#print axioms Response.boundary
#print axioms Response.corners
#print axioms Response.overlap
#print axioms Response.thinning
#print axioms Response.boost
#print axioms Response.length

namespace Selection
-- The prior is the mixture of the no-pair and rejected posteriors.
theorem capacity (p a b w : ℝ) (hi : p ≤ 1)
    (la : -(1/2:ℝ) ≤ a) (ua : a ≤ 1) (lb : -(1/2:ℝ) ≤ b) (ub : b ≤ 1)
    (mix : w=p*a+(1-p)*b) : |a-w| ≤ (3/2)*(1-p) := by
  rw [abs_le]
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ a-b+3/2 by linarith)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ b-a+3/2 by linarith)]
theorem necessary (p a w : ℝ) (h : |a-w| ≤ (3/2)*(1-p)) :
    p ≤ 1 - 2*|a-w|/3 := by linarith
end Selection
#print axioms Selection.capacity
#print axioms Selection.necessary
