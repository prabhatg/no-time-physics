import Mathlib

namespace L349

noncomputable def F (x y l : ℝ) :=
  l^2 * (3*x*y+l^2-2*l*(x+y))/(x*y-l^2)

theorem denom (x y l : ℝ) (hl : 0 < l) (hx : l < x) (hy : l < y) :
    0 < x*y-l^2 := by
  have xp : 0 < x := by linarith
  nlinarith [mul_pos (sub_pos.mpr hx) hl, mul_pos xp (sub_pos.mpr hy)]

theorem overlapDeriv (x y l : ℝ) (hl : 0 < l) (hx : l < x) (hy : l < y) :
    HasDerivAt (F x y) (2*l*(x-l)*(y-l)*(3*x*y-l^2)/(x*y-l^2)^2) l := by
  have h := denom x y l hl hx hy
  have id := hasDerivAt_id' l
  have d := id.pow 2
  have c := hasDerivAt_const l (3*x*y)
  have b := (hasDerivAt_const l (x*y)).sub d
  have a := d.mul ((c.add d).sub ((id.const_mul 2).mul_const (x+y)))
  convert a.div b (ne_of_gt h) using 1
  ring

theorem strict (x y : ℝ) :
    StrictMonoOn (F x y) (Set.Ioo 0 (min x y)) := by
  have hh : ∀ l ∈ Set.Ioo 0 (min x y),
      HasDerivAt (F x y) (2*l*(x-l)*(y-l)*(3*x*y-l^2)/(x*y-l^2)^2) l := by
    intro l h
    exact overlapDeriv x y l h.1 (lt_min_iff.mp h.2).1 (lt_min_iff.mp h.2).2
  apply strictMonoOn_of_deriv_pos (convex_Ioo 0 (min x y))
  · exact fun l h => (hh l h).continuousAt.continuousWithinAt
  · intro l hi
    have h : l ∈ Set.Ioo 0 (min x y) := interior_subset hi
    rw [(hh l h).deriv]
    have hx := (lt_min_iff.mp h.2).1
    have hy := (lt_min_iff.mp h.2).2
    have hl := h.1
    have hp := denom x y l hl hx hy
    have h1 : 0 < x-l := by linarith
    have h2 : 0 < y-l := by linarith
    have h3 : 0 < 3*x*y-l^2 := by nlinarith [sq_nonneg l]
    positivity

theorem unique (x y l m : ℝ) (a : l ∈ Set.Ioo 0 (min x y))
    (b : m ∈ Set.Ioo 0 (min x y)) (e : F x y l = F x y m) : l=m :=
  (strict x y).injOn a b e

theorem loss (x y l : ℝ) (h : 0 < x*y-l^2) :
    x^2-F x y l = (x-l)^2*(x*y+2*y*l-l^2)/(x*y-l^2) := by
  unfold F
  field_simp
  ring

theorem rangeSq (a b c d : ℝ) (h : 0 < a*d) :
    (a*b-a*d)*(c*d-a*d)/(a*d)=(c-a)*(b-d) := by
  rw [div_eq_iff (ne_of_gt h)]
  ring

theorem boosted (a b c d t : ℝ) (h : 0 < t) :
    (a*t)*(d/t)=a*d ∧ (a*t)*(b/t)=a*b ∧ (c*t)*(d/t)=c*d := by
  constructor
  · field_simp
    ring
  · constructor <;> field_simp <;> ring

theorem rootshift (q : ℝ) (hq : 0 < q) : 0 < (1+q/2)^2-1 := by nlinarith

theorem different (s a k d : ℝ) (hs : 0 < s) (ha : 0 < a) (hk : 0 < k) (hd : 0 < d) :
    8/(k*(s+a)*d) < 8/(k*s*d) := by
  apply div_lt_div_of_pos_left (by norm_num) (by positivity)
  exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left (by linarith) hk) hd

theorem invariantSeed (p : ℝ) (h : p=p*p) : p=0 ∨ p=1 := by
  have he : p*(p-1)=0 := by nlinarith
  rcases mul_eq_zero.mp he with H|H
  · exact Or.inl H
  · right; linarith

theorem additive (x y : ℝ) (h : (x+y)^2=x^2+y^2) : x*y=0 := by nlinarith

theorem pairgram (x y : ℝ) : 0 ≤ (x*y)^2 := sq_nonneg _

theorem fourth (s2 s3 s4 : ℝ) (h : s3^2 ≤ s2*s4) :
    3*(2*s3)^2 ≤ 2*6*s2*s4 := by nlinarith

theorem csStep (x y : ℝ) :
    x^2*y^4 + y^2*x^4 - 2*x^3*y^3 = (x*y*(x-y))^2 := by ring

theorem tetra (x y z u : ℝ) :
    (x*y)*(y*z)*(z*u)*(u*x)=(x*y*z*u)^2 := by ring

theorem ambiguity : (1:ℝ)^2+4^2+5^2+8^2=2^2+2^2+7^2+7^2 ∧
    (1:ℝ)^3+4^3+5^3+8^3=2^3+2^3+7^3+7^3 ∧
    (1:ℝ)^4+4^4+5^4+8^4-(2^4+2^4+7^4+7^4)=144 := by norm_num

