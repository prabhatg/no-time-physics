import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Loop

theorem harmonic (n : ℝ) : -n*(n-1) - n + n^2 = 0 := by ring

theorem gradient (c u p v : ℝ)
    (h : c^2 + u^2 = 1) (g : p^2 + v^2 = 1) :
    ((7*c+8*p)/2)^2+((7*u+8*v)/2)^2 =
      113/4+28*(c*p+u*v) := by linarith

theorem contraction (r t a b d s c : ℝ) (h : a+b=0) :
    (d^2*r^2*c+d*s*a)+(d^2*t^2*c+d*s*b)=d^2*(r^2+t^2)*c := by
  rw [show b = -a by linarith]
  ring

theorem radial : (2:ℝ)*(-15/2)*(855/2)-49*113/4 = -31187/4 := by norm_num

theorem split (p w : ℝ) :
    p^2/16-7*w*p = (p-56*w)^2/16-196*w^2 := by ring

theorem twoCopies (a b r : ℝ) (h : a ≤ b) (g : a+b ≤ r) :
    2*a ≤ r := by linarith

theorem erase (x y c d : ℝ) (hx : 0 ≤ x) (hy : y ≤ c) (hd : 0 ≤ d) :
    0 ≤ d+x*(c-y) := add_nonneg hd (mul_nonneg hx (sub_nonneg.mpr hy))

theorem oneRow (x y c : ℝ) : x*(c-y)=x*((c-2*y)+y) := by ring

def contrast (x y z a b c : ℝ) := (z-y)*a+(x-z)*b+(y-x)*c

theorem affine (x y z a b c l d s : ℝ) :
    contrast x y z (d+l*x-s*a) (d+l*y-s*b) (d+l*z-s*c)
    = -s * contrast x y z a b c := by unfold contrast; ring

theorem cancelMix (a b c d u v : ℝ) :
    d*(a*u+b*v)-b*(c*u+d*v)=(d*a-b*c)*u := by ring

theorem separated (a b s t : ℝ) (g : a≠0) (h : a*s=b) (k : a*t=b) : s=t :=
  mul_left_cancel₀ g (h.trans k.symm)

theorem tolerable (e u v : ℝ) (h : |u|<e) (k : |v|<e) :
    -e+u < e+v := by
  have h' := abs_lt.mp h
  have k' := abs_lt.mp k
  linarith
end Loop
#print axioms Loop.harmonic
#print axioms Loop.gradient
#print axioms Loop.contraction
#print axioms Loop.radial
#print axioms Loop.split
#print axioms Loop.twoCopies
#print axioms Loop.erase
#print axioms Loop.oneRow
#print axioms Loop.affine
#print axioms Loop.cancelMix
#print axioms Loop.separated
#print axioms Loop.tolerable

theorem Loop.global (r t q : ℝ) (hr : 0<r) (ht : 0<q)
    (h : t^2-r^2 ≤ 2*r*q) : t-r<q := by
  by_contra! h'
  nlinarith [mul_nonneg (show 0 ≤ t-r-q by linarith) (show 0 ≤ t+r+q by linarith)]
#print axioms Loop.global

namespace Loop
theorem growCap (r : ℝ) (lo : 1 ≤ r) (hi : r ≤ 2) (n : ℕ) :
    r^n-1 ≤ ((2:ℝ)^n-1)*(r-1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := mul_le_mul_of_nonneg_left ih (show 0 ≤ r by linarith)
    have a : (1:ℝ) ≤ 2^n := one_le_pow₀ (by norm_num)
    have b := mul_nonneg (sub_nonneg.mpr hi) (mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr lo))
    rw [pow_succ,pow_succ]
    linarith

theorem radiusBound (r x l q b : ℝ) (lr : 1 ≤ r) (xx : -1≤x) (xh : x≤1)
    (ll : 0≤l) (lu : l≤1/4096) (qq : 0≤q) (bb : 1/2 ≤ b)
    (norm : l+q+b=1) (root : l*r*x+q*r^2+b*r^4=1) :
    r-1 ≤ (1-x)/4096 ∧ r ≤ 2 := by
  have u := mul_nonneg (sub_nonneg.mpr lr) (show 0 ≤ l*(x+1) by exact mul_nonneg ll (by linarith))
  have v := mul_nonneg qq (show 0 ≤ r^2-1 by nlinarith)
  have w := mul_nonneg (sub_nonneg.mpr bb) (show 0 ≤ r^4-1 by
    exact sub_nonneg.mpr (one_le_pow₀ lr))
  have j := mul_nonneg (show 0 ≤ r-1 by linarith)
    (show 0 ≤ r^3+r^2+r+1-4 by linarith [show 1 ≤ r^3 by exact one_le_pow₀ lr,sq_nonneg (r-1)])
  have a : r-1 ≤ l*(1-x) := by linarith [mul_nonneg (sub_nonneg.mpr lu) (sub_nonneg.mpr lr)]
  have h : r-1 ≤ (1-x)/4096 := by
    linarith [mul_nonneg (sub_nonneg.mpr lu) (sub_nonneg.mpr xh)]
  exact ⟨h,by linarith⟩

theorem unique (r x l q b u v y z : ℝ) (lr : 1 ≤ r) (xx : -1≤x) (xh : x≤1)
    (ll : 0≤l) (lu : l≤1/4096) (qq : 0≤q) (bb : 1/2 ≤ b)
    (norm : l+q+b=1) (root : l*r*x+q*r^2+b*r^4=1)
    (unit7 : u^2+v^2=1) (unit8 : y^2+z^2=1) (phase : x=u*y+v*z)
    (zero : 2 ≤ r^7*u+r^8*y) : x=1 ∧ r=1 := by
  obtain ⟨h,hi⟩ := radiusBound r x l q b lr xx xh ll lu qq bb norm root
  have j := mul_nonneg (sub_nonneg.mpr (show 1 ≤ r^7 by exact one_le_pow₀ lr))
    (show 0 ≤ 1-u by nlinarith [sq_nonneg v,sq_nonneg (1-u)])
  have k := mul_nonneg (sub_nonneg.mpr (show 1 ≤ r^8 by exact one_le_pow₀ lr))
    (show 0 ≤ 1-y by nlinarith [sq_nonneg z,sq_nonneg (1-y)])
  have e : x=1 := by
    linarith [growCap r lr hi 7,growCap r lr hi 8,sq_nonneg (u+y-2),sq_nonneg (v+z)]
  exact ⟨e,by linarith⟩

end Loop
#print axioms Loop.growCap
#print axioms Loop.radiusBound
#print axioms Loop.unique

theorem Loop.lower (r x l q b : ℝ) (lo : 0 ≤ r) (xh : x ≤ 1)
    (ll : 0≤l) (qq : 0≤q) (bb : 1/2 ≤ b)
    (norm : l+q+b=1) (root : l*r*x+q*r^2+b*r^4=1) : 1≤r := by
  by_contra! h
  have y : r^2 < 1 := by nlinarith
  have z : r^4 < 1 := by nlinarith [sq_nonneg r]
  linarith [mul_pos (show 0 < b by linarith) (sub_pos.mpr z),
    mul_nonneg qq (sub_nonneg.mpr y.le),
    mul_nonneg ll (show 0 ≤ 1-r*x by nlinarith)]
#print axioms Loop.lower
