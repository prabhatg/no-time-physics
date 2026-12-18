import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Scale

-- k=1/L², w=1/g², p=1/(16πG).
theorem expand (w k rr re ee : ℝ) :
    -w/4 * (rr - 2*k*re + k^2*ee) =
      -w/4 * rr + (w*k)/2*re - (w*k)*(3*k)/12*ee := by ring

theorem matching (w k p l : ℝ) (hp : 0 < p) (hc : w*k=p)
    (hv : -6*w*k^2 = -2*p*l) : l=3*k := by
  have hz : p*(l-3*k)=0 := by rw [← hc]; rw [← hc] at hv; linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left hp.ne')

theorem product (k g p : ℝ) (h : k=p*g) : 3*k=3*p*g := by rw [h];ring

-- Mixed block contraction on de Sitter and compact generators in vector basis.
theorem signature (x : ℝ) (h : 0 ≤ x) (g : 0 ≤ -x) : x=0 := by linarith

-- Fixed beta times observer gap cannot identify both.
theorem scale (r s beta E t H L v G C : ℝ) (hi : r*s=1) :
    (r*beta)*(s*E)=beta*E ∧
    (r*t)*(s*H)=t*H ∧
    (r*L)*(s*v)=L*v ∧
    (r^2*G)*(s^2*C)=G*C := by
  constructor
  · calc
      _ = r*s*(beta*E) := by ring
      _ = _ := by rw [hi, one_mul]
  constructor
  · calc
      _ = r*s*(t*H) := by ring
      _ = _ := by rw [hi, one_mul]
  constructor
  · calc
      _ = r*s*(L*v) := by ring
      _ = _ := by rw [hi, one_mul]
  · calc
      _ = (r*s)^2*(G*C) := by ring
      _ = _ := by rw [hi, one_pow, one_mul]

#print axioms expand
#print axioms matching
#print axioms product
#print axioms signature
#print axioms scale
end Scale