theorem intervalGate : (4978:ℝ)*(1+2/2000)^(-8:ℤ) >
    4834*(1-4/2000)^(-4:ℤ) := by norm_num

theorem tensor (s e : ℝ) : 10*e^2*(s^2/30)=s*(e^2*s/3) := by ring

theorem ward (u v w : ℝ) (h : u=v) : (u+w)-(v+w)=0 := by linarith

theorem loop (u v w a b c : ℝ) :
    (u+a-b)+(v+b-c)+(w+c-a)=u+v+w := by ring

theorem quadrature (r f g : ℝ) (hr : 0 < r) :
    (f/(2*r) - g/2)/(2*r^2)=(f-r*g)/(4*r^3) := by
  field_simp
  ring

theorem scalarPulse (e : ℝ) (h : 0 < e) :
    e^2 > 0 ∧ 3*e^2 - (3*e)^2/3 = 0 := by
  exact ⟨sq_pos_of_pos h, by ring⟩

theorem gram {R : Type*} [Ring R] [StarRing R] (h y J P : R)
    (hh : star h = h) (hy : star y = y) (hj : star J = -J) (comm : J*h=h*J) :
    star (J*h*P-y*P)*P + star P*(J*h*P-y*P) = -(star P*y*P + star P*y*P) := by
  have jh : star (J*h) = -(J*h) := by rw [star_mul, hh, hj, mul_neg, comm]
  rw [star_sub, star_mul, jh, star_mul, hy]
  noncomm_ring

theorem definite {V : Type*} [Zero V] (P : V ≃ V) (p0 : P 0 = 0)
    (Q G : V → ℝ) (g : ∀ v, G v = -2 * Q (P v)) :
    (∀ v, v ≠ 0 → G v < 0) ↔ (∀ w, w ≠ 0 → 0 < Q w) := by
  constructor
  · intro h w hw
    obtain ⟨v, rfl⟩ := P.surjective w
    have hv : v ≠ 0 := by intro t; exact hw (t ▸ p0)
    linarith [h v hv, g v]
  · intro h v hv
    have hw : P v ≠ 0 := by intro t; exact hv (P.injective (t.trans p0.symm))
    linarith [h (P v) hw, g v]

open MeasureTheory in
theorem unitJac (f : (Fin 8 → ℝ) →ₗ[ℝ] (Fin 8 → ℝ)) (h : LinearMap.det f = 1) :
    Measure.map f volume = volume := by
  rw [Real.map_linearMap_volume_pi_eq_smul_volume_pi (by rw [h]; norm_num)]
  simp [h]

theorem scaling (d : ℤ) (t : ℝ) (ht : t ≠ 0) :
    (t^(d-2))^2 / t^d = t^(d-4) := by
  rw [sq, ← zpow_add₀ ht, ← zpow_sub₀ ht]
  congr 1
  ring

theorem curveSlope (x y l k : ℝ) (hl : 0 < l) (hx : l < x) (hy : l < y)
    (hk : k*l < 1) :
    0 < 3*x*y-l^2-2*k*l*x*y := by
  have a := denom x y l hl hx hy
  have b : 0 < x*y := by nlinarith [sq_nonneg l]
  nlinarith [mul_pos (sub_pos.mpr hk) b]

theorem curveDerivative (x y l k : ℝ) (h : 0 < x*y-l^2) (hk : k*l < 1) :
    2*l/(1-k*l) + ((2*l*(x-l)*(y-l)*(3*x*y-l^2)/(x*y-l^2)^2-2*l)*(1-k*l)
    + k*(F x y l-l^2))/(1-k*l)^2 =
    2*l*(x-l)*(y-l)*(3*x*y-l^2-2*k*l*x*y)/((x*y-l^2)^2*(1-k*l)^2) := by
  have hk' : 0 < 1-k*l := by linarith
  unfold F
  field_simp
  ring

theorem smear (r t a : ℝ) (ha : 0 < a) (ht : 0 < t) :
    0 < 2*a*t / ((a^2+r^2-t^2)^2+(2*a*t)^2) := by positivity

end L349
#print axioms L349.denom
#print axioms L349.overlapDeriv
#print axioms L349.strict
#print axioms L349.unique
#print axioms L349.loss
#print axioms L349.rangeSq
#print axioms L349.boosted
#print axioms L349.rootshift
#print axioms L349.different
#print axioms L349.invariantSeed
#print axioms L349.additive
#print axioms L349.pairgram
#print axioms L349.fourth
#print axioms L349.csStep
#print axioms L349.tetra
#print axioms L349.ambiguity
#print axioms L349.intervalGate
#print axioms L349.tensor
#print axioms L349.ward
#print axioms L349.loop
#print axioms L349.quadrature
#print axioms L349.scalarPulse
#print axioms L349.gram
#print axioms L349.definite
#print axioms L349.unitJac
#print axioms L349.scaling
#print axioms L349.curveSlope
#print axioms L349.curveDerivative
#print axioms L349.smear
