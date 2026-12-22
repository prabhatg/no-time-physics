import Mathlib

namespace L405

theorem exchange {q a b : ℝ} (hq : q ≠ 0) (h : a*q - b*q = 0) : a = b := by
  have h' : (a-b)*q = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h').resolve_right hq)

theorem affine {a b c d : ℝ} (h : a-2*b+c = 0) (g : b-2*c+d = 0) :
    c = a+2*(b-a) ∧ d = a+3*(b-a) := by
  constructor <;> linarith

theorem calibration {a b c d : ℝ} (h : a-2*b+c = 0) (g : b-2*c+d = 0)
    (u : a = b) : a = c ∧ a = d := by
  constructor <;> linarith

-- In c = 1 units, divide out the common nonzero gamma.
theorem boost {a b w k u : ℝ} (hu : u ≠ 0) (hk : k ≠ 0)
    (h : a*(w-u*k) = a*w-u*(b*k)) : a = b := by
  apply exchange (mul_ne_zero hu hk)
  linarith

theorem ladder (p a b k : ℝ) :
    (p+k*a+k*b)^2 - (p+k*b)^2 - (p+k*a)^2 + p^2 = 2*a*b*k^2 := by
  ring

theorem invisible (p e l : ℝ) :
    (l*p)^2*e = p^2*(l^2*e) := by ring

theorem bridge {p e l : ℝ} (hp : p ≠ 0) (he : e ≠ 0) (hl : l ≠ 0)
    (h : l*p*e = p*(l^2*e)) : l = 1 := by
  have w : (l*p*e)*(l-1) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp w).resolve_left (mul_ne_zero (mul_ne_zero hl hp) he))

theorem support {m M A B W : ℝ} (ha : A ≠ 0) (t : m*A=M*B)
    (h : W*A=A+B) : M*(W-1)=m := by
  apply exchange ha
  linear_combination M*h - t

theorem relative {A B W : ℝ} (ha : A+B ≠ 0) (h : W*(A+B)=A+B) : W=1 := by
  apply exchange ha
  linarith

theorem cross (a b d i : ℝ) :
    (a+b+d+i)-(a+d)-(a+b)+a=i := by ring

theorem gauge (p q a t : ℝ) :
    (p+q*t)-q*(a+t)=p-q*a := by ring

theorem endpoints (x y a b : ℝ) :
    (y-x)*((a*x+b)+(a*y+b)) = a*(y^2-x^2)+2*b*(y-x) := by ring

theorem hiddenOffset (d s l a b : ℝ) :
    (s+d)*a+(l-d)*b = s*a+l*b+d*(a-b) := by ring

end L405

#print axioms L405.exchange
#print axioms L405.affine
#print axioms L405.calibration
#print axioms L405.boost
#print axioms L405.ladder
#print axioms L405.invisible
#print axioms L405.bridge
#print axioms L405.support
#print axioms L405.relative
#print axioms L405.cross
#print axioms L405.gauge
#print axioms L405.endpoints
#print axioms L405.hiddenOffset
