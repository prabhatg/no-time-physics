import Mathlib
namespace L443

theorem waitMean (p : ℝ) : p + (1-p)*2 = 2-p := by ring
theorem waitSlow (p : ℝ) (hp : p < 1) : 1 < 2-p := by linarith
theorem bracket (n m dn dm a b u v w j : ℝ) :
    (n*j-b*(dn*u+n*w))*(m*a*v)-(m*j-b*(dm*u+m*w))*(n*a*v)
      = (n*dm-m*dn)*(a*b)*(v*u) := by ring
theorem shared (x y c : ℝ)
    (h : ∀ u v : ℝ, x*u + y*v = c*(u+v)) : x = c ∧ y = c := by
  constructor
  · simpa using h 1 0
  · simpa using h 0 1
theorem row (x y c : ℝ) (h : ∀ u v : ℝ, x*u + y*v = c*u) :
    x = c ∧ y = 0 := by
  constructor
  · simpa using h 1 0
  · simpa using h 0 1
theorem split (a b r : ℝ) (hr : 0 < r) (h : 1-a*r = 1-b*r) : a=b := by
  have hm : (a-b)*r=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hm).resolve_right (ne_of_gt hr))
theorem stiffness (x : ℝ) (hx : 0 ≤ x) :
    1/(1+x) = 1-x+x^2/(1+x) := by
  have h : 0 < 1+x := by linarith
  field_simp
  ring
theorem band (loss excess : ℝ) (h : loss ≤ excess) (hz : excess=0)
    (hp : 0<loss) : False := by linarith
theorem flux (x u v : ℝ) :
    (x-u)^2+v^2=x^2-2*x*u+u^2+v^2 := by ring
theorem schur (s l : ℝ) (h : s+l ≠ 0) :
    1-l/(s+l)=s/(s+l) := by
  field_simp
  ring
theorem norm (w : ℝ) (h : 0<w) : 0<1/(1+w) ∧ 1/(1+w)<1 := by
  have h1 : 0 < 1+w := by linarith
  exact ⟨by positivity, (div_lt_iff₀ h1).mpr (by linarith)⟩
theorem tailRatio (d q r : ℝ) (hd : d ≠ 0) (hr : r ≠ 0) :
    (d*q)/(8*d/(3*r)) = 3*r*q/8 := by
  field_simp
  ring
theorem moment (x a b : ℝ) :
    (x^2-a*x+b)^2=x^4-2*a*x^3+(a^2+2*b)*x^2-2*a*b*x+b^2 := by ring
theorem cut (x y b : ℝ) (h : x-y ≥ 18/100) (hb : |b| ≤ 1/100) :
    (x+y)/2-(y+b) ≥ 8/100 ∧ (x+b)-(x+y)/2 ≥ 8/100 := by
  constructor <;> linarith [(abs_le.mp hb).1, (abs_le.mp hb).2]
end L443
#print axioms L443.waitMean
#print axioms L443.waitSlow
#print axioms L443.bracket
#print axioms L443.shared
#print axioms L443.row
#print axioms L443.split
#print axioms L443.stiffness
#print axioms L443.band
#print axioms L443.flux
#print axioms L443.schur
#print axioms L443.norm
#print axioms L443.tailRatio
#print axioms L443.moment
#print axioms L443.cut
