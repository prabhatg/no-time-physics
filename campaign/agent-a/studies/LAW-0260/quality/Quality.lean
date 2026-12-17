import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Quality

theorem charges (p q : ℤ) (h : p+p-p+q=0) : p+q=0 := by omega
theorem winding (n : ℕ) (h : n=1) : n≠3 := by omega
theorem shell (x y w : ℝ) :
    (x^3+3*x*w)+(x*y^2+x*w)=x*(x^2+y^2+4*w) := by ring
theorem portal (x t : ℝ) (h : t≠0) (g : x*t=0) : x=0 :=
  (mul_eq_zero.mp g).resolve_right h

theorem gap (a b d c : ℝ) (p : |c| ≤ a) (q : |c+d| ≤ b) : d ≤ a+b := by
  linarith [(abs_le.mp p).1,(abs_le.mp q).2]
theorem mapped (A u l k d : ℝ) :
    -d*(A^4*u^2)*(l+2*k)+2*d*A^4*u^2*k=A^4*(-d*u^2*l) := by ring
theorem matchCT (u : ℝ) :
    u^2*((u-1)-(u-1)^2/2+(u-1)^3/3-3/2) =
    u^2*(-10/3+3*u-3*u^2/2+u^3/3) := by ring
theorem remainder (u : ℝ) :
    u*(1-(u-1)+(u-1)^2)-1=(u-1)^3 := by ring

theorem suppression (z d q w t : ℝ)
    (hz : 0≤z) (hl : d≤35/1000) (hq : 0 < q)
    (hw : w ≤ 48*d*z) (ht : t ≥ q+2*z) : w < t := by
  linarith [mul_le_mul_of_nonneg_right hl hz]

theorem inner (d e w q t : ℝ)
    (hg : 48*d*e^3 < q) (hw : w ≤ 48*d*e^3) (ht : q ≤ t) : w<t := by linarith

theorem outer (z d w t : ℝ)
    (hz : z<1) (hd : d≤35/1000) (hw : w ≤ 9*d*(1-z)/2) (ht : 1-z ≤ t) :
    w < t := by
  linarith [mul_le_mul_of_nonneg_right hd (sub_nonneg.mpr hz.le)]

theorem positive (u h : ℝ) (hr : 1 ≤ u) (hh : 0 ≤ h) :
    0 ≤ u*(2*h+(u-1)^3) := by
  exact mul_nonneg (by linarith) (add_nonneg (by linarith) (pow_nonneg (sub_nonneg.mpr hr) 3))

theorem torque (a b w : ℝ) (hw : w ≤ a*b) : 2*w ≤ 2*a*b := by
  linarith

theorem shift (a b x y : ℝ) (h : a+x=b+y) (g : x=y) : a=b := by linarith
end Quality
#print axioms Quality.charges
#print axioms Quality.winding
#print axioms Quality.shell
#print axioms Quality.portal
#print axioms Quality.gap
#print axioms Quality.mapped
#print axioms Quality.matchCT
#print axioms Quality.remainder
#print axioms Quality.suppression
#print axioms Quality.inner
#print axioms Quality.outer
#print axioms Quality.positive
#print axioms Quality.torque
#print axioms Quality.shift

theorem Quality.rotate (x y u v : ℝ) (h : u^2+v^2=1) :
    (x*u)*(y*u)-(x*v)*(-y*v)=x*y := by
  calc
    _ = x*y*(u^2+v^2) := by ring
    _ = x*y := by rw [h,mul_one]
#print axioms Quality.rotate
