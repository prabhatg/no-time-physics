import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Closed

theorem gauge (a b n m : ℝ) (h : b-a=n) : (b+(m-n))-a=m := by linarith
theorem transfer (E s : ℝ) : E*(1-s)+E*s=E := by ring

-- Two-level transport with n^2=n, X^2=1, Xn+nX=X.
theorem hopping {R : Type} [Ring R] (n X : R)
    (hn : n*n=n) (hx : X*X=1) (mix : X*n+n*X=X) :
    (n+X)*(n+X)=n+X+1 := by
  rw [add_mul,mul_add,mul_add,hn,hx,← add_assoc,add_assoc n,add_comm (n*X),mix]

theorem shift (g E J c w : ℝ) :
    J-g/2*(c*E*J+w*c*E*J)=J*(1-g*c*E*(1+w)/2) := by ring

theorem twins (g E J : ℝ) :
    J^2+(-g*E^2*(1+2*0)/4)^2=J^2+(-g*E^2*(1+2*(-1))/4)^2 := by ring

theorem probability (a b c s : ℝ) (h : c^2+s^2=1) (k : a^2+b^2=1) :
    c^2+(a*s)^2+(b*s)^2=1 := by
  nlinarith only [h,congrArg (fun z : ℝ => z*s^2) k]

theorem collapse (g r : ℝ) (h : 4 ≤ g*r) (hr : 0 ≤ r) :
    r-g*r^2/2 ≤ -r := by nlinarith [mul_le_mul_of_nonneg_right h hr]

theorem saturate (g r b : ℝ) (hg : 0 ≤ g) (hr : 0 ≤ r) (hb : 0 < b) :
    g*r/(1+b*g*r) < 1/b := by
  rw [div_lt_div_iff₀ (by positivity) hb]
  nlinarith

theorem floorBound (r D L : ℝ) (hL : 0 ≤ L) (hD : D ≤ r/3) :
    r/3 ≤ 2*r/3+L-D := by linarith

theorem speed (z : ℝ) (h : 0 ≤ z) :
    0 < 1-z/(1+3*z)-z/(1+3*z)^2 := by
  have hd : 0 < 1+3*z := by positivity
  field_simp
  nlinarith [sq_nonneg z]

theorem parity (u v : ℝ) : ((u-v)^2+(u+v)^2)/2 = u^2+v^2 := by ring

theorem kernel (a b : ℝ) (h : ∀ x : ℝ, 0 ≤ 2*b*x+a) : b=0 := by
  by_contra hn
  have q := h ((-a-1)/(2*b))
  rw [mul_div_cancel₀ _ (show 2*b ≠ 0 by positivity)] at q
  linarith

theorem ledger (g r t R T : ℝ) :
  -g/2*((r+R)^2+2*(r+R)*(t+T)) -
   (-g/2*(r^2+2*r*t))-(-g/2*(R^2+2*R*T)) = -g*(r*R+r*T+t*R) := by ring
end Closed
#print axioms Closed.gauge
#print axioms Closed.transfer
#print axioms Closed.hopping
#print axioms Closed.shift
#print axioms Closed.twins
#print axioms Closed.probability
#print axioms Closed.collapse
#print axioms Closed.saturate
#print axioms Closed.floorBound
#print axioms Closed.speed
#print axioms Closed.parity
#print axioms Closed.kernel
#print axioms Closed.ledger
