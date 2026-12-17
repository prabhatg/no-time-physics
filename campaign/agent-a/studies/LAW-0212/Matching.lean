import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Match
-- x,y are untapered matrix elements, s,t the oriented S_ik and S_kj.
-- d=e_i-e_k, with e_i=e_j.
theorem mode (x y s t d : ℝ) (sing : d = 0 → s = 0 ∧ t = 0) :
    (x-d*s)*(y+d*t)/d + (s*(2*y+d*t) - (2*x-d*s)*t)/2 = x*y/d := by
  by_cases h : d = 0
  · obtain ⟨hs,ht⟩ := sing h
    simp [hs,ht]
  field_simp
  ring

theorem shell {ι : Type} [Fintype ι] (x y s t d : ι → ℝ)
    (sing : ∀ i, d i = 0 → s i = 0 ∧ t i = 0) (common : ℝ) :
    common + (∑ i, (x i-d i*s i)*(y i+d i*t i)/d i) +
    (∑ i, (s i*(2*y i+d i*t i) - (2*x i-d i*s i)*t i)/2) =
    common + ∑ i, x i*y i/d i := by
  rw [add_assoc, ← Finset.sum_add_distrib]
  exact congrArg (common + ·) (Finset.sum_congr rfl fun i _ => mode _ _ _ _ _ (sing i))

theorem impossible (x y c : ℝ) (h : y < x) (fit : x+c=0) : y+c < 0 := by linarith

theorem source {V : Type} (H U J : V → V) (f : V → ℝ)
    (left : ∀ x, J (U x) = x) (x : V) : f (J (U (H (J (U x))))) = f (H x) := by
  rw [left,left]

theorem pole {V : Type} [AddCommGroup V] [Module ℝ V] (H U J : V →ₗ[ℝ] V)
    (left : ∀ x, J (U x) = x) (x : V) (m : ℝ) (ev : H x = m • x) :
    U (H (J (U x))) = m • U x := by rw [left, ev, map_smul]

theorem boost (m p e : ℝ) (energy : 0 < e)
    (dispersion : e^2 = m^2 + p^2) :
    Real.sqrt (4 + p^2) - e = (2-m)*(2+m)/(Real.sqrt (4+p^2)+e) := by
  rw [eq_div_iff (by positivity : Real.sqrt (4+p^2)+e ≠ 0)]
  nlinarith [Real.sq_sqrt (by positivity : (0:ℝ) ≤ 4+p^2)]

-- Angular pair at fixed transfer.
theorem pair (E k t u : ℝ) (hp : 0 < E+k*t) (hm : 0 < E-k*t) :
    let r := E+k*t
    let l := E-k*t
    r*(2-t^2-u/r)^2 - l*(2-t^2-u/l)^2 =
      2*k*t*((2-t^2)^2 - u^2/(r*l)) := by
  dsimp
  field_simp
  ring

theorem width (E k a b : ℝ) (p : 0 < E)
    (h : b*(2*E+k*b)-a*(2*E-k*a)=2*k) :
    b-a=k*(2-b^2-a^2)/(2*E) := by
  rw [eq_div_iff (by positivity : 2*E ≠ 0)]
  linarith

theorem opposite (a c : ℝ) (h : 0 < a) : ¬ (a+c=0 ∧ -a+c=0) := by
  rintro ⟨f,g⟩
  linarith

-- For the spectral rescue each tail s/(Q+s) is bounded by its endpoint.
theorem rescue (s M Q : ℝ) (h : 0 ≤ s) (l : s ≤ M) (q : 0 < Q) :
    s/(Q+s) ≤ M/(Q+M) := by
  have : 0 ≤ M := h.trans l
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith

#print axioms shell
#print axioms pole
#print axioms pair
#print axioms rescue
end Match
