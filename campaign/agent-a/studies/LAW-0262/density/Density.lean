import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace Density
noncomputable section

def cone (c t r : ℝ) : Prop := 0 ≤ t ∧ r ≤ c*t

theorem independent (a b c d t r : ℝ) (ha : a>0) (hb : b>0) (h : d*a=b*c) :
    cone d (a*t) (b*r) ↔ cone c t r := by
  unfold cone
  rw [← mul_assoc, h, mul_assoc]
  constructor
  · rintro ⟨h1,h2⟩
    exact ⟨by nlinarith,by nlinarith⟩
  · rintro ⟨h1,h2⟩
    exact ⟨mul_nonneg ha.le h1,by nlinarith⟩

theorem sameSpeed (a b c : ℝ) (hc : c>0) (h : c*a=b*c) : a=b := by
  rw [mul_comm b c] at h
  exact mul_left_cancel₀ hc.ne' h

theorem clock (a b s t l v : ℝ) (ha : s*a=1) (hb : v*b=1) :
    (a*t)*s=t ∧ (b*l)*v=l := by
  constructor
  · linear_combination t*ha
  · linear_combination l*hb

theorem intensity (d e a b t l : ℝ) (h : e*a*b^3=d) :
    e*(a*t)*(b*l)^3=d*t*l^3 := by
  linear_combination t*l^3*h

-- For arbitrary atom probabilities determined by mean, including Poisson.
def law (P : ℝ → Nat → ℝ) (d : ℝ) : List (ℝ × Nat) → ℝ
  | [] => 1
  | x::xs => P (d*x.1) x.2 * law P d xs

theorem scaleLaw (P : ℝ → Nat → ℝ) (d e a : ℝ) (h : e*a^4=d)
    (L : List (ℝ × Nat)) :
    law P e (L.map (fun x => (a^4*x.1, x.2))) = law P d L := by
  induction L with
  | nil => rfl
  | cons x xs ih => simp only [List.map_cons, law, ← mul_assoc e, h, ih]

theorem aligned (u v d e x y : ℝ) (h : e*v=d) (k : y*v=u) :
    e*(v*x)=d*x ∧ y*(v*x)=u*x := by
  rw [← mul_assoc, ← mul_assoc, h, k]
  simp

-- Full shape input L/T, calibrated luminous speed, and total intensity.
theorem converse (t s l r d e : ℝ) (ht : t>0) (hs : s>0) (hl : l>0)
    (q : r*t=l*s) (k : e*s*r^3=d*t*l^3) :
    ∃ a : ℝ, 0<a ∧ s=a*t ∧ r=a*l ∧ e*a^4=d := by
  refine ⟨s/t, div_pos hs ht, ?_, ?_, ?_⟩
  · field_simp
  · field_simp
    linear_combination q
  · have z : r=s/t*l := by
      field_simp
      linear_combination q
    rw [z] at k
    field_simp at k ⊢
    apply mul_right_cancel₀ (pow_ne_zero 3 hl.ne')
    linear_combination k

theorem unobserved (d x : ℝ) : d*x = (d*2)*(x/2) := by ring

-- B_i=I_i/V_i, B0=I0/V0. Residual B_i - B0.
theorem bridge (a b c d : ℝ) (h : b=d) (k : c=d) :
    a-b-c+d=a-d := by rw [h,k];ring

theorem opposite (u v w : ℝ) (hu : u>0) (hv : v>0) :
    w/(u*u)-1/v < 0 ↔ w*v<u^2 := by
  rw [sub_neg,div_lt_div_iff₀ (mul_pos hu hu) hv]
  ring_nf

theorem commonCov (x y z : ℝ) : (x-z)-(y-z)=x-y := by ring

theorem lens (r l : ℝ) : (r-l)^2*(r+l/2)=r^3-3*l*r^2/2+l^3/2 := by ring

theorem angularPrimitive (r l t : ℝ) :
    2*t*(r-l*t)^2*(r+l*t/2) =
    2*r^3*t-3*l*r^2*t^2+l^3*t^4 := by ring

theorem smallLens (r l : ℝ) (h : l>0) :
    (r/l)^2*r^3 - l*r^2*(r/l)^3 + l^3*(r/l)^5/5 =r^5/(5*l^2) := by
  field_simp
  ring

theorem variability (a b v w : ℝ)
    (k : a*v=b*w) (q : a=b) (p : a≠0) : v=w := by
  rw [← q] at k
  exact mul_left_cancel₀ p k

theorem constantVacuum (d h rho p : ℝ) (k : d+3*h*(rho+p)=0)
    (q : p= -rho) : d=0 := by rw [q] at k;linarith

theorem nullWave (s c x : ℝ) (h : s=0) : s*(1+c*x*s)=0 := by rw [h];ring

end
end Density
#print axioms Density.independent
#print axioms Density.sameSpeed
#print axioms Density.clock
#print axioms Density.intensity
#print axioms Density.scaleLaw
#print axioms Density.aligned
#print axioms Density.converse
#print axioms Density.unobserved
#print axioms Density.bridge
#print axioms Density.opposite
#print axioms Density.commonCov
#print axioms Density.lens
#print axioms Density.angularPrimitive
#print axioms Density.smallLens
#print axioms Density.variability
#print axioms Density.constantVacuum
#print axioms Density.nullWave
