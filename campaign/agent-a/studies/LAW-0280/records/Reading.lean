import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Reading

-- x, y denote candidate values of 1 + m.
theorem ratio (x y : ℝ) (hx : 1 < x) (hy : x < y)
    (f : ℝ → ℝ) (mono : ∀ a b, 0 < a → a < b → f a < f b)
    (norm : f 1 = 0) (quot : ∀ a b, 0 < a → 0 < b → f (a/b) = f a-f b) :
    f (y+2) / f y < f (x+2) / f x := by
  have a : 0 < x := by linarith
  have b : 0 < y := by linarith
  have l : 0 < f x := norm ▸ mono 1 x zero_lt_one hx
  have w := mono _ _ a hy
  have hy' : 1 < (y+2)/y := by rw [lt_div_iff₀ b]; linarith
  have h : (y+2)/y < (x+2)/x := by rw [div_lt_div_iff₀ b a]; nlinarith
  have u := mono _ _ (lt_trans zero_lt_one hy') h
  have v : 0 < f ((y+2)/y) := norm ▸ mono 1 _ zero_lt_one hy'
  rw [quot _ _ (by linarith) b, quot _ _ (by linarith) a] at u
  rw [quot _ _ (by linarith) b] at v
  have z := mul_lt_mul_of_pos_right u l
  have k := mul_lt_mul_of_pos_left w (lt_trans v u)
  rw [div_lt_div_iff₀ (lt_trans l w) l]
  nlinarith

theorem duration (T U e : ℝ) (p : 0 < e) (h : T*e=U*e) : T=U :=
  mul_right_cancel₀ (ne_of_gt p) h

theorem momentum (d c C : ℝ) (p : C≠d)
    (h : 2*(d-c)*C=d^2+2-2*d*c) : c = (d^2+2-2*d*C)/(2*(d-C)) := by
  have g : 2*(d-C) ≠ 0 := by intro e; apply p; linarith
  rw [eq_div_iff g]
  linarith

theorem winding (J x φ : ℝ) (h : J*x=φ) (p : φ≠0) :
    5*J*x = 5*φ ∧ 5*J*(2*x) ≠ 6*φ := by
  constructor
  · linarith
  · intro e; apply p; linarith

-- Real exponent multiplying i on |a><b| in the modular operator.
theorem modular (P Q Z Ea Eb β s : ℝ)
    (za : P = -β*Ea-Z) (zb : Q = -β*Eb-Z) :
    s * (P-Q) = (-β*s)*(Ea-Eb) := by
  rw [za, zb]
  ring

theorem thermalScale (β E r : ℝ) (h : r≠0) : (β/r)*(r*E)=β*E := by
  rw [← mul_assoc, div_mul_cancel₀ β h]
end Reading

#print axioms Reading.ratio
#print axioms Reading.duration
#print axioms Reading.momentum
#print axioms Reading.winding
#print axioms Reading.modular
#print axioms Reading.thermalScale
