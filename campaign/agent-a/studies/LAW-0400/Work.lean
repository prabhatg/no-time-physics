import Mathlib
namespace L400
-- A and B are the new and old improvements. P is M squared.
-- I and E are integrated interior and surface variations. H is one
-- component of (eta box - partial partial) psi.
theorem frame (A B P I E H V S T G : ℝ) (hp : P ≠ 0) :
    (V + 3 * ((A-B)*I/(2*P))) - 3*(A-B)*I/(2*P) = V ∧
    P*(S + 2 * ((A-B)*E/(2*P))) - A*E = P*S - B*E ∧
    (T + (A-B)*H) - P*(G + (A-B)*H/P) = T - P*G := by
  constructor
  · ring
  constructor <;> field_simp <;> ring

-- Derivative of the square root, written without division.
theorem scale (l dl s : ℝ) (hl : l ≠ 0)
    (metric : 2*l*dl = 2*s*l^2) : dl = s*l := by
  apply mul_left_cancel₀ hl
  linarith only [metric]

-- First jet of each cell count (x+dx eps)/(u+du eps), eps^2=0.
noncomputable def change (x u dx du : ℝ) := (dx*u-x*du)/u^2
theorem common (x u s : ℝ) :
    change x u (s*x) (s*u) = 0 := by
  unfold change
  rw [show s*x*u - x*(s*u) = 0 by ring, zero_div]

-- Arbitrary paths, local factors, and postprocessing of the complete
-- collection of tick, rod or volume readings.
theorem records {J : Type*} {n : ℕ} (x u s : J → Fin n → ℝ)
    (base : J → ℝ) (readout : (J → ℝ) → ℝ) :
    readout (fun j => base j + ∑ i, change (x j i) (u j i)
      (s j i*x j i) (s j i*u j i)) = readout base := by
  simp [common]

theorem split (x u s q z : ℝ) (hx : x ≠ 0) (hu : u ≠ 0) :
    change x u (s*x) ((s+q*z)*u) = 0 ↔ q = 0 ∨ z = 0 := by
  unfold change
  rw [show s*x*u-x*((s+q*z)*u) = -(q*z)*(x*u) by ring]
  simp [hx, hu]

theorem eta (a b f : ℝ) (h : 2+(a+b)*f ≠ 0) :
    2*((1+a*f)-(1+b*f))/((1+a*f)+(1+b*f)) = 0 ↔
      a = b ∨ f = 0 := by
  rw [show (1+a*f)+(1+b*f) = 2+(a+b)*f by ring,
      show 1+a*f-(1+b*f) = (a-b)*f by ring]
  simp [h, sub_eq_zero]

theorem runFixed (x t : ℝ) (hx : x = 1/6) :
    1/6+(x-1/6)*Real.exp t = 1/6 := by simp [hx]

#print axioms frame
#print axioms scale
#print axioms common
#print axioms records
#print axioms split
#print axioms eta
#print axioms runFixed
end L400
