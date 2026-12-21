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

theorem precision (v b q : A) (h : q*(1+v*b) = 1) :
    (1-b*q*v)*(1+b*v) = 1 := by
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
section Semigroup
variable {M E : Type} [Monoid M] [AddCommGroup E]
theorem central (N : M → E) (F : M → E → E)
    (law : ∀ a b, N (a*b) = N a + F a (N b))
    (r x : M) (comm : r*x=x*r) :
    N x - F r (N x) = N r - F x (N r) := by
  have e : N r + F r (N x) = N x + F x (N r) := by
    rw [← law, comm, law]
  rw [sub_eq_sub_iff_add_eq_add]
  exact e.symm

theorem reset (N : M → E) (F : M → E → E)
    (law : ∀ a b, N (a*b) = N a + F a (N b))
    (z x : M) (e : x*z=z) :
    N x = N z - F x (N z) := by
  apply eq_sub_iff_add_eq.mpr
  rw [← law,e]

theorem telescopes (F : M → E →+ E) (V : E)
    (a b : M) (h : ∀ x, F (a*b) x=F a (F b x)) :
    V-F (a*b) V = (V-F a V)+ F a (V-F b V) := by
  rw [h, map_sub]
  abel
end Semigroup

theorem attenuationUnique (p r y z : ℝ)
    (h : z+r*y=y+p*z) (hr : r<1) :
    y=z/(1-r)*(1-p) := by
  have e : 1-r ≠ 0 := by linarith
  field_simp
  <;> linarith

theorem balance (p q v : ℝ) :
    v*(1-p)+p*(v*(1-q))=v*(1-p*q) := by ring

theorem mismatched (p q v w : ℝ) :
    w*(1-p)+p*v*(1-q)-v*(1-p*q)=(w-v)*(1-p) := by ring

theorem thermalShift (p v u : ℝ) : v*(1-p)+p*u=v+(u-v)*p := by ring

theorem quantumFloor (p v : ℝ) (hp : p < 1)
    (h : (1-p)/2 ≤ v*(1-p)) : 1/2 ≤ v := by
  by_contra! e
  nlinarith [mul_pos (sub_pos.mpr e) (sub_pos.mpr hp)]

theorem vacuumDark (p : ℝ) : (1-p)/2+p/2=1/2 := by ring

theorem gainLaw (p v : ℝ) (hp : p>1) (hv : v>0) : v*(1-p)<0 :=
  mul_neg_of_pos_of_neg hv (by linarith)

theorem invariantPhase (a : ℂ) (h : a = -a) : a = 0 := by
  have e : (2 : ℂ)*a = 0 := by rw [two_mul]; exact eq_neg_iff_add_eq_zero.mp h
  exact (mul_eq_zero.mp e).resolve_left (by norm_num)

theorem uniformBath (a b u v : ℝ) :
    u*a*b-v*a*b=(u-v)*a*b := by ring

theorem bareShift (v u q : ℝ) : (v+q)-(u+q)=v-u := by ring
section Thinning
variable {ι Ω : Type}
def massless (C : ι → ι → ℝ) (i j : ι) := C i j / 2

theorem masslessKept (C : ι → ι → ℝ) (k : Ω → ι) (a b : Ω) :
    massless C (k a) (k b) = massless (fun i j => C (k i) (k j)) a b := rfl

theorem keepProduct (s : Finset ι) (p : ℝ) :
    (∏ _i ∈ s, p) = p^s.card := by simp

theorem chainCount (paths : Finset ι) (outcomes : Finset Ω)
    (w : Ω → ℝ) (kept : ι → Ω → ℝ) (p : ℝ) (k : ℕ)
    (h : ∀ i ∈ paths, ∑ o ∈ outcomes, w o * kept i o = p^k) :
    (∑ o ∈ outcomes, w o * (∑ i ∈ paths, kept i o)) =
      (paths.card : ℝ)*p^k := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  calc
    _ = ∑ _i ∈ paths, p^k := sum_congr rfl h
    _ = _ := by simp

theorem inversePath (k : ℕ) (p e r : ℝ) (hp : p ≠ 0) :
    p^k * ((p*r)*(e/p)^(k+1)) = r*e^(k+1) := by
  rw [div_pow,pow_succ p k]
  field_simp
  <;> ring

theorem coverFails (a p : ℝ) (ha : 0 < a) (hp : p < 1) :
    p*a < a := by nlinarith

theorem threeChain (p e : ℝ) (hp : p ≠ 0) :
    (1-p)*1 + p*(1-9*e/p) = 1-9*e := by field_simp

theorem threeVar (p e : ℝ) (hp : p ≠ 0) :
    (1-p)*(1-(1-9*e))^2 + p*((1-9*e/p)-(1-9*e))^2 =
    81*e^2*(1-p)/p := by field_simp; ring

theorem chaosFactor (k : ℕ) (r e : ℝ) :
    (e^k)^2*r^k = e^k*(e*r)^k := by rw [mul_pow]; ring

theorem stability (e : ℝ) (he : 0 ≤ e) (h : e ≤ 1) (k : ℕ) :
    e^(k+1) ≤ e := by
  rw [pow_succ]
  have ep : e^k ≤ 1 := pow_le_one₀ he h
  nlinarith

theorem mixing (a b t : ℝ) :
    t*a^2 + (1-t)*b^2 - (t*a+(1-t)*b)^2 = t*(1-t)*(a-b)^2 := by ring

theorem projectedSM : (41:ℝ)/20-3*(-19/6)/2-7= -1/5 := by norm_num

theorem ratioPower (x u : ℝ) : -4*(x+u/40) = -4*x-u/10 := by ring

theorem aggregate (a b d : ℝ) (e : d = a+b) :
    d^2-a^2-b^2=2*a*b := by rw [e]; ring
end Thinning
theorem pairDilemma (p a : ℝ) (hp : p < 1) (ha : 0 < a) :
    p*a-a < 0 := by nlinarith

theorem liftNormalization (p e x : ℝ) (hp : p ≠ 0) (he : e ≠ 0) :
    ((x/e^2)/p^2) = x/(p*e)^2 := by field_simp <;> ring

theorem weightDiag (p x : ℝ) (hp : p ≠ 0) :
    p*x/p^2=x/p := by field_simp <;> ring

theorem weightedPositive (p x : ℝ) (hx : 0 ≤ x) : 0 ≤ x / p^2 :=
  div_nonneg hx (sq_nonneg p)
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
#print axioms L382.central
#print axioms L382.reset
#print axioms L382.telescopes
#print axioms L382.attenuationUnique
#print axioms L382.balance
#print axioms L382.mismatched
#print axioms L382.thermalShift
#print axioms L382.quantumFloor
#print axioms L382.vacuumDark
#print axioms L382.gainLaw
#print axioms L382.invariantPhase
#print axioms L382.uniformBath
#print axioms L382.bareShift
#print axioms L382.masslessKept
#print axioms L382.keepProduct
#print axioms L382.chainCount
#print axioms L382.inversePath
#print axioms L382.coverFails
#print axioms L382.threeChain
#print axioms L382.threeVar
#print axioms L382.chaosFactor
#print axioms L382.stability
#print axioms L382.mixing
#print axioms L382.projectedSM
#print axioms L382.ratioPower
#print axioms L382.aggregate
#print axioms L382.pairDilemma
#print axioms L382.liftNormalization
#print axioms L382.weightDiag
#print axioms L382.weightedPositive
