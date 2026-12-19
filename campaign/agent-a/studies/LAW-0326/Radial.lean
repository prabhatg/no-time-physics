import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Radial

theorem focus (r A e a b : ℝ) (hr : 0 < r) (hA : 0 < A)
    (h : r*(b-a) = -A*e) (he : 0 ≤ e) : b ≤ a := by
  by_contra! hx
  have hp := mul_pos hr (sub_pos.mpr hx)
  nlinarith [mul_nonneg hA.le he]

theorem areaJump (r A e a b : ℝ) (h : r*(b-a)= -A*e) :
    2*r*b-2*r*a= -2*A*e := by linarith

theorem areaCurvature (r w f a : ℝ) (h : r*a= -f) :
    2*w^2+2*r*a=2*w^2-2*f := by linarith

theorem convexWitness : (0:ℝ)<2*(2/5)^2-2*(1/100) := by norm_num

noncomputable def mass (r z q L : ℝ) := (r-z+q-L*r^3/3)/2
-- z = r F, q = charge squared divided by radius
theorem radialStep (r s z w q p L : ℝ)
    (h : w-z=(s-r)+(p-q)-L*(s^3-r^3)/3) :
    mass s w p L=mass r z q L := by unfold mass;linarith

theorem jump (r z w q p L e : ℝ) (h : w-z= -2*e+(p-q)) :
    mass r w p L-mass r z q L=e := by unfold mass;linarith

theorem birkhoff (r z q : ℕ → ℝ) (L : ℝ) (N : ℕ)
    (h : ∀ i < N, z (i+1)-z i = r (i+1)-r i + (q (i+1)-q i) -
      L*(r (i+1)^3-r i^3)/3) :
    mass (r N) (z N) (q N) L=mass (r 0) (z 0) (q 0) L := by
  induction N with
  | zero => rfl
  | succ n ih =>
    exact (radialStep _ _ _ _ _ _ _ (h n (Nat.lt_succ_self n))).trans
      (ih (fun i hi => h i (Nat.lt_succ_of_lt hi)))

theorem deposit (d p a h : ℝ) (hA : p+a=0) :
    d+p+a-h=d-h := by linarith

theorem binding (r u v m : ℝ) (h : r*(u-v)=m) :
    r^2*(u^2-v^2)=2*m*r*u-m^2 := by rw [←h];ring

theorem redshift (r s m e : ℝ) (h : r<s) (he : 0<e) :
    (r-2*(m+e))*(s-2*m)<(r-2*m)*(s-2*(m+e)) := by
  nlinarith [mul_pos he (sub_pos.mpr h)]

theorem cancel (a b : ℝ) (h : a*b=1) : (a*a)*(b*b)=1 := by
  calc
    _ = (a*b)^2 := by ring
    _ = 1 := by rw [h];ring
end Radial
#print axioms Radial.focus
#print axioms Radial.areaJump
#print axioms Radial.areaCurvature
#print axioms Radial.convexWitness
#print axioms Radial.radialStep
#print axioms Radial.jump
#print axioms Radial.birkhoff
#print axioms Radial.deposit
#print axioms Radial.binding
#print axioms Radial.redshift
#print axioms Radial.cancel
