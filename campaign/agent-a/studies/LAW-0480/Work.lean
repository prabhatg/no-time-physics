import Mathlib
namespace L480

theorem cancel (s1 s2 s3 b12 b13 b23 r : ℝ) :
    (s1+s2+s3+r*(b12+b13+b23)) - (s1+s2+b12) -
      (s1+s3+b13) - (s2+s3+b23) + s1+s2+s3 =
      (r-1)*(b12+b13+b23) := by ring

theorem four (r : ℝ) : r^2-2*r+1=(r-1)^2 := by ring
theorem five (r : ℝ) : r^3-3*r^2+3*r-1=(r-1)^3 := by ring

theorem hierarchy (r : ℝ) (n : ℕ) :
    (∑ j ∈ Finset.range (n+1), r^j * (-1:ℝ)^(n-j) * (n.choose j:ℝ)) =
      (r-1)^n := by simpa [sub_eq_add_neg] using (add_pow r (-1:ℝ) n).symm

theorem energy (d t r : ℝ) :
    r*(d+t)+(1-r)*d=d+r*t := by ring

theorem mixture (x y p : ℝ) :
    p*x^2+(1-p)*y^2-(p*x+(1-p)*y)^2=p*(1-p)*(x-y)^2 := by ring

theorem moment (x y p : ℝ) :
    (p*x+(1-p)*y)*(p*x^3+(1-p)*y^3)-(p*x^2+(1-p)*y^2)^2 =
      p*(1-p)*x*y*(x-y)^2 := by ring

theorem slack (x y p : ℝ) :
    (1-(p*x+(1-p)*y))*(p*x^2*(1-x)+(1-p)*y^2*(1-y))-
      (p*x*(1-x)+(1-p)*y*(1-y))^2=p*(1-p)*(1-x)*(1-y)*(x-y)^2 := by ring

theorem twoFits (a b k : ℝ) (ha : a ≠ 0) (hk : k ≠ 0) :
    ∃ r : ℝ, a*k*r=b := by
  refine ⟨b/(a*k), ?_⟩
  field_simp

theorem logOdds (y d : ℝ) :
    (y+d)^2-y^2=d*(2*y+d) := by ring

theorem oddsCut (y d s l : ℝ) (hs : 0 < s) :
    l ≤ ((y+d)^2-y^2)/(2*s^2) ↔ l*(2*s^2) ≤ d*(2*y+d) := by
  rw [le_div_iff₀ (by positivity : 0 < 2*s^2), logOdds]

theorem erased (d b : ℝ) (h : b=d) : -d+b=0 := by linarith

theorem observable (v w P Q : ℝ) (hv : v=w) (h : P=Q) :
    v*P=w*Q := by rw [hv,h]

theorem coefficientBound (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : a+b+c ≤ 1) : a^2+b^2+c^2 ≤ 1 := by
  nlinarith [mul_nonneg ha hb, mul_nonneg ha hc, mul_nonneg hb hc]

end L480
#print axioms L480.cancel
#print axioms L480.four
#print axioms L480.five
#print axioms L480.hierarchy
#print axioms L480.energy
#print axioms L480.mixture
#print axioms L480.moment
#print axioms L480.slack
#print axioms L480.twoFits
#print axioms L480.logOdds
#print axioms L480.oddsCut
#print axioms L480.erased
#print axioms L480.observable
#print axioms L480.coefficientBound
