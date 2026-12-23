import Mathlib
namespace L447
theorem survival (x y r : ℝ) (h : x^2+y^2=1) :
    x^2+(r*y)^2=1-(1-r^2)*y^2 := by nlinarith
theorem extremes (x y r : ℝ) (h : x^2+y^2=1) (hy : y ≠ 0)
    (hu : x^2+(r*y)^2=1) : r=1 ∨ r= -1 := by
  have p : (1-r^2)*y^2=0 := by nlinarith
  have q := (mul_eq_zero.mp p).resolve_right (pow_ne_zero 2 hy)
  have e : (r-1)*(r+1)=0 := by nlinarith
  rcases mul_eq_zero.mp e with e|e
  · left; linarith
  · right; linarith
theorem leak (r y : ℝ) (hr : r^2<1) (hy : y ≠ 0) :
    0<(1-r^2)*y^2 := mul_pos (sub_pos.mpr hr) (sq_pos_of_ne_zero hy)
theorem bound (x : ℝ) (n : ℕ) (h : 0≤x) (hx : x≤1) :
    1-(n:ℝ)*x ≤ (1-x)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    have he := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr hx)
    have hp : 0 ≤ (n:ℝ)*x^2 := by positivity
    nlinarith
theorem decay (k t : ℝ) : (1-k/2)*t=t-k*t/2 := by ring
theorem mass (a b c : ℝ) (h : a^2+b^2=1) :
    (a*c)^2+(b*c)^2=c^2 := by
  rw [mul_pow, mul_pow, ← add_mul, h, one_mul]
theorem signs (a b : ℝ) : (a+b)-(a-b)=2*b := by ring
theorem trace (a b : ℝ) (h : a+b=1) (hb : -b=1) : a=2 ∧ b= -1 := by
  constructor <;> linarith
theorem source (b c d g : ℝ) (h : b=g) (u : -d=g/2+b/6) (v : -g=c/2) :
    3*d = -2*g ∧ c= -2*g := by constructor <;> linarith
theorem stiff (k q : ℝ) (h : k ≠ 0) : (k^2*q)/k^2=q := by field_simp <;> ring
theorem contact (a b : ℝ) : a^2-(a^2-b^2)=b^2 := by ring
theorem gravity (x y z w : ℝ) :
    2*(x*z+y*w)-(x+y)*(z+w)=(x-y)*(z-w) := by ring
theorem boost (x : ℝ) : (1+x)^2-4*x=(1-x)^2 := by ring
theorem ratio (k a : ℝ) (hk : k ≠ 0) : ((2*k)^2*a)/k^2=4*a := by field_simp <;> ring
theorem wall (a : ℝ) (ha : a ≠ 0) : a^2/a^3=1/a := by field_simp <;> ring
theorem cut (b : ℝ) (hb : |b|≤1/20) : 1/2+b≥9/20 := by linarith [(abs_le.mp hb).1]
end L447
#print axioms L447.survival
#print axioms L447.extremes
#print axioms L447.leak
#print axioms L447.bound
#print axioms L447.decay
#print axioms L447.mass
#print axioms L447.signs
#print axioms L447.trace
#print axioms L447.source
#print axioms L447.stiff
#print axioms L447.contact
#print axioms L447.gravity
#print axioms L447.boost
#print axioms L447.ratio
#print axioms L447.wall
#print axioms L447.cut
