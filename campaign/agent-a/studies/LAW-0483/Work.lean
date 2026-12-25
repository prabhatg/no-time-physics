import Mathlib
namespace L483

theorem obstruction (q : ℝ) (h1 : (1:ℝ)^2 = q) (h0 : (0:ℝ)^2 = q) : False := by
  linarith

theorem rank (n d : ℕ) (nontrivial : 2 ≤ n) (full : d + 1 = n^2)
    (speed : 3 ≤ n → ∃ q : ℝ, (1:ℝ)^2 = q ∧ (0:ℝ)^2 = q) :
    n = 2 ∧ d = 3 := by
  have hn : n < 3 := by
    by_contra! h
    obtain ⟨q, h1, h0⟩ := speed h
    exact obstruction q h1 h0
  have h : n = 2 := by omega
  rw [h] at full
  norm_num at full
  exact ⟨h, by omega⟩

def sq (x y z : ℝ) := x*x + y*y + z*z

theorem polar (x y z u v w : ℝ) :
    sq (x+u) (y+v) (z+w) - sq x y z - sq u v w = 2*(x*u+y*v+z*w) := by
  unfold sq
  ring

theorem angle (x y z u v w : ℝ) :
    sq x y z * sq u v w - (x*u+y*v+z*w)^2 =
    (x*v-y*u)^2 + (x*w-z*u)^2 + (y*w-z*v)^2 := by
  unfold sq
  ring

theorem angleBound (x y z u v w : ℝ) :
    (x*u+y*v+z*w)^2 ≤ sq x y z * sq u v w := by
  apply sub_nonneg.mp
  rw [angle]
  positivity

theorem returnGap (t : ℤ) (c : ℝ) (ht : (t:ℝ) = 1+2*c)
    (hi : c ≤ 1) (lo : 1/2 < c) : c = 1 := by
  have hl : (2:ℝ) < t := by linarith
  have hu : (t:ℝ) ≤ 3 := by linarith
  have il : 2 < t := by exact_mod_cast hl
  have iu : t ≤ 3 := by exact_mod_cast hu
  have h : t = 3 := by omega
  rw [h] at ht
  norm_num at ht
  linarith

theorem twoAxes (x y z : ℝ) (h : sq x y z = 1) :
    2 ≤ 4 - 2*(x^4+y^4) := by
  unfold sq at h
  have e : (x*x+y*y+z*z)^2 = 1 := by rw [h]; norm_num
  nlinarith [sq_nonneg (x*y), sq_nonneg (x*z), sq_nonneg (y*z), sq_nonneg (z*z)]

theorem finiteAngle (m : ℝ) (h : 0 < m) :
    0 < m/(m+2) ∧ m/(m+2) < 1 := by
  exact ⟨by positivity, (div_lt_one (by linarith)).mpr (by linarith)⟩

theorem tensorGap (m : ℝ) (h : 0 < m) :
    (m/(m+2))^3 - (m/(m+2))*((m-1)/(m+3)) =
    4*m/((m+2)^3*(m+3)) := by
  field_simp
  ring

theorem witness (m j : ℝ) (hm : 0 < m) (hj : 0 < j) :
    j^2 < (m/(m+2))*j*(j+1) ↔ 2*j < m := by
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div, lt_div_iff₀ (by linarith : 0 < m+2)]
  constructor
  · intro h
    apply lt_of_mul_lt_mul_left _ hj.le
    nlinarith
  · intro h
    nlinarith [mul_lt_mul_of_pos_left h hj]

theorem distanceDual (x y z u v w : ℝ) (h : sq x y z = 1) :
    (x*u+y*v+z*w)^2 ≤ sq u v w := by
  simpa [h] using angleBound x y z u v w

theorem countAngle (m : ℝ) (hm : 0 < m) :
    1 - m/(m+2) = 2/(m+2) := by
  field_simp

end L483

#print axioms L483.obstruction
#print axioms L483.rank
#print axioms L483.polar
#print axioms L483.angle
#print axioms L483.angleBound
#print axioms L483.returnGap
#print axioms L483.twoAxes
#print axioms L483.finiteAngle
#print axioms L483.tensorGap
#print axioms L483.witness
#print axioms L483.distanceDual
#print axioms L483.countAngle

namespace L483

-- Scaled relocation gives approximants inside the linear image.
theorem relocation {V W : Type} [AddCommGroup V] [Module ℝ V]
    [NormedAddCommGroup W] [NormedSpace ℝ W] [FiniteDimensional ℝ W]
    (A : V →ₗ[ℝ] W)
    (h : ∀ w : W, ∃ x : ℕ → V, Filter.Tendsto (fun i => A (x i)) Filter.atTop (nhds w)) :
    Function.Surjective A := by
  intro w
  obtain ⟨x, hx⟩ := h w
  have hw : w ∈ LinearMap.range A :=
    (LinearMap.range A).closed_of_finiteDimensional.mem_of_tendsto hx
      (Filter.Eventually.of_forall fun i => ⟨x i, rfl⟩)
  exact hw

theorem dimension {V W : Type} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup W] [Module ℝ W]
    (A : V →ₗ[ℝ] W) (inj : Function.Injective A) (sur : Function.Surjective A)
    (n : ℕ) (nmin : 2 ≤ n) (size : Module.finrank ℝ W + 1 = n^2)
    (speed : 3 ≤ n → ∃ q : ℝ, (1:ℝ)^2 = q ∧ (0:ℝ)^2 = q) :
    n = 2 ∧ Module.finrank ℝ V = 3 := by
  have he := (LinearEquiv.ofBijective A ⟨inj, sur⟩).finrank_eq
  rw [he]
  exact rank n _ nmin size speed

end L483
#print axioms L483.relocation
#print axioms L483.dimension
