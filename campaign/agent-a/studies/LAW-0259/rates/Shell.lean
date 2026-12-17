import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Resonance

theorem forbidden (p q m u : ℝ) (h : p*q ≥ 0) (hu : u ≥ -1)
    (hf : 4*p*q < m^2) : 2*p*q*(1-u) < m^2 := by
  nlinarith [mul_nonneg h (show 0 ≤ 1+u by linarith)]

theorem diluted (x y z a : ℝ) (ha : 1 ≤ a)
    (h : x*y < z^2) : x*y < (a*z)^2 := by
  have hx : 0 ≤ a^2-1 := by nlinarith
  nlinarith [mul_nonneg hx (sq_nonneg z)]

theorem returns (w v p q u : ℝ) (h : (w+v)*u=w*p+v*q) :
    w*(u-p)+v*(u-q)=0 := by linarith

theorem energyShell (x y u v E p q : ℝ) (h : x+y=E) (k : u+v=E)
    (r : p+q=0) : (x*p+y*p)+(u*q+v*q)=0 := by
  rw [← add_mul, ← add_mul, h,k, ← mul_add, r,mul_zero]

theorem detailed (b f : ℝ) : (1-b)*f+b*f-f=0 := by ring

theorem balance (b w f v u : ℝ) :
    w*((1-b)*v+b*u-f)=w*((1-b)*(v-f))+w*b*(u-f) := by ring

theorem conserve (b e q : ℝ) :
    (b-q)+(e+q)=b+e := by ring

theorem optical (a : ℝ) : 2*(a-1) ≤ a^2-1 := by nlinarith [sq_nonneg (a-1)]

theorem hidden (x y f g : ℝ) (h : x^3*f=y^3*g) :
    x^3*(1+f)+y^3*(1-g)=x^3+y^3 := by linarith

#print axioms forbidden
#print axioms diluted
#print axioms returns
#print axioms energyShell
#print axioms detailed
#print axioms balance
#print axioms conserve
#print axioms optical
#print axioms hidden
end Resonance
