import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Response

-- Affine trial energies. A minimizing state at the midpoint suffices.
theorem midpoint (a b c d e f : ℝ)
    (ha : a ≤ d) (hb : b ≤ e) (hc : c = f) (aff : d+e=2*f) :
    a+b ≤ 2*c := by linarith

-- v = (1,-2). Rowwise absolute errors imply these one-sided bounds.
theorem minimax (a b c ε : ℝ) (psd : 0 ≤ a-4*b+4*c)
    (ha : a ≤ 1+ε) (hb : 1-ε ≤ b) (hc : c ≤ ε) : 1 ≤ 3*ε := by linarith

theorem attain (r t : ℝ) :
    (4/3:ℝ)*r^2+2*(2/3)*r*t+1/3*t^2=(2*r+t)^2/3 := by ring

theorem dust (c : ℝ) (psd : ∀ r t : ℝ, 0 ≤ r^2+2*r*t+c*t^2) :
    1 ≤ c := by linarith [psd 1 (-1)]

theorem fixedFirst (b c ε : ℝ) (psd : ∀ r t : ℝ, 0 ≤ r^2+2*b*r*t+c*t^2)
    (hb : 1-ε ≤ b) (hc : c ≤ ε) (small : ε ≤ 1) :
    (1-ε)^2 ≤ ε := by
  have h := psd b (-1)
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) (show 0 ≤ b+(1-ε) by linarith)]

theorem tensor (r t s u a b v : ℝ) :
    2*(r*s - 2*(v*r)*(v*s) + (v^2*r)*(v^2*s) +
       ((t+a)/2)*((u+b)/2)+((t-a)/2)*((u-b)/2)) -
       (-r+t+v^2*r)*(-s+u+v^2*s) =
    (1-v^2)*((1-v^2)*r*s+r*u+s*t)+a*b := by ring

theorem oriented (r t : ℝ) : r^2+2*r*t+t^2=(r+t)^2 := by ring

theorem solve (Q x y r t : ℝ) (pos : 0<Q) (a : r-Q*y=0) (b : -Q*y-Q*x-t=0) :
    x=-(r+t)/Q ∧ y=r/Q := by
  constructor <;> apply (eq_div_iff (ne_of_gt pos)).mpr <;> nlinarith

theorem saddle (Q x y r t : ℝ) (a : r=Q*y) (b : t= -Q*y-Q*x) :
    2*Q*(-Q*y^2/2+x*(r-Q*y)-t*y)= -(r^2+2*r*t) := by
  rw [a,b];ring

theorem contact (r t : ℝ) : -(r+t)^2/2+t^2/2= -(r^2+2*r*t)/2 := by ring

theorem stableCross (r t s u : ℝ) :
    ((r+s+u)^2+(t+s)^2-r^2-t^2-(s+u)^2-s^2)/2=r*s+r*u+t*s := by ring

theorem infrared (a b c Q C : ℝ) (h : 0 ≤ a-4*b+4*c)
    (ha : a ≤ 1+Q*C) (hb : 1-Q*C ≤ b) (hc : c ≤ Q*C) : 1 ≤ 3*(Q*C) :=
  minimax a b c (Q*C) h ha hb hc

theorem responseRead (g r t x y : ℝ) (hg : g ≠ 0)
    (hx : x= -g*(r+t)) (hy : y=g*r) :
    r=y/g ∧ t= -(x+y)/g := by
  rw [hx,hy];constructor <;> apply (eq_div_iff hg).mpr <;> ring

theorem nullClock (g r : ℝ) : -g*(r+(-r))=0 := by ring
end Response
#print axioms Response.midpoint
#print axioms Response.minimax
#print axioms Response.attain
#print axioms Response.dust
#print axioms Response.fixedFirst
#print axioms Response.tensor
#print axioms Response.oriented
#print axioms Response.solve
#print axioms Response.saddle
#print axioms Response.contact
#print axioms Response.stableCross
#print axioms Response.infrared
#print axioms Response.responseRead
#print axioms Response.nullClock
