import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
namespace Kernel

theorem cut (x a π : ℝ) (hx : 0 < x) (hp : 0 < π) (ha : a ≤ -(38/100)) :
    0 < -π*x^2*a := by
  have pa : 0 < -a := by linarith
  rw [show -π*x^2*a=π*x^2*(-a) by ring]
  positivity

theorem spectral (u v : ℝ) : (u+v)^2-(u-v)^2=4*u*v := by ring

theorem oneWay (b : ℝ) (h : b ≠ 0) : ¬ (∀ x y : ℝ, b*x*y=0) := by
  intro z
  exact h (by simpa using z 1 1)

theorem auxiliary (x y u v a b : ℝ) :
    (u*(a*x)+v*(b*x+a*y)) = x*(a*u+b*v)+y*(a*v) := by ring

theorem pole (p m q : ℝ) (hq : q ≠ 0)
    (h : (p-m)*q = 0) : p=m := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hq)
end Kernel
#print axioms Kernel.cut
#print axioms Kernel.spectral
#print axioms Kernel.oneWay
#print axioms Kernel.auxiliary
#print axioms Kernel.pole
