import Mathlib
noncomputable section
namespace L382
open Finset

section Algebra
variable {A : Type} [Ring A]

theorem eliminate (a b c d x y j k t : A)
    (ht : t * d = 1) (hx : a*x-b*y=j) (hy : d*y-c*x=k) :
    (a-b*t*c)*x = j+b*t*k := by
  rw [← hx, ← hy]
  have e : b*t*(d*y)=b*y := by rw [mul_assoc b t, ← mul_assoc t d, ht, one_mul]
  rw [mul_sub (b*t), e]
  noncomm_ring

theorem precision (u v b q : A) (h : q*(1+v*b) = 1) :
    (1-b*q*v)*(1+b*v) = 1 := by
  have e := congrArg (fun z : A => b*z*v) h
  dsimp only at e
  calc
    _ = 1+b*v-b*(q*(1+v*b))*v := by noncomm_ring
    _ = 1 := by rw [h]; simp

theorem stages (a b c d : A) :
    a+b*c+b*d = a+b*(c+d) := by noncomm_ring

theorem chainDrive (a b x j k : A) :
    b*(a*x+j)+k = (b*a)*x+(b*j+k) := by noncomm_ring

theorem covarianceStage (f g s h k : A) :
    f*(g*s*h)*k = (f*g)*s*(h*k) := by noncomm_ring
end Algebra

theorem completeSquare (x y b : ℝ) :
    (1+b^2)*((x-b*y)^2+y^2) = x^2 + ((1+b^2)*y-b*x)^2 := by ring

theorem detFork (a b u v q : ℝ) :
    (u+a^2*q)*(v+b^2*q)-(a*b*q)^2 = u*v + q*(a^2*v+b^2*u) := by ring

theorem independentImpossible (a b q : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hq : 0 < q) : a*b*q ≠ 0 :=
  mul_ne_zero (mul_ne_zero ha hb) (ne_of_gt hq)

theorem unitLoss (a b : ℝ) (ha : a ≠ 0) :
    1 < (1+a^2)*(1+b^2)-(a*b)^2 := by
  nlinarith [sq_pos_of_ne_zero ha, sq_nonneg b]

theorem cancelFork (a : ℝ) : a*a+a*(-a)=0 := by ring

theorem orthogonalSupport {ι : Type} (s : Finset ι) (a b : ι → ℂ)
    (h : ∀ i ∈ s, a i = 0 ∨ b i = 0) :
    ∑ i ∈ s, a i * star (b i) = 0 := by
  apply sum_eq_zero
  intro i hi
  rcases h i hi with e|e <;> simp [e]

theorem firstUnique {ι : Type} [PartialOrder ι] (K : Set ι) (a b : ι)
    (ha : a ∈ K) (hb : b ∈ K)
    (la : ∀ x ∈ K, ¬ x < a) (lb : ∀ x ∈ K, ¬ x < b)
    (h : a ≤ b ∨ b ≤ a) : a = b := by
  rcases h with e|e
  · exact e.eq_or_lt.resolve_right (lb a ha)
  · exact (e.eq_or_lt.resolve_right (la b hb)).symm

theorem forkIncomparable {ι : Type} [PartialOrder ι] (u a b : ι)
    (ha : u < a) (hb : u < b) (hab : a ≠ b)
    (ca : ∀ x, u < x → x < a → False) (cb : ∀ x, u < x → x < b → False) :
    ¬ a ≤ b ∧ ¬ b ≤ a := by
  constructor
  · exact fun h => cb a ha (lt_of_le_of_ne h hab)
  · exact fun h => ca b hb (lt_of_le_of_ne h (Ne.symm hab))

theorem tetrad (a b c d : ℂ) :
    (a*star b)*(c*star d)=(a*star d)*(c*star b) := by ring

theorem heldOut (a b c d : ℂ) (h : a*b=c*d) (hd : d ≠ 0) :
    c = a*b/d := (eq_div_iff hd).mpr h.symm

theorem chainVar (r s V : ℝ) :
    V*(1-s^2)+s^2*(V*(1-r^2))=V*(1-(s*r)^2) := by ring

theorem stationary (r V q : ℝ) (h : V=r^2*V+q) :
    q=V*(1-r^2) := by linarith

theorem noMemoryless (r q : ℝ) (hq : 0 < q) (h : q+r^2*q=q) :
    r=0 := by
  have e : r^2*q=0 := by linarith
  have k := (mul_eq_zero.mp e).resolve_right (ne_of_gt hq)
  nlinarith

theorem pathLength (z : ℂ) (m n : ℕ) : z^(m+n)=z^m*z^n := pow_add z m n

theorem loopDet (a u v : ℝ) (unit : u^2+v^2=1) :
    (1+2*a^2)^2 - (a^2*(1+u))^2-(a^2*v)^2 =
    1+4*a^2+2*a^4*(1-u) := by
  linear_combination -a^4 * unit

theorem normalize (x : ℝ) (hx : x ≠ 0) : x⁻¹*x=1 := inv_mul_cancel₀ hx

theorem passive (a b : ℝ) :
    (1-a^2)*(1-b^2)-(a*b)^2=1-a^2-b^2 := by ring

theorem noCopy (a b : ℝ) (h : 0 ≤ (1-a^2)*(1-b^2)-(a*b)^2) :
    a^2+b^2 ≤ 1 := by rw [passive] at h; linarith

theorem darkPort (n a b : ℝ) : n*a*b + (1-n)*a*b = a*b := by ring

theorem excess (p q r t : ℝ) (h : 1/r=1/(p*q)-t)
    (hr : r ≠ 0) (hp : p ≠ 0) (hq : q ≠ 0) :
    r-p*q=p*q*r*t := by
  field_simp at h
  nlinarith

theorem bright (p q z : ℝ) : ((p+q+2*z)-(p+q-2*z))^2/16=z^2 := by ring

theorem thermal : (1:ℝ)/((1+5/10)*(1+3/10)-8/100)=100/187 := by norm_num

theorem semigroupCount (a b c : ℕ) : a+(b+c) = a+b+c := by omega

theorem durationScale (n r k : ℝ) : k*r*n=r*(k*n) := by ring

theorem radarDelay (r t : ℝ) : 2*r+t=2*(r+t/2) := by ring

theorem returnMimic : 2*(40:ℕ)+4=2*42 := by decide

theorem noSitePrediction (a b x : ℝ) (h : x ≠ 0) (e : a ≠ b) :
    a*x ≠ b*x := fun k => e (mul_right_cancel₀ h k)
end L382
#print axioms L382.eliminate
#print axioms L382.precision
#print axioms L382.stages
#print axioms L382.chainDrive
#print axioms L382.covarianceStage
#print axioms L382.completeSquare
#print axioms L382.detFork
#print axioms L382.independentImpossible
#print axioms L382.unitLoss
#print axioms L382.cancelFork
#print axioms L382.orthogonalSupport
#print axioms L382.firstUnique
#print axioms L382.forkIncomparable
#print axioms L382.tetrad
#print axioms L382.heldOut
#print axioms L382.chainVar
#print axioms L382.stationary
#print axioms L382.noMemoryless
#print axioms L382.pathLength
#print axioms L382.loopDet
#print axioms L382.normalize
#print axioms L382.passive
#print axioms L382.noCopy
#print axioms L382.darkPort
#print axioms L382.excess
#print axioms L382.bright
#print axioms L382.thermal
#print axioms L382.semigroupCount
#print axioms L382.durationScale
#print axioms L382.radarDelay
#print axioms L382.returnMimic
#print axioms L382.noSitePrediction
