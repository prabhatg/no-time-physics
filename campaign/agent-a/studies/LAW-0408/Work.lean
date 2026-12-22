import Mathlib

namespace L408
-- A, B, C are the three threshold-corrected inverse couplings.
theorem inverse (x y a b c d u v : ℚ) (h : a*d-b*c ≠ 0)
    (p : u = a*x+b*y) (q : v = c*x+d*y) :
    x = (d*u-b*v)/(a*d-b*c) ∧ y = (a*v-c*u)/(a*d-b*c) := by
  subst u
  subst v
  constructor <;> apply (eq_div_iff h).2 <;> ring

theorem matchLR (A B C x y g : ℚ)
    (p : A = g + 41/10*x + (3/5*(-5/2)+2/5*(11/2))*y)
    (q : B = g - 19/6*x - 19/6*y)
    (r : C = g - 7*x - 7*y) :
    x+y = 6/23*(B-C) ∧ x = (15*(A-B)-58*(x+y))/51 ∧ g = C+7*(x+y) := by
  refine ⟨?_,?_,?_⟩ <;> linarith

theorem match421 (A B C x y g : ℚ)
    (p : A = g + 41/10*x + (3/5*(15/2)+2/5*(-29/3))*y)
    (q : B = g - 19/6*x - 19/6*y)
    (r : C = g - 7*x - 29/3*y) :
    x = (13/2*(A-B)-19/5*(B-C))/(109/15*(13/2)-19/5*(23/6)) ∧
    y = (109/15*(B-C)-23/6*(A-B))/(109/15*(13/2)-19/5*(23/6)) ∧
    g = B + 19/6*(x+y) := by
  have z := inverse x y (109/15) (19/5) (23/6) (13/2) (A-B) (B-C) (by norm_num) (by linarith) (by linarith)
  exact ⟨z.1, z.2, by linarith⟩

theorem dynkin :
    (45*8:ℚ)/45 + 2*(126*(25/2))/45 + 10*(9/2)/45 = 79 ∧
    (11/3:ℚ)*8-2/3*(3*2)-79/6 = 73/6 ∧ (79:ℚ)<152 := by norm_num

theorem trace :
    (3/5:ℚ)*68+2/5*62+24/5 = 352/5 ∧
    (3/5:ℚ)*50+2/5*69+64/5 = 352/5 ∧ (69:ℚ)+5=74 ∧
    (79:ℚ)-3/5-8=352/5 ∧ (79:ℚ)-1-6=72 := by norm_num

theorem stiffness (k v u s t : ℝ) (p : s=k*u) (q : t=k*v) :
    s*v=t*u := by rw [p,q]; ring

theorem localPositive (k u v x y : ℝ) (hk : 0 < k) (hu : 0 < u) (hv : 0 < v)
    (h : 0 < x^2+y^2) : 0 < (k*u)^2*x^2 + (k*v)^2*y^2 := by
  rcases eq_or_ne x 0 with hx|hx
  · subst x
    simp only [zero_pow (by decide : 2 ≠ 0), zero_add] at h
    simp only [zero_pow (by decide : 2 ≠ 0), mul_zero, zero_add]
    exact mul_pos (by positivity) h
  · positivity

theorem noTree (a t : ℝ) : (2*a*t^2)*( -4*a*t^2) ≤ 0 := by
  nlinarith [sq_nonneg (a*t^2)]

theorem majorana (r d : ℤ) (h : 2*(3*r-3*d)=0) : r=d := by omega
theorem lifetime (x m : ℝ) : (x*m)^4=x^4*m^4 := by ring
end L408
#print axioms L408.inverse
#print axioms L408.matchLR
#print axioms L408.match421
#print axioms L408.dynkin
#print axioms L408.trace
#print axioms L408.stiffness
#print axioms L408.localPositive
#print axioms L408.noTree
#print axioms L408.majorana
#print axioms L408.lifetime
